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

from typing import TYPE_CHECKING, Any, override

from ..utils import parse_timestamp
from .base import BaseModel, model_transform


if TYPE_CHECKING:
    import datetime

    from ..spec.api.ads import GetAdScheduleResponseData, SnoozeNextAdResponseData, StartCommercialResponseData


__all__ = ("AdSchedule", "CommercialStart", "SnoozeAd")


@model_transform()
class CommercialStart(BaseModel[Any]):
    """The result of starting a commercial.

    Attributes
    ----------
    length: int
        The length of the commercial, in seconds. This may be lower than requested, if the request was longer than the
        channel's maximum ad break length.
    message: str
        A message indicating whether Twitch was able to serve an ad.
    retry_after: int
        The number of seconds to wait before another commercial can be started.
    """

    __slots__ = ("length", "message", "retry_after")

    def __init__(self, data: StartCommercialResponseData) -> None:
        self.length: int = data.length
        self.message: str = data.message
        self.retry_after: int = data.retry_after

    @override
    def __repr__(self) -> str:
        return f"CommercialStart(length={self.length}, retry_after={self.retry_after})"


@model_transform()
class AdSchedule(BaseModel[Any]):
    """The ad schedule of a channel.

    Attributes
    ----------
    snooze_count: int
        The number of snoozes available.
    snooze_refresh_at: datetime.datetime | None
        When an additional snooze will be gained. ``None`` if the maximum number of snoozes is already available.
    next_ad_at: datetime.datetime | None
        When the next ad is scheduled. ``None`` if no ad is scheduled or the channel is not live.
    duration: int
        The length of the upcoming ad break, in seconds.
    last_ad_at: datetime.datetime | None
        When the last ad break ran. ``None`` if the channel has not run an ad or is not live.
    preroll_free_time: int
        The amount of pre-roll free time remaining, in seconds. ``0`` if the channel is not currently pre-roll free.
    """

    __slots__ = ("duration", "last_ad_at", "next_ad_at", "preroll_free_time", "snooze_count", "snooze_refresh_at")

    def __init__(self, data: GetAdScheduleResponseData) -> None:
        self.snooze_count: int = data.snooze_count
        self.snooze_refresh_at: datetime.datetime | None = (
            parse_timestamp(data.snooze_refresh_at) if data.snooze_refresh_at else None
        )
        self.next_ad_at: datetime.datetime | None = parse_timestamp(data.next_ad_at) if data.next_ad_at else None
        self.duration: int = data.duration
        self.last_ad_at: datetime.datetime | None = parse_timestamp(data.last_ad_at) if data.last_ad_at else None
        self.preroll_free_time: int = data.preroll_free_time

    @override
    def __repr__(self) -> str:
        return f"AdSchedule(next_ad_at={self.next_ad_at}, duration={self.duration}, snooze_count={self.snooze_count})"


@model_transform()
class SnoozeAd(BaseModel[Any]):
    """The result of snoozing the next ad.

    Attributes
    ----------
    snooze_count: int
        The number of snoozes remaining.
    snooze_refresh_at: datetime.datetime | None
        When an additional snooze will be gained.
    next_ad_at: datetime.datetime | None
        When the next ad is now scheduled.
    """

    __slots__ = ("next_ad_at", "snooze_count", "snooze_refresh_at")

    def __init__(self, data: SnoozeNextAdResponseData) -> None:
        self.snooze_count: int = data.snooze_count
        self.snooze_refresh_at: datetime.datetime | None = (
            parse_timestamp(data.snooze_refresh_at) if data.snooze_refresh_at else None
        )
        self.next_ad_at: datetime.datetime | None = parse_timestamp(data.next_ad_at) if data.next_ad_at else None

    @override
    def __repr__(self) -> str:
        return f"SnoozeAd(next_ad_at={self.next_ad_at}, snooze_count={self.snooze_count})"
