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

from .base import IdentifiableBaseModel, model_transform


if TYPE_CHECKING:
    from ..spec.api.games import GetGamesResponseData, GetTopGamesResponseData


__all__ = ("Game", "PartialGame")


@model_transform()
class PartialGame(IdentifiableBaseModel):
    """A game or category on Twitch, with only its ID and name.

    Attributes
    ----------
    id: str
        The ID of the game.
    name: str | None
        The name of the game. ``None`` if it is not known.
    """

    __slots__ = ("id", "name")
    __id_kind__ = "Game"

    def __init__(self, id: str, name: str | None = None) -> None:
        self.id: str = id
        self.name: str | None = name

    @override
    def __repr__(self) -> str:
        return f"{type(self).__name__}(id={self.id}, name={self.name})"

    async def fetch(self) -> Game | None:
        """Fetch the full details of this game.

        Returns
        -------
        Game | None
            The game, or ``None`` if Twitch has no game with this ID.
        """
        resp = await self._http.get_games(id=[self.id])
        return self._http.build_model(Game, data=resp.data[0], key=None) if resp.data else None


@model_transform()
class Game(PartialGame):
    """A game or category on Twitch.

    Attributes
    ----------
    id: str
        The ID of the game.
    name: str
        The name of the game.
    box_art_url: str
        The URL of the box art. This is a template; replace ``{width}`` and ``{height}`` with the size wanted, in pixels.
    igdb_id: str | None
        The ID of the game on `IGDB <https://www.igdb.com/>`_. ``None`` if it is not available.
    """

    __slots__ = ("box_art_url", "igdb_id")
    __id_kind__ = "Game"

    if TYPE_CHECKING:
        name: str  # ty: ignore[incompatible-mutable-override]

    def __init__(self, data: GetGamesResponseData | GetTopGamesResponseData) -> None:
        super().__init__(id=data.id, name=data.name)
        self.box_art_url: str = data.box_art_url
        self.igdb_id: str | None = data.igdb_id or None
