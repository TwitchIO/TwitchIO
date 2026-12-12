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

import msgspec


__all__ = (
    "CheckUserSubscriptionResponse",
    "CheckUserSubscriptionResponseData",
    "GetBroadcasterSubscriptionsResponse",
    "GetBroadcasterSubscriptionsResponseData",
    "GetBroadcasterSubscriptionsResponsePagination",
)


class GetBroadcasterSubscriptionsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    gifter_id: str
    gifter_login: str
    gifter_name: str
    is_free_trial: bool
    is_gift: bool
    plan_name: str
    tier: str
    user_id: str
    user_name: str
    user_login: str


class GetBroadcasterSubscriptionsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetBroadcasterSubscriptionsResponse(msgspec.Struct, kw_only=True):
    data: list[GetBroadcasterSubscriptionsResponseData]
    pagination: GetBroadcasterSubscriptionsResponsePagination | None = None
    points: int | None = None
    total: int | None = None


class CheckUserSubscriptionResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    gifter_id: str | None = None
    gifter_login: str | None = None
    gifter_name: str | None = None
    is_free_trial: bool
    is_gift: bool
    tier: str


class CheckUserSubscriptionResponse(msgspec.Struct, kw_only=True):
    data: list[CheckUserSubscriptionResponseData]
