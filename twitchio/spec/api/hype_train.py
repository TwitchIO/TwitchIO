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
    "GetHypeTrainStatusResponse",
    "GetHypeTrainStatusResponseData",
    "GetHypeTrainStatusResponseDataAllTimeHigh",
    "GetHypeTrainStatusResponseDataCurrent",
    "GetHypeTrainStatusResponseDataCurrentSharedTrainParticipants",
    "GetHypeTrainStatusResponseDataCurrentTopContributions",
    "GetHypeTrainStatusResponseDataSharedAllTimeHigh",
)


class GetHypeTrainStatusResponseDataCurrentTopContributions(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    type: str
    total: int


class GetHypeTrainStatusResponseDataCurrentSharedTrainParticipants(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str


class GetHypeTrainStatusResponseDataCurrent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    level: int
    total: int
    progress: int
    goal: int
    top_contributions: list[GetHypeTrainStatusResponseDataCurrentTopContributions]
    shared_train_participants: list[GetHypeTrainStatusResponseDataCurrentSharedTrainParticipants] | None
    started_at: str
    expires_at: str
    type: str
    is_shared_train: bool


class GetHypeTrainStatusResponseDataAllTimeHigh(msgspec.Struct, kw_only=True):
    level: int
    total: int
    achieved_at: str


class GetHypeTrainStatusResponseDataSharedAllTimeHigh(msgspec.Struct, kw_only=True):
    level: int
    total: int
    achieved_at: str


class GetHypeTrainStatusResponseData(msgspec.Struct, kw_only=True):
    current: GetHypeTrainStatusResponseDataCurrent | None
    all_time_high: GetHypeTrainStatusResponseDataAllTimeHigh | None
    shared_all_time_high: GetHypeTrainStatusResponseDataSharedAllTimeHigh | None


class GetHypeTrainStatusResponse(msgspec.Struct, kw_only=True):
    data: list[GetHypeTrainStatusResponseData]
