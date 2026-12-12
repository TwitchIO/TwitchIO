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
    "GetDropsEntitlementsResponse",
    "GetDropsEntitlementsResponseData",
    "GetDropsEntitlementsResponsePagination",
    "UpdateDropsEntitlementsResponse",
    "UpdateDropsEntitlementsResponseData",
)


class GetDropsEntitlementsResponseData(msgspec.Struct, kw_only=True):
    id: str
    benefit_id: str
    timestamp: str
    user_id: str
    game_id: str
    fulfillment_status: str
    last_updated: str


class GetDropsEntitlementsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetDropsEntitlementsResponse(msgspec.Struct, kw_only=True):
    data: list[GetDropsEntitlementsResponseData]
    pagination: GetDropsEntitlementsResponsePagination | None = None


class UpdateDropsEntitlementsResponseData(msgspec.Struct, kw_only=True):
    status: str
    ids: list[str]


class UpdateDropsEntitlementsResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateDropsEntitlementsResponseData]
