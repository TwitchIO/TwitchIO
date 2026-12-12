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

from typing import TYPE_CHECKING, Any

from twitchio.enums import SubscriptionType
from twitchio.models.base import BaseModel


if TYPE_CHECKING:
    from twitchio.http import HTTPClient

    from .spec.eventsub import NotificationMessage

import msgspec


def load_spec(data: Any) -> Any:
    return msgspec.json.decode(data)


def dump_spec(data: Any) -> Any:
    return msgspec.json.encode(data)


def convert_spec[T](data: Any, cls: type[T]) -> T:
    return msgspec.convert(data, type=cls)


def create_event_model[T](data: NotificationMessage, /, *, http: HTTPClient) -> T:
    sub_type = SubscriptionType(data.metadata.subscription_type)
    cls: type[T] | None = BaseModel.__event_registry__.get(sub_type)

    if cls is None:
        raise ValueError(f"No event class registered for subscription type {sub_type}.")

    event = data.payload.event
    # metadata = data.metadata
    # subscription = data.payload.subscription

    return cls(data=event, http=http)  # type: ignore
