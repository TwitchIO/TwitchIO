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
    "CreateChannelStreamScheduleSegmentResponse",
    "CreateChannelStreamScheduleSegmentResponseData",
    "CreateChannelStreamScheduleSegmentResponseDataSegments",
    "CreateChannelStreamScheduleSegmentResponseDataSegmentsCategory",
    "CreateChannelStreamScheduleSegmentResponseDataVacation",
    "DeleteChannelStreamScheduleSegmentResponse",
    "GetChannelICalendarResponse",
    "GetChannelStreamScheduleResponse",
    "GetChannelStreamScheduleResponseData",
    "GetChannelStreamScheduleResponseDataSegments",
    "GetChannelStreamScheduleResponseDataSegmentsCategory",
    "GetChannelStreamScheduleResponseDataVacation",
    "GetChannelStreamScheduleResponsePagination",
    "UpdateChannelStreamScheduleResponse",
    "UpdateChannelStreamScheduleSegmentResponse",
    "UpdateChannelStreamScheduleSegmentResponseData",
    "UpdateChannelStreamScheduleSegmentResponseDataSegments",
    "UpdateChannelStreamScheduleSegmentResponseDataSegmentsCategory",
    "UpdateChannelStreamScheduleSegmentResponseDataVacation",
)


class GetChannelStreamScheduleResponseDataSegmentsCategory(msgspec.Struct, kw_only=True):
    id: str
    name: str


class GetChannelStreamScheduleResponseDataSegments(msgspec.Struct, kw_only=True):
    id: str
    start_time: str
    end_time: str | None
    title: str
    canceled_until: str | None
    category: GetChannelStreamScheduleResponseDataSegmentsCategory | None
    is_recurring: bool


class GetChannelStreamScheduleResponseDataVacation(msgspec.Struct, kw_only=True):
    start_time: str
    end_time: str


class GetChannelStreamScheduleResponseData(msgspec.Struct, kw_only=True):
    segments: list[GetChannelStreamScheduleResponseDataSegments]
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    vacation: GetChannelStreamScheduleResponseDataVacation | None


class GetChannelStreamScheduleResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetChannelStreamScheduleResponse(msgspec.Struct, kw_only=True):
    data: GetChannelStreamScheduleResponseData
    pagination: GetChannelStreamScheduleResponsePagination


class GetChannelICalendarResponse(msgspec.Struct, kw_only=True):
    pass


class CreateChannelStreamScheduleSegmentResponseDataSegmentsCategory(msgspec.Struct, kw_only=True):
    id: str
    name: str


class CreateChannelStreamScheduleSegmentResponseDataSegments(msgspec.Struct, kw_only=True):
    id: str
    start_time: str
    end_time: str
    title: str
    canceled_until: str | None
    category: CreateChannelStreamScheduleSegmentResponseDataSegmentsCategory | None
    is_recurring: bool


class CreateChannelStreamScheduleSegmentResponseDataVacation(msgspec.Struct, kw_only=True):
    start_time: str
    end_time: str


class CreateChannelStreamScheduleSegmentResponseData(msgspec.Struct, kw_only=True):
    segments: list[CreateChannelStreamScheduleSegmentResponseDataSegments]
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    vacation: CreateChannelStreamScheduleSegmentResponseDataVacation | None


class CreateChannelStreamScheduleSegmentResponse(msgspec.Struct, kw_only=True):
    data: CreateChannelStreamScheduleSegmentResponseData


class UpdateChannelStreamScheduleSegmentResponseDataSegmentsCategory(msgspec.Struct, kw_only=True):
    id: str
    name: str


class UpdateChannelStreamScheduleSegmentResponseDataSegments(msgspec.Struct, kw_only=True):
    id: str
    start_time: str
    end_time: str | None
    title: str
    canceled_until: str | None
    category: UpdateChannelStreamScheduleSegmentResponseDataSegmentsCategory | None
    is_recurring: bool


class UpdateChannelStreamScheduleSegmentResponseDataVacation(msgspec.Struct, kw_only=True):
    start_time: str
    end_time: str


class UpdateChannelStreamScheduleSegmentResponseData(msgspec.Struct, kw_only=True):
    segments: list[UpdateChannelStreamScheduleSegmentResponseDataSegments]
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    vacation: UpdateChannelStreamScheduleSegmentResponseDataVacation | None


class UpdateChannelStreamScheduleSegmentResponse(msgspec.Struct, kw_only=True):
    data: UpdateChannelStreamScheduleSegmentResponseData


class DeleteChannelStreamScheduleSegmentResponse(msgspec.Struct, kw_only=True):
    pass


class UpdateChannelStreamScheduleResponse(msgspec.Struct, kw_only=True):
    pass
