"""MIT License

Copyright (c) 2025 - Present Evie. P., Chillymosh and TwitchIO

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from __future__ import annotations

import types
from typing import TYPE_CHECKING, Any, ClassVar, Protocol, Self, TypeVar, Unpack, override

from .._context import _current_client, _resolve_client
from ..enums import SubscriptionType
from ..utils import DEFERRED, MISSING


if TYPE_CHECKING:
    from collections.abc import Callable

    from ..http import HTTPClient
    from ..types_.eventsub import NotificationMessage


T = TypeVar("T", bound="BaseModel")


def _eq_id(self: Any, other: Any) -> bool:
    kind = getattr(other, "__id_kind__", MISSING)
    if kind is MISSING or kind != self.__id_kind__:
        return NotImplemented

    return self.id == other.id


def _hash_id(self: IdentifiableBaseModel) -> int:
    return hash(self.id)


class Identifiable(Protocol):
    __id_kind__: ClassVar[str]
    id: str

    if TYPE_CHECKING:

        @override
        def __hash__(self) -> int: ...

        @override
        def __eq__(self, other: object, /) -> bool: ...


class BaseModel:
    __slots__ = ("_bound_http", )

    _bound_http: ClassVar[HTTPClient]
    __event_registry__: ClassVar[dict[SubscriptionType, type]] = {}
    __subscription_type__: ClassVar[SubscriptionType | DEFERRED] = DEFERRED
    __event_name__: ClassVar[str | DEFERRED] = DEFERRED

    def __new__(cls, *args: Any, **kwargs: Any) -> Self:
        self = super().__new__(cls)
        current = _current_client.get()

        self._bound_http = kwargs.get("http") or (current._http if current else None)
        return self

    def __init_subclass__(cls, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)

        if cls.__subscription_type__ is not DEFERRED:
            BaseModel.__event_registry__[cls.__subscription_type__] = cls

    @property
    def _http(self) -> HTTPClient:
        if self._bound_http is None:
            self._bound_http = _resolve_client()._http

        return self._bound_http

    @_http.setter
    def _http(self, value: HTTPClient) -> None:
        self._bound_http = value


class IdentifiableBaseModel(BaseModel):
    __slots__ = ()
    __id_kind__: ClassVar[str]
    id: str
    __hash__ = _hash_id
    __eq__ = _eq_id


class FrozenBaseModel(BaseModel):
    __slots__ = ()

    @override
    def __setattr__(self, name: str, value: Any) -> None:
        if hasattr(self, name):
            raise TypeError(f"Cannot mutate attribute '{name}' of frozen {type(self).__name__}.")

        object.__setattr__(self, name, value)

    @override
    def __delattr__(self, name: str) -> None:
        raise TypeError(f"Cannot mutate attribute '{name}' of frozen {type(self).__name__}")


def model_transform(*, frozen: bool = True) -> Callable[[type[T]], type[T]]:
    def wrapper(cls: type[T]) -> type[T]:
        if frozen and "__slots__" not in cls.__dict__:
            raise TypeError("Cannot create a frozen model without '__slots__'.")

        ns: dict[str, Any] = {
            "__slots__": (),
            "__module__": cls.__module__,
            "__qualname__": cls.__qualname__,
            "__doc__": cls.__doc__,
        }

        if cls is IdentifiableBaseModel or issubclass(cls, IdentifiableBaseModel):
            ns["__eq__"] = _eq_id
            ns["__hash__"] = _hash_id

            if not getattr(cls, "__id_kind__", None):
                ns["__id_kind__"] = cls.__name__

        base: Any = cls
        if params := cls.__type_params__:
            ns["__type_params__"] = params
            base = cls[*params]  # ty: ignore[not-subscriptable]

        bases = (base, FrozenBaseModel) if frozen else (base,)
        return types.new_class(cls.__name__, bases, exec_body=lambda body: body.update(ns))  # ty: ignore[invalid-explicit-return]

    return wrapper


def create_event(**data: Unpack[NotificationMessage]) -> BaseModel:
    sub_type = SubscriptionType(data["metadata"]["subscription_type"])
    cls = BaseModel.__event_registry__.get(sub_type)

    if cls is None:
        raise ValueError(f"No event class registered for subscription type {sub_type}.")

    payload = data["payload"]["event"] if "payload" in data else data["event"]  # type: ignore
    data.get("metadata")
    data["payload"]["subscription"] if "payload" in data else data["subscription"]  # type: ignore

    return cls(data=payload)
