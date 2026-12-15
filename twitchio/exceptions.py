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

from typing import TYPE_CHECKING, Any


if TYPE_CHECKING:
    from collections.abc import Mapping

    from .http.clients import Route


__all__ = (
    "BadRequestError",
    "BroadcasterActionError",
    "ChatterException",
    "ForbiddenError",
    "HTTPException",
    "MissingCLIParamError",
    "MissingConditionError",
    "MissingConduitError",
    "MissingTokenError",
    "NotFoundError",
    "RatelimitOverflowError",
    "RatelimitedError",
    "SubscriptionException",
    "TwitchIOException",
    "TwitchServerError",
    "UnauthorizedError",
    "VideoDeleteError",
    "WebsocketConnectionError",
    "WebsocketException",
)

# TODO: Docs...


class TwitchIOException(Exception): ...


class ChatterException(TwitchIOException): ...


class BroadcasterActionError(ChatterException): ...


# HTTP
class HTTPException(TwitchIOException):
    def __init__(
        self,
        msg: str | None = None,
        /,
        *,
        route: Route,
        status: int | None = None,
        extras: Mapping[Any, Any] | None = None,
    ) -> None:
        self.route = route
        self.status = status
        self.extras = extras
        super().__init__(msg)


class TwitchServerError(HTTPException): ...


class MissingTokenError(HTTPException):
    def __init__(self, msg: str | None = None, /, *, route: Route) -> None:
        super().__init__(msg, route=route)


class UnauthorizedError(HTTPException): ...


class VideoDeleteError(UnauthorizedError):
    """Raised when a batch of videos could not be deleted.

    Videos are deleted in batches, and Twitch deletes none of the videos in a batch if any of them can't be deleted.
    Batches before the one that failed have already been deleted, and can't be restored.

    Attributes
    ----------
    deleted: list[str]
        The IDs of the videos that were deleted before the failure.
    failed: list[str]
        The IDs of the videos in the batch that failed. At least one of them could not be deleted.
    """

    def __init__(
        self,
        msg: str | None = None,
        /,
        *,
        route: Route,
        status: int | None = None,
        extras: Mapping[Any, Any] | None = None,
        deleted: list[str],
        failed: list[str],
    ) -> None:
        super().__init__(msg, route=route, status=status, extras=extras)
        self.deleted = deleted
        self.failed = failed


class ForbiddenError(HTTPException): ...


class NotFoundError(HTTPException): ...


class BadRequestError(HTTPException): ...


# Ratelimits
class RatelimitedError(HTTPException): ...


class RatelimitOverflowError(TwitchIOException):
    def __init__(self, waiters: int, limit: int) -> None:
        super().__init__(f"Ratelimited (slow down): ({waiters}) requests are currently waiting [max: {limit}]")
        self.waiters = waiters
        self.limit = limit


# ...
class MissingCLIParamError(TwitchIOException): ...


class WebsocketException(TwitchIOException): ...


class WebsocketConnectionError(WebsocketException): ...


class SubscriptionException(TwitchIOException): ...


class MissingConditionError(SubscriptionException): ...


class MissingConduitError(TwitchIOException): ...
