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
    "CreatePollResponse",
    "CreatePollResponseData",
    "CreatePollResponseDataChoices",
    "EndPollResponse",
    "EndPollResponseData",
    "EndPollResponseDataChoices",
    "GetPollsResponse",
    "GetPollsResponseData",
    "GetPollsResponseDataChoices",
    "GetPollsResponsePagination",
)


class GetPollsResponseDataChoices(msgspec.Struct, kw_only=True):
    id: str
    title: str
    votes: int
    channel_points_votes: int


class GetPollsResponseData(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    title: str
    choices: list[GetPollsResponseDataChoices]
    channel_points_voting_enabled: bool
    channel_points_per_vote: int
    status: str
    duration: int
    started_at: str
    ended_at: str | None = None


class GetPollsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetPollsResponse(msgspec.Struct, kw_only=True):
    data: list[GetPollsResponseData]
    pagination: GetPollsResponsePagination


class CreatePollResponseDataChoices(msgspec.Struct, kw_only=True):
    id: str
    title: str
    votes: int
    channel_points_votes: int


class CreatePollResponseData(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    title: str
    choices: list[CreatePollResponseDataChoices]
    channel_points_voting_enabled: bool
    channel_points_per_vote: int
    status: str
    duration: int
    started_at: str
    ended_at: str | None = None


class CreatePollResponse(msgspec.Struct, kw_only=True):
    data: list[CreatePollResponseData]


class EndPollResponseDataChoices(msgspec.Struct, kw_only=True):
    id: str
    title: str
    votes: int
    channel_points_votes: int


class EndPollResponseData(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    title: str
    choices: list[EndPollResponseDataChoices]
    channel_points_voting_enabled: bool
    channel_points_per_vote: int
    status: str
    duration: int
    started_at: str
    ended_at: str | None = None


class EndPollResponse(msgspec.Struct, kw_only=True):
    data: list[EndPollResponseData]
