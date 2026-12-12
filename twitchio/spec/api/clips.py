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
    "CreateClipFromVODResponse",
    "CreateClipFromVODResponseData",
    "CreateClipResponse",
    "CreateClipResponseData",
    "GetClipsDownloadResponse",
    "GetClipsDownloadResponseData",
    "GetClipsResponse",
    "GetClipsResponseData",
    "GetClipsResponsePagination",
)


class GetClipsResponseData(msgspec.Struct, kw_only=True):
    id: str
    url: str
    embed_url: str
    broadcaster_id: str
    broadcaster_name: str
    creator_id: str
    creator_name: str
    video_id: str
    game_id: str
    language: str
    title: str
    view_count: int
    created_at: str
    thumbnail_url: str
    duration: float
    vod_offset: int | None
    is_featured: bool


class GetClipsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetClipsResponse(msgspec.Struct, kw_only=True):
    data: list[GetClipsResponseData]
    pagination: GetClipsResponsePagination | None = None


class CreateClipResponseData(msgspec.Struct, kw_only=True):
    id: str
    edit_url: str


class CreateClipResponse(msgspec.Struct, kw_only=True):
    data: list[CreateClipResponseData]


class GetClipsDownloadResponseData(msgspec.Struct, kw_only=True):
    clip_id: str
    landscape_download_url: str | None
    portrait_download_url: str | None


class GetClipsDownloadResponse(msgspec.Struct, kw_only=True):
    data: list[GetClipsDownloadResponseData]


class CreateClipFromVODResponseData(msgspec.Struct, kw_only=True):
    id: str
    edit_url: str


class CreateClipFromVODResponse(msgspec.Struct, kw_only=True):
    data: list[CreateClipFromVODResponseData]
