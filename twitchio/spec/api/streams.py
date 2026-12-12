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
    "CreateStreamMarkerResponse",
    "CreateStreamMarkerResponseData",
    "GetFollowedStreamsResponse",
    "GetFollowedStreamsResponseData",
    "GetFollowedStreamsResponsePagination",
    "GetStreamKeyResponse",
    "GetStreamKeyResponseData",
    "GetStreamMarkersResponse",
    "GetStreamMarkersResponseData",
    "GetStreamMarkersResponseDataVideos",
    "GetStreamMarkersResponseDataVideosMarkers",
    "GetStreamMarkersResponsePagination",
    "GetStreamsResponse",
    "GetStreamsResponseData",
    "GetStreamsResponsePagination",
)


class GetStreamsResponseData(msgspec.Struct, kw_only=True):
    id: str
    user_id: str
    user_login: str
    user_name: str
    game_id: str
    game_name: str
    type: str
    title: str
    tags: list[str] | None
    viewer_count: int
    started_at: str
    language: str
    thumbnail_url: str
    tag_ids: list[str]
    is_mature: bool


class GetStreamsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetStreamsResponse(msgspec.Struct, kw_only=True):
    data: list[GetStreamsResponseData]
    pagination: GetStreamsResponsePagination


class GetFollowedStreamsResponseData(msgspec.Struct, kw_only=True):
    id: str
    user_id: str
    user_login: str
    user_name: str
    game_id: str
    game_name: str
    type: str
    title: str
    viewer_count: int
    started_at: str
    language: str
    thumbnail_url: str
    tag_ids: list[str]
    tags: list[str] | None
    is_mature: bool | None = None


class GetFollowedStreamsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetFollowedStreamsResponse(msgspec.Struct, kw_only=True):
    data: list[GetFollowedStreamsResponseData]
    pagination: GetFollowedStreamsResponsePagination


class GetStreamKeyResponseData(msgspec.Struct, kw_only=True):
    stream_key: str


class GetStreamKeyResponse(msgspec.Struct, kw_only=True):
    data: list[GetStreamKeyResponseData]


class GetStreamMarkersResponseDataVideosMarkers(msgspec.Struct, kw_only=True):
    id: str
    created_at: str
    description: str
    position_seconds: int
    URL: str


class GetStreamMarkersResponseDataVideos(msgspec.Struct, kw_only=True):
    video_id: str
    markers: list[GetStreamMarkersResponseDataVideosMarkers]


class GetStreamMarkersResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    user_name: str
    user_login: str
    videos: list[GetStreamMarkersResponseDataVideos]


class GetStreamMarkersResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetStreamMarkersResponse(msgspec.Struct, kw_only=True):
    data: list[GetStreamMarkersResponseData]
    pagination: GetStreamMarkersResponsePagination


class CreateStreamMarkerResponseData(msgspec.Struct, kw_only=True):
    id: str
    created_at: str
    position_seconds: int
    description: str


class CreateStreamMarkerResponse(msgspec.Struct, kw_only=True):
    data: list[CreateStreamMarkerResponseData]
