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

import datetime
from typing import TYPE_CHECKING, Any, Literal, override

from ..utils import _duration_to_seconds, parse_timestamp
from .base import BaseModel, IdentifiableBaseModel, model_transform
from .user import PartialUser


if TYPE_CHECKING:
    from collections.abc import AsyncIterator

    from ..http import HTTPClient
    from ..spec.api.videos import GetVideosResponseData, GetVideosResponseDataMutedSegments
    from ..types_.requests import GetVideosRequestQueryT


__all__ = ("MutedSegment", "PartialVideo", "Video")


THUMBNAIL_WIDTH = 320
THUMBNAIL_HEIGHT = 180


@model_transform()
class PartialVideo(IdentifiableBaseModel):
    """A video on Twitch, with only its ID.

    Attributes
    ----------
    id: str
        The ID of the video.
    """

    __slots__ = ("id",)
    __id_kind__ = "Video"

    def __init__(self, id: str) -> None:
        self.id: str = id

    @override
    def __repr__(self) -> str:
        return f"{type(self).__name__}(id={self.id})"

    async def fetch(self) -> Video | None:
        """Fetch the full details of this video.

        Returns
        -------
        Video | None
            The video, or ``None`` if Twitch has no video with this ID.
        """
        resp = await anext(self._http.get_videos(id=[self.id]))
        return self._http.build_model(Video, data=resp.data[0], key=None) if resp.data else None


@model_transform()
class MutedSegment(BaseModel[Any]):
    """A part of a video whose audio was muted, because Twitch detected copyrighted music in it.

    Attributes
    ----------
    offset: datetime.timedelta
        How far into the video the segment starts.
    duration: datetime.timedelta
        The length of the segment.
    """

    __slots__ = ("duration", "offset")

    def __init__(self, data: GetVideosResponseDataMutedSegments) -> None:
        self.offset: datetime.timedelta = datetime.timedelta(seconds=data.offset)
        self.duration: datetime.timedelta = datetime.timedelta(seconds=data.duration)

    @override
    def __repr__(self) -> str:
        return f"MutedSegment(offset={self.offset}, duration={self.duration})"


@model_transform()
class Video(PartialVideo):
    """A video on Twitch.

    Attributes
    ----------
    id: str
        The ID of the video.
    user: PartialUser
        The user who owns the video.
    title: str
        The title of the video.
    description: str
        The description of the video.
    type: Literal["archive", "highlight", "upload", "past_premiere", "premiere_upload"]
        The type of video. ``"archive"`` is a past broadcast. ``"past_premiere"`` and ``"premiere_upload"`` are only
        returned when fetching videos by ID.
    duration: str
        The length of the video, as given by Twitch. This is in hours (h), minutes (m) and seconds (s), with units that
        would be zero at the start left out. For example ``"3m21s"`` or ``"1h0m5s"``. See :attr:`duration_seconds` for
        the length in seconds.
    url: str
        The URL of the video.
    thumbnail_url: str
        The URL of the thumbnail, which is ``320`` by ``180`` pixels. Twitch does not support other sizes.
    view_count: int
        The number of times the video has been viewed.
    language: str
        The ISO 639-1 code of the video's language, such as ``"en"``, or ``"other"`` if it is not supported by Twitch.
    created_at: datetime.datetime
        When the video was created.
    published_at: datetime.datetime | None
        When the video was published. ``None`` if it is not available.
    stream_id: str | None
        The ID of the stream the video came from. ``None`` if the video is not a past broadcast.
    muted_segments: list[MutedSegment]
        The parts of the video whose audio was muted. Always empty when fetched with an app token.
    """

    __slots__ = (
        "created_at",
        "description",
        "duration",
        "language",
        "muted_segments",
        "published_at",
        "stream_id",
        "thumbnail_url",
        "title",
        "type",
        "url",
        "user",
        "view_count",
    )
    __id_kind__ = "Video"

    def __init__(self, data: GetVideosResponseData) -> None:
        super().__init__(id=data.id)
        self.user: PartialUser = PartialUser(id=data.user_id, login=data.user_login, display_name=data.user_name)
        self.title: str = data.title
        self.description: str = data.description
        self.type: Literal["archive", "highlight", "upload", "past_premiere", "premiere_upload"] = data.type  # type: ignore
        self.duration: str = data.duration
        self.url: str = data.url
        self.thumbnail_url: str = data.thumbnail_url.replace("%{width}", str(THUMBNAIL_WIDTH)).replace(
            "%{height}", str(THUMBNAIL_HEIGHT)
        )
        self.view_count: int = data.view_count
        self.language: str = data.language
        self.created_at: datetime.datetime = parse_timestamp(data.created_at)
        self.published_at: datetime.datetime | None = (
            None if data.published_at is None else parse_timestamp(data.published_at)
        )
        self.stream_id: str | None = data.stream_id or None
        self.muted_segments: list[MutedSegment] = [MutedSegment(segment) for segment in data.muted_segments or []]

    @property
    def duration_seconds(self) -> int:
        """The length of the video in seconds.

        This converts :attr:`duration`, such as ``"1h0m5s"``, to seconds, such as ``3605``.

        Raises
        ------
        ValueError
            The duration was not in the expected format.
        """
        return _duration_to_seconds(self.duration)

    @override
    def __repr__(self) -> str:
        return f"Video(id={self.id}, title={self.title!r}, type={self.type})"


async def _fetch_videos(
    http: HTTPClient,
    *,
    type: Literal["all", "archive", "highlight", "upload"],
    period: Literal["all", "day", "month", "week"],
    sort: Literal["time", "trending", "views"],
    language: str | None,
    max_results: int | None,
    user_id: str | None = None,
    game_id: str | None = None,
) -> AsyncIterator[Video]:
    query: GetVideosRequestQueryT = {
        "type": type,
        "period": period,
        "sort": sort,
        "first": 100 if max_results is None else max(1, min(max_results, 100)),
    }

    if user_id is not None:
        query["user_id"] = user_id
    if game_id is not None:
        query["game_id"] = game_id
    if language is not None:
        query["language"] = language

    async for page in http.get_videos(max_results=max_results, **query):
        for video in http.build_model(Video, data=page):
            yield video
