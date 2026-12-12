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

    from ..spec.api.analytics import GetExtensionAnalyticsResponseData, GetGameAnalyticsResponseData


__all__ = ("ExtensionAnalytics", "GameAnalytics")


class AnalyticsReport(BaseModel[Any]):
    __slots__ = ("ended_at", "id", "started_at", "type", "url")

    def __init__(self, data: GetExtensionAnalyticsResponseData | GetGameAnalyticsResponseData, *, id: str) -> None:
        self.id: str = id
        self.url: str = data.URL
        self.type: str = data.type
        self.started_at: datetime.datetime = parse_timestamp(data.date_range.started_at)
        self.ended_at: datetime.datetime = parse_timestamp(data.date_range.ended_at)

    @override
    def __repr__(self) -> str:
        return f"{type(self).__name__}(id={self.id}, started_at={self.started_at}, ended_at={self.ended_at})"


@model_transform()
class ExtensionAnalytics(AnalyticsReport):
    """An analytics report for an extension.

    Attributes
    ----------
    id: str
        The ID of the extension the report was generated for.
    url: str
        The URL used to download the report as a CSV file. This is only valid for 5 minutes.
    type: str
        The type of report.
    started_at: datetime.datetime
        The earliest date the report contains data for. This can differ from the date requested.
    ended_at: datetime.datetime
        The latest date the report contains data for. This can differ from the date requested.
    """

    __slots__ = ()

    def __init__(self, data: GetExtensionAnalyticsResponseData) -> None:
        super().__init__(data, id=data.extension_id)


@model_transform()
class GameAnalytics(AnalyticsReport):
    """An analytics report for a game.

    Attributes
    ----------
    id: str
        The ID of the game the report was generated for.
    url: str
        The URL used to download the report as a CSV file. This is only valid for 5 minutes.
    type: str
        The type of report.
    started_at: datetime.datetime
        The earliest date the report contains data for. This can differ from the date requested.
    ended_at: datetime.datetime
        The latest date the report contains data for. This can differ from the date requested.
    """

    __slots__ = ()

    def __init__(self, data: GetGameAnalyticsResponseData) -> None:
        super().__init__(data, id=data.game_id)
