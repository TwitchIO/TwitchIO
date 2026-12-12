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

from typing import Any

import msgspec


__all__ = (
    "CreateEventSubSubscriptionResponse",
    "CreateEventSubSubscriptionResponseData",
    "CreateEventSubSubscriptionResponseDataTransport",
    "DeleteEventSubSubscriptionResponse",
    "GetEventSubSubscriptionsResponse",
    "GetEventSubSubscriptionsResponseData",
    "GetEventSubSubscriptionsResponseDataTransport",
    "GetEventSubSubscriptionsResponsePagination",
)


class GetEventSubSubscriptionsResponseDataTransport(msgspec.Struct, kw_only=True):
    method: str
    callback: str | None = None
    session_id: str | None = None
    connected_at: str | None = None
    disconnected_at: str | None = None
    conduit_id: str | None = None


class GetEventSubSubscriptionsResponseData(msgspec.Struct, kw_only=True):
    id: str
    status: str
    type: str
    version: str
    condition: dict[str, Any] | msgspec.UnsetType = msgspec.UNSET
    created_at: str
    transport: GetEventSubSubscriptionsResponseDataTransport
    cost: int
    is_batching_enabled: bool | None = None


class GetEventSubSubscriptionsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetEventSubSubscriptionsResponse(msgspec.Struct, kw_only=True):
    data: list[GetEventSubSubscriptionsResponseData]
    total: int
    total_cost: int
    max_total_cost: int
    pagination: GetEventSubSubscriptionsResponsePagination


class CreateEventSubSubscriptionResponseDataTransport(msgspec.Struct, kw_only=True):
    method: str
    callback: str | None = None
    session_id: str | None = None
    connected_at: str | None = None
    conduit_id: str | None = None


class CreateEventSubSubscriptionResponseData(msgspec.Struct, kw_only=True):
    id: str
    status: str
    type: str
    version: str
    condition: dict[str, Any] | msgspec.UnsetType = msgspec.UNSET
    created_at: str
    transport: CreateEventSubSubscriptionResponseDataTransport
    cost: int
    is_batching_enabled: bool | None = None


class CreateEventSubSubscriptionResponse(msgspec.Struct, kw_only=True):
    data: list[CreateEventSubSubscriptionResponseData]
    total: int
    total_cost: int
    max_total_cost: int


class DeleteEventSubSubscriptionResponse(msgspec.Struct, kw_only=True):
    pass
