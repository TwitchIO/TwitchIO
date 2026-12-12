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
    "ChannelPredictionBeginEvent",
    "ChannelPredictionBeginEventOutcomes",
    "ChannelPredictionEndEvent",
    "ChannelPredictionEndEventOutcomes",
    "ChannelPredictionEndEventOutcomesTopPredictors",
    "ChannelPredictionLockEvent",
    "ChannelPredictionLockEventOutcomes",
    "ChannelPredictionLockEventOutcomesTopPredictors",
    "ChannelPredictionProgressEvent",
    "ChannelPredictionProgressEventOutcomes",
    "ChannelPredictionProgressEventOutcomesTopPredictors",
)


class ChannelPredictionBeginEventOutcomes(msgspec.Struct, kw_only=True):
    id: str
    title: str
    color: str


class ChannelPredictionBeginEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    outcomes: list[ChannelPredictionBeginEventOutcomes]
    started_at: str
    locks_at: str


class ChannelPredictionEndEventOutcomesTopPredictors(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    channel_points_won: int
    channel_points_used: int


class ChannelPredictionEndEventOutcomes(msgspec.Struct, kw_only=True):
    id: str
    title: str
    color: str
    users: int
    channel_points: int
    top_predictors: list[ChannelPredictionEndEventOutcomesTopPredictors]


class ChannelPredictionEndEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    winning_outcome_id: str
    outcomes: list[ChannelPredictionEndEventOutcomes]
    status: str
    started_at: str
    ended_at: str


class ChannelPredictionLockEventOutcomesTopPredictors(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    channel_points_won: int | None
    channel_points_used: int


class ChannelPredictionLockEventOutcomes(msgspec.Struct, kw_only=True):
    id: str
    title: str
    color: str
    users: int
    channel_points: int
    top_predictors: list[ChannelPredictionLockEventOutcomesTopPredictors]


class ChannelPredictionLockEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    outcomes: list[ChannelPredictionLockEventOutcomes]
    started_at: str
    locked_at: str


class ChannelPredictionProgressEventOutcomesTopPredictors(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    channel_points_won: int | None
    channel_points_used: int


class ChannelPredictionProgressEventOutcomes(msgspec.Struct, kw_only=True):
    id: str
    title: str
    color: str
    users: int
    channel_points: int
    top_predictors: list[ChannelPredictionProgressEventOutcomesTopPredictors]


class ChannelPredictionProgressEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    outcomes: list[ChannelPredictionProgressEventOutcomes]
    started_at: str
    locks_at: str
