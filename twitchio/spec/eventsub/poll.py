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
    "ChannelPollBeginEvent",
    "ChannelPollBeginEventBitsVoting",
    "ChannelPollBeginEventChannelPointsVoting",
    "ChannelPollBeginEventChoices",
    "ChannelPollEndEvent",
    "ChannelPollEndEventBitsVoting",
    "ChannelPollEndEventChannelPointsVoting",
    "ChannelPollEndEventChoices",
    "ChannelPollProgressEvent",
    "ChannelPollProgressEventBitsVoting",
    "ChannelPollProgressEventChannelPointsVoting",
    "ChannelPollProgressEventChoices",
)


class ChannelPollBeginEventChoices(msgspec.Struct, kw_only=True):
    id: str
    title: str


class ChannelPollBeginEventBitsVoting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    amount_per_vote: int


class ChannelPollBeginEventChannelPointsVoting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    amount_per_vote: int


class ChannelPollBeginEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    choices: list[ChannelPollBeginEventChoices]
    bits_voting: ChannelPollBeginEventBitsVoting
    channel_points_voting: ChannelPollBeginEventChannelPointsVoting
    started_at: str
    ends_at: str


class ChannelPollEndEventChoices(msgspec.Struct, kw_only=True):
    id: str
    title: str
    bits_votes: int
    channel_points_votes: int
    votes: int


class ChannelPollEndEventBitsVoting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    amount_per_vote: int


class ChannelPollEndEventChannelPointsVoting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    amount_per_vote: int


class ChannelPollEndEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    choices: list[ChannelPollEndEventChoices]
    bits_voting: ChannelPollEndEventBitsVoting
    channel_points_voting: ChannelPollEndEventChannelPointsVoting
    status: str
    started_at: str
    ended_at: str


class ChannelPollProgressEventChoices(msgspec.Struct, kw_only=True):
    id: str
    title: str
    bits_votes: int
    channel_points_votes: int
    votes: int


class ChannelPollProgressEventBitsVoting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    amount_per_vote: int


class ChannelPollProgressEventChannelPointsVoting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    amount_per_vote: int


class ChannelPollProgressEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    choices: list[ChannelPollProgressEventChoices]
    bits_voting: ChannelPollProgressEventBitsVoting
    channel_points_voting: ChannelPollProgressEventChannelPointsVoting
    started_at: str
    ends_at: str
