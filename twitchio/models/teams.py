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

from typing import TYPE_CHECKING, override

from ..utils import parse_timestamp
from .base import IdentifiableBaseModel, model_transform
from .user import PartialUser


if TYPE_CHECKING:
    import datetime

    from ..spec.api.teams import GetChannelTeamsResponseData, GetTeamsResponseData


__all__ = ("ChannelTeam", "PartialTeam", "Team")


@model_transform()
class PartialTeam(IdentifiableBaseModel):
    """A team on Twitch, with only its ID and name.

    Attributes
    ----------
    id: str
        The ID of the team.
    name: str | None
        The name of the team. ``None`` if it is not known.
    """

    __slots__ = ("id", "name")
    __id_kind__ = "Team"

    def __init__(self, id: str, name: str | None = None) -> None:
        self.id: str = id
        self.name: str | None = name

    @override
    def __repr__(self) -> str:
        return f"{type(self).__name__}(id={self.id}, name={self.name})"

    async def fetch(self) -> Team:
        """Fetch the full details of this team, including its members.

        Returns
        -------
        Team
            The team.

        Raises
        ------
        NotFoundError
            Twitch has no team with this ID.
        """
        resp = await self._http.get_teams(id=self.id)
        return self._http.build_model(Team, data=resp.data[0], key=None)


@model_transform()
class _BaseTeam(PartialTeam):
    __slots__ = (
        "background_image_url",
        "banner_url",
        "created_at",
        "display_name",
        "info",
        "thumbnail_url",
        "updated_at",
    )
    __id_kind__ = "Team"

    if TYPE_CHECKING:
        name: str  # ty: ignore[incompatible-mutable-override]

    def __init__(self, data: GetChannelTeamsResponseData | GetTeamsResponseData) -> None:
        super().__init__(id=data.id, name=data.team_name)
        self.display_name: str = data.team_display_name
        self.info: str = data.info
        self.background_image_url: str | None = data.background_image_url or None
        self.banner_url: str | None = data.banner or None
        self.thumbnail_url: str | None = data.thumbnail_url or None
        self.created_at: datetime.datetime | None = None if data.created_at is None else parse_timestamp(data.created_at)
        self.updated_at: datetime.datetime | None = None if data.updated_at is None else parse_timestamp(data.updated_at)


@model_transform()
class ChannelTeam(_BaseTeam):
    """A team that a channel is a member of.

    The members of the team are not included. Use :meth:`fetch` to fetch them.

    Attributes
    ----------
    id: str
        The ID of the team.
    name: str
        The name of the team.
    display_name: str
        The display name of the team.
    info: str
        The description of the team. This may contain Markdown, HTML and newlines.
    background_image_url: str | None
        The URL of the background image. ``None`` if it is not set.
    banner_url: str | None
        The URL of the banner. ``None`` if it is not set.
    thumbnail_url: str | None
        The URL of the logo. ``None`` if it is not set.
    created_at: datetime.datetime | None
        When the team was created. ``None`` if it is not available.
    updated_at: datetime.datetime | None
        When the team was last updated. ``None`` if it is not available.
    """

    __slots__ = ()
    __id_kind__ = "Team"


@model_transform()
class Team(_BaseTeam):
    """A team on Twitch, including its members.

    Attributes
    ----------
    id: str
        The ID of the team.
    name: str
        The name of the team.
    display_name: str
        The display name of the team.
    info: str
        The description of the team. This may contain Markdown, HTML and newlines.
    background_image_url: str | None
        The URL of the background image. ``None`` if it is not set.
    banner_url: str | None
        The URL of the banner. ``None`` if it is not set.
    thumbnail_url: str | None
        The URL of the logo. ``None`` if it is not set.
    created_at: datetime.datetime | None
        When the team was created. ``None`` if it is not available.
    updated_at: datetime.datetime | None
        When the team was last updated. ``None`` if it is not available.
    users: list[PartialUser]
        The members of the team. Empty if the team has no members.
    """

    __slots__ = ("users",)
    __id_kind__ = "Team"

    def __init__(self, data: GetTeamsResponseData) -> None:
        super().__init__(data)
        self.users: list[PartialUser] = [
            PartialUser(id=user.user_id, login=user.user_login, display_name=user.user_name) for user in data.users or []
        ]
