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
    "GetExtensionAnalyticsResponse",
    "GetExtensionAnalyticsResponseData",
    "GetExtensionAnalyticsResponseDataDateRange",
    "GetExtensionAnalyticsResponsePagination",
    "GetGameAnalyticsResponse",
    "GetGameAnalyticsResponseData",
    "GetGameAnalyticsResponseDataDateRange",
    "GetGameAnalyticsResponsePagination",
)


class GetExtensionAnalyticsResponseDataDateRange(msgspec.Struct, kw_only=True):
    started_at: str
    ended_at: str


class GetExtensionAnalyticsResponseData(msgspec.Struct, kw_only=True):
    extension_id: str
    URL: str
    type: str
    date_range: GetExtensionAnalyticsResponseDataDateRange


class GetExtensionAnalyticsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetExtensionAnalyticsResponse(msgspec.Struct, kw_only=True):
    data: list[GetExtensionAnalyticsResponseData]
    pagination: GetExtensionAnalyticsResponsePagination | None = None


class GetGameAnalyticsResponseDataDateRange(msgspec.Struct, kw_only=True):
    started_at: str
    ended_at: str


class GetGameAnalyticsResponseData(msgspec.Struct, kw_only=True):
    game_id: str
    URL: str
    type: str
    date_range: GetGameAnalyticsResponseDataDateRange


class GetGameAnalyticsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetGameAnalyticsResponse(msgspec.Struct, kw_only=True):
    data: list[GetGameAnalyticsResponseData]
    pagination: GetGameAnalyticsResponsePagination | None = None
