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
    "HypeTrainBeginEvent",
    "HypeTrainBeginEventSharedTrainParticipants",
    "HypeTrainBeginEventTopContributions",
    "HypeTrainEndEvent",
    "HypeTrainEndEventSharedTrainParticipants",
    "HypeTrainEndEventTopContributions",
    "HypeTrainProgressEvent",
    "HypeTrainProgressEventSharedTrainParticipants",
    "HypeTrainProgressEventTopContributions",
)


class HypeTrainBeginEventTopContributions(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    type: str
    total: int


class HypeTrainBeginEventSharedTrainParticipants(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str


class HypeTrainBeginEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    total: int
    progress: int
    goal: int
    top_contributions: list[HypeTrainBeginEventTopContributions]
    level: int
    all_time_high_level: int
    all_time_high_total: int
    shared_train_participants: list[HypeTrainBeginEventSharedTrainParticipants] | None
    started_at: str
    expires_at: str
    type: str
    is_shared_train: bool


class HypeTrainEndEventTopContributions(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    type: str
    total: int


class HypeTrainEndEventSharedTrainParticipants(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str


class HypeTrainEndEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    total: int
    top_contributions: list[HypeTrainEndEventTopContributions]
    level: int
    shared_train_participants: list[HypeTrainEndEventSharedTrainParticipants] | None
    started_at: str
    cooldown_ends_at: str
    ended_at: str
    type: str
    is_shared_train: bool


class HypeTrainProgressEventTopContributions(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    type: str
    total: int


class HypeTrainProgressEventSharedTrainParticipants(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str


class HypeTrainProgressEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    total: int
    progress: int
    goal: int
    top_contributions: list[HypeTrainProgressEventTopContributions]
    level: int
    shared_train_participants: list[HypeTrainProgressEventSharedTrainParticipants] | None
    started_at: str
    expires_at: str
    type: str
    is_shared_train: bool
