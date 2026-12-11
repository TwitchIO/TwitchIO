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

import weakref
from contextvars import ContextVar
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from .clients import Client


_open_clients: weakref.WeakSet[Client] = weakref.WeakSet()
_current_client: ContextVar[Client | None] = ContextVar("twitchio_current_client", default=None)


class UnboundModelError(RuntimeError): ...


def _register_client(client: Client, /) -> None:
    _open_clients.add(client)


def _unregister_client(client: Client, /) -> None:
    _open_clients.discard(client)


def _resolve_client() -> Client:
    current: Client | None = _current_client.get()
    if current is not None:
        return current

    clients: list[Client] = list(_open_clients)

    if len(clients) == 1:
        return clients[0]

    if not clients:
        raise UnboundModelError("No running 'Client' found. Start a Client or pass 'client=' to create this model.")

    raise UnboundModelError(f"{len(clients)} 'Client' instances found. Explicitly pass 'client=' to create this model.")
