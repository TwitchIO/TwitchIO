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
    "DeleteVideosResponse",
    "GetVideosResponse",
    "GetVideosResponseData",
    "GetVideosResponseDataMutedSegments",
    "GetVideosResponsePagination",
)


class GetVideosResponseDataMutedSegments(msgspec.Struct, kw_only=True):
    duration: int
    offset: int


class GetVideosResponseData(msgspec.Struct, kw_only=True):
    id: str
    stream_id: str | None
    user_id: str
    user_login: str
    user_name: str
    title: str
    description: str
    created_at: str
    published_at: str | None
    url: str
    thumbnail_url: str
    viewable: str
    view_count: int
    language: str
    type: str
    duration: str
    muted_segments: list[GetVideosResponseDataMutedSegments] | None


class GetVideosResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetVideosResponse(msgspec.Struct, kw_only=True):
    data: list[GetVideosResponseData]
    pagination: GetVideosResponsePagination


class DeleteVideosResponse(msgspec.Struct, kw_only=True):
    data: list[str]
