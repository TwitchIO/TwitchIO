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
    "GetAdScheduleResponse",
    "GetAdScheduleResponseData",
    "SnoozeNextAdResponse",
    "SnoozeNextAdResponseData",
    "StartCommercialResponse",
    "StartCommercialResponseData",
)


class GetAdScheduleResponseData(msgspec.Struct, kw_only=True):
    snooze_count: int
    snooze_refresh_at: int
    next_ad_at: int
    duration: int
    last_ad_at: int
    preroll_free_time: int


class GetAdScheduleResponse(msgspec.Struct, kw_only=True):
    data: list[GetAdScheduleResponseData]


class SnoozeNextAdResponseData(msgspec.Struct, kw_only=True):
    snooze_count: int
    snooze_refresh_at: int
    next_ad_at: int


class SnoozeNextAdResponse(msgspec.Struct, kw_only=True):
    data: list[SnoozeNextAdResponseData]


class StartCommercialResponseData(msgspec.Struct, kw_only=True):
    length: int
    message: str
    retry_after: int


class StartCommercialResponse(msgspec.Struct, kw_only=True):
    data: list[StartCommercialResponseData]
