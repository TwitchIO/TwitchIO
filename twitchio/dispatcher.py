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

import asyncio
import inspect
import logging
from collections import defaultdict
from collections.abc import Callable, Coroutine
from typing import TYPE_CHECKING, Any

from ._spec import create_event_model
from .utils import MISSING


if TYPE_CHECKING:
    from twitchio import Client

    from .spec.eventsub import NotificationMessage


LOGGER: logging.Logger = logging.getLogger("EventDispatcher")


type CB = Callable[..., Coroutine[Any, Any, None]]  # Listener callback
type ListenerMap = dict[str, set[CB]]


class EventDispatcher:
    def __init__(self, *, client: Client) -> None:
        self._client: Client = client
        self._listeners: ListenerMap = defaultdict(set)
        self._base_listeners: ListenerMap = defaultdict(set)
        self._waiters: ListenerMap = defaultdict(set)
        self.__tasks: set[asyncio.Task[None]] = set()

    def find_model[T](self, data: NotificationMessage) -> T | None:
        try:
            return create_event_model(data, http=self._client._http)
        except ValueError:
            return None

    def cleanup(self) -> None: ...

    def _base_subscribe(self, *, name: str, listener: CB) -> None:
        name = name.lower()

        if not name.startswith("event_"):
            raise ValueError("Subscribed listeners names must start with 'event_'.")
        if not inspect.iscoroutinefunction(listener):
            raise TypeError("Subscribed listeners must be coroutine functions.")

        self._base_listeners[name].add(listener)

    def subscribe(self, *, name: str, listener: CB) -> None:
        name = name.lower()

        if not name.startswith("event_"):
            raise ValueError("Subscribed listeners names must start with 'event_'.")
        if not inspect.iscoroutinefunction(listener):
            raise TypeError("Subscribed listeners must be coroutine functions.")

        self._listeners[name].add(listener)

    def unsubscribe(self, listener: CB, /) -> CB | None:
        for listeners in self._listeners.values():
            if listener in listeners:
                listeners.remove(listener)
                return listener

    def publish(self, name: str, /, *, safe: bool = False, payload: Any = MISSING) -> None:
        name = f"event_{name.removeprefix('event_').lower()}"
        name = f"safe_{name}" if safe else name

        listeners = self._listeners.get(name, set()) | self._base_listeners.get(name, set())
        if not listeners:
            return

        for i, listener in enumerate(listeners):
            task = asyncio.create_task(
                self.wrap_event(listener=listener, payload=payload),
                name=f"EventDispatcher:{name}-task-{i}",
            )
            self.__tasks.add(task)
            task.add_done_callback(self.__tasks.discard)

    async def wrap_event(self, *, listener: CB, payload: Any) -> None:
        try:
            coro = listener(payload) if payload is not MISSING else listener()
            await coro
        except Exception as e:
            print(e)
            # TODO event_error dispatching...
            ...
