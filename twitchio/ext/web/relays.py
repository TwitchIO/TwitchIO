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

from http import HTTPStatus
from typing import TYPE_CHECKING, Final, Literal, override

from picows import (
    WSFrame,
    WSListener,
    WSTransport,
    WSUpgradeRequest,
    WSUpgradeResponse,
    WSUpgradeResponseWithListener,
    ws_create_server,
)


if TYPE_CHECKING:
    from asyncio.base_events import Server

    from ...spec.web import AdapterMessage


LOOPBACK: Final[Literal["127.0.0.1"]] = "127.0.0.1"
DEFAULT_PORT: Final[Literal[5111]] = 5111


class PicowsClientListener(WSListener):
    @override
    def on_ws_connected(self, transport: WSTransport) -> None: ...

    @override
    def on_ws_disconnected(self, transport: WSTransport) -> None: ...

    @override
    def on_ws_frame(self, transport: WSTransport, frame: WSFrame) -> None: ...


class PicowsRelay:
    server: Server

    def __init__(self, *, host: str = LOOPBACK, port: int = DEFAULT_PORT, secret: str) -> None:
        self._secret: str = self._validate_secret(secret)
        self._host: str = host
        self._port: int = port

    def _validate_secret(self, secret: str, /) -> str:
        if len(secret.encode("UTF-8")) < 4:
            raise ValueError("Relay 'secret' must be a minimum of 32 bits.")

        return secret

    async def setup(self) -> None: ...

    def _auth_connection(self, auth: str, /) -> WSListener | WSUpgradeResponseWithListener:
        if auth == self._secret:
            return PicowsClientListener()

        resp = WSUpgradeResponse.create_error_response(
            HTTPStatus.UNAUTHORIZED, body=b"Incorrect or invalid Authorization header."
        )

        return resp

    async def start(self) -> None:
        def factory(request: WSUpgradeRequest) -> WSListener | WSUpgradeResponseWithListener:
            headers = request.headers

            auth = headers.get("Authorization", "")
            auth = auth.removeprefix("Bearer ").removeprefix("bearer ")

            if not auth:
                resp = WSUpgradeResponse.create_error_response(
                    HTTPStatus.UNAUTHORIZED, body=b"Missing or incomplete Authorization header"
                )
                return WSUpgradeResponseWithListener(resp, None)

            return self._auth_connection(auth)

        server: Server = await ws_create_server(factory, host=self._host, port=self._port)
        self.server: Server = server

    async def close(self) -> None: ...

    async def send(self, message: AdapterMessage, /) -> None: ...
