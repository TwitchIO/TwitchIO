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
    "SearchCategoriesResponse",
    "SearchCategoriesResponseData",
    "SearchCategoriesResponsePagination",
    "SearchChannelsResponse",
    "SearchChannelsResponseData",
    "SearchChannelsResponsePagination",
)


class SearchCategoriesResponseData(msgspec.Struct, kw_only=True):
    box_art_url: str
    name: str
    id: str


class SearchCategoriesResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class SearchCategoriesResponse(msgspec.Struct, kw_only=True):
    data: list[SearchCategoriesResponseData]
    pagination: SearchCategoriesResponsePagination


class SearchChannelsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_language: str
    broadcaster_login: str
    display_name: str
    game_id: str
    game_name: str
    id: str
    is_live: bool
    tag_ids: list[str]
    tags: list[str]
    thumbnail_url: str
    title: str
    started_at: str


class SearchChannelsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class SearchChannelsResponse(msgspec.Struct, kw_only=True):
    data: list[SearchChannelsResponseData]
    pagination: SearchChannelsResponsePagination
