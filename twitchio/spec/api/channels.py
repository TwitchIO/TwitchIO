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
    "GetChannelEditorsResponse",
    "GetChannelEditorsResponseData",
    "GetChannelFollowersResponse",
    "GetChannelFollowersResponseData",
    "GetChannelFollowersResponsePagination",
    "GetChannelInformationResponse",
    "GetChannelInformationResponseData",
    "GetFollowedChannelsResponse",
    "GetFollowedChannelsResponseData",
    "GetFollowedChannelsResponsePagination",
    "ModifyChannelInformationResponse",
)


class GetChannelInformationResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    broadcaster_language: str
    game_name: str
    game_id: str
    title: str
    delay: int
    tags: list[str]
    content_classification_labels: list[str]
    is_branded_content: bool


class GetChannelInformationResponse(msgspec.Struct, kw_only=True):
    data: list[GetChannelInformationResponseData]


class ModifyChannelInformationResponse(msgspec.Struct, kw_only=True):
    pass


class GetChannelEditorsResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    user_name: str
    created_at: str


class GetChannelEditorsResponse(msgspec.Struct, kw_only=True):
    data: list[GetChannelEditorsResponseData]


class GetFollowedChannelsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    followed_at: str


class GetFollowedChannelsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetFollowedChannelsResponse(msgspec.Struct, kw_only=True):
    data: list[GetFollowedChannelsResponseData]
    pagination: GetFollowedChannelsResponsePagination
    total: int


class GetChannelFollowersResponseData(msgspec.Struct, kw_only=True):
    followed_at: str
    user_id: str
    user_login: str
    user_name: str


class GetChannelFollowersResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetChannelFollowersResponse(msgspec.Struct, kw_only=True):
    data: list[GetChannelFollowersResponseData]
    pagination: GetChannelFollowersResponsePagination
    total: int
