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

from __future__ import annotations

import asyncio
import logging
from typing import TYPE_CHECKING, Any, Self, Unpack, override

from twitchio._context import _current_client, _open_clients, _unregister_client
from twitchio.types_.requests import CreateEventSubSubscriptionRequestBodyT

from .caches import BoundedCache
from .dispatcher import EventDispatcher
from .enums import SubscriptionType, TransportMethod
from .eventsub import Subscription
from .exceptions import *
from .http import HTTPClient
from .models.ccls import ContentClassificationLabel
from .models.game import Game
from .models.teams import Team
from .models.videos import Video
from .tokens import BaseTokenManager
from .utils import DEFERRED, MISSING
from .websockets import WebsocketManager


if TYPE_CHECKING:
    from collections.abc import AsyncIterator, Callable, Sequence

    from twitchio.eventsub.conditions import AnyCondition
    from twitchio.models.conduits import Conduit
    from twitchio.spec.api.eventsub import GetEventSubSubscriptionsResponseData
    from twitchio.types_.core import IdOr, NonStrSequenceOrSet
    from twitchio.types_.requests import CreateEventSubSubscriptionRequestBodyT, GetGamesRequestQueryT, GetTeamsRequestQueryT

    from .models.game import PartialGame

    # from .spec.import SubscriptionCreateRequest, SubscriptionResponseT
    from .models.message import Message
    from .models.teams import PartialTeam
    from .models.videos import PartialVideo
    from .spec.api import CreateEventSubSubscriptionResponse
    from .types_.clients import ClientOptionsT


LOGGER: logging.Logger = logging.getLogger(__name__)


class Client:
    def __init__(self, **options: Unpack[ClientOptionsT]) -> None:
        self._client_id: str = options.get("client_id")
        self._client_secret: str | None = options.get("client_secret")
        self._dcf: bool = options.get("dcf", False)

        if not self._dcf and not self._client_secret:  # ty: ignore[truthiness-test-of-none-union]
            raise RuntimeError("Client must use a 'client_secret' when not set to 'dcf'.")

        session = options.get("session", MISSING)
        connector = options.get("connector", MISSING)
        token_manager = options.get("token_manager", BaseTokenManager()) or MISSING

        message_cache = options.get("message_cache_size")
        if message_cache is not None:
            if message_cache <= 0:
                raise ValueError("'message_cache_size' parameter must be greater than 0.")

            self._message_cache: BoundedCache[str, Message] | MISSING = BoundedCache(maxlen=message_cache)
        else:
            self._message_cache = MISSING

        self._http = HTTPClient(
            client_id=self._client_id,
            client_secret=self._client_secret,
            session=session,
            connector=connector,
            is_dcf=self._dcf,
            token_manager=token_manager,
        )
        self._events = EventDispatcher(client=self)
        self._sockets = WebsocketManager(self)

        self._has_setup: bool = False
        self._raw_events = options.get("enable_raw_events", False)
        self.__stop_event = asyncio.Event()

    @property
    def dispatcher(self) -> EventDispatcher:
        return self._events

    @property
    def http(self) -> HTTPClient:
        return self._http

    @override
    def __repr__(self) -> str:
        return "Client()"

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *args: Any, **kwargs: Any) -> None:
        await self.close()

    async def _event_message(self, message: Message) -> None:
        if self._message_cache is not MISSING and message.id is not None:
            self._message_cache.push(message.id, message)

    async def _setup(self) -> None:
        self._events._base_subscribe(name="event_message", listener=self._event_message)

    async def setup(self) -> None: ...

    async def post_setup(self) -> None: ...

    def _set_context(self) -> None:
        _current_client.set(self)
        _open_clients.add(self)

    async def start(self) -> None:
        try:
            await self.login()
        except Exception as e:
            await self.close()
            raise e

        await self.post_setup()

        await self.__stop_event.wait()

    async def login(self) -> None:
        if self.__stop_event.is_set():
            raise RuntimeError(f"Cannot start {type(self).__name__} after it has been stopped.")

        self._set_context()

        if not self._http._has_setup:
            await self._http.setup()

        if not self._sockets._has_setup:
            await self._sockets.setup()

        if not self._has_setup:
            self._has_setup = True
            await self._setup()
            await self.setup()

    def run(
        self,
        *,
        debug: bool | None = None,
        loop_factory: Callable[..., asyncio.AbstractEventLoop] | None = None,
    ) -> None:
        async def runner() -> None:
            async with self:
                await self.start()

        try:
            asyncio.run(runner(), debug=debug, loop_factory=loop_factory)
        except KeyboardInterrupt:
            pass

    async def close(self) -> None:
        if self.__stop_event.is_set():
            return

        try:
            await self._http.close()
            await self._sockets.shutdown()
            self._events.cleanup()
        finally:
            _unregister_client(self)
            self.__stop_event.set()

    # Games
    async def fetch_games[T: IdOr[PartialGame]](
        self,
        *,
        ids: NonStrSequenceOrSet[T] = (),
        names: NonStrSequenceOrSet[str] = (),
        igdb_ids: NonStrSequenceOrSet[str] = (),
    ) -> list[Game]:
        """Fetch games by their ID, name or IGDB ID.

        At least one ID or name is required, and up to ``100`` can be provided in total.

        Parameters
        ----------
        ids: NonStrSequenceOrSet[str | int | PartialGame]
            The IDs of the games to fetch.
        names: NonStrSequenceOrSet[str]
            The names of the games to fetch. Each must exactly match the game's title.
        igdb_ids: NonStrSequenceOrSet[str]
            The `IGDB <https://www.igdb.com/>`_ IDs of the games to fetch.

        Returns
        -------
        list[Game]
            The games that were found. Games that could not be found are not included.

        Raises
        ------
        ValueError
            No IDs or names were provided, or more than ``100`` were provided in total.
        """
        params: GetGamesRequestQueryT = {"id": [*ids], "name": names, "igdb_id": igdb_ids}

        if not 1 <= len(params["id"]) + len(params["name"]) + len(params["igdb_id"]) <= 100:
            raise ValueError("Between 1 and 100 'ids', 'names' and 'igdb_ids' must be provided in total.")

        resp = await self._http.get_games(**params)
        return self._http.build_model(Game, data=resp)

    async def fetch_top_games(self, *, max_results: int | None = None) -> AsyncIterator[Game]:
        """Fetch the games with the most current viewers, in descending order.

        Parameters
        ----------
        max_results: int | None
            The maximum number of games to fetch. Defaults to ``None``, which fetches all available games.

        Yields
        ------
        Game
            A game, ordered by its number of viewers.
        """
        first = 100 if max_results is None else max(1, min(max_results, 100))

        async for page in self._http.get_top_games(first=first, max_results=max_results):
            for game in self._http.build_model(Game, data=page):
                yield game

    # CCLs
    async def fetch_content_classification_labels(self, *, locale: str = "en-US") -> list[ContentClassificationLabel]:
        """Fetch the Content Classification Labels (CCLs) that can be applied to a channel.

        Parameters
        ----------
        locale: str
            The locale to fetch the names and descriptions in, such as ``"de-DE"``. Defaults to ``"en-US"``. If the locale
            is not supported, Twitch uses the closest supported locale, or ``"en-US"`` if there is none.

        Returns
        -------
        list[ContentClassificationLabel]
            The labels.
        """
        resp = await self._http.get_content_classification_labels(locale=locale)
        return self._http.build_model(ContentClassificationLabel, data=resp)

    # Videos
    async def fetch_videos[T: IdOr[PartialVideo]](self, *, ids: NonStrSequenceOrSet[T]) -> list[Video]:
        """Fetch videos by their ID.

        Use :meth:`PartialUser.fetch_videos` or :meth:`PartialGame.fetch_videos` to fetch the videos of a user or game.

        Parameters
        ----------
        ids: NonStrSequenceOrSet[str | int | PartialVideo]
            The videos, or IDs of the videos, to fetch. Between ``1`` and ``100`` can be provided.

        Returns
        -------
        list[Video]
            The videos that were found. Videos that could not be found are not included.

        Raises
        ------
        ValueError
            No IDs, or more than ``100``, were provided.
        """
        videos: list[IdOr[PartialVideo]] = [*ids]
        if not 1 <= len(videos) <= 100:
            raise ValueError("Between 1 and 100 'ids' must be provided.")

        resp = await anext(self._http.get_videos(id=videos))
        return self._http.build_model(Video, data=resp)

    # Teams
    async def fetch_team(self, *, id: IdOr[PartialTeam] | None = None, name: str | None = None) -> Team:
        """Fetch a team by its ID or name.

        Exactly one of ``id`` and ``name`` is required.

        Parameters
        ----------
        id: str | int | PartialTeam | None
            The team, or ID of the team, to fetch.
        name: str | None
            The name of the team to fetch. This is not the display name.

        Returns
        -------
        Team
            The team, including its members.

        Raises
        ------
        ValueError
            Neither or both of ``id`` and ``name`` were provided.
        NotFoundError
            The team could not be found.
        """
        params: GetTeamsRequestQueryT

        if id is not None and name is None:
            params = {"id": id}
        elif name is not None and id is None:
            params = {"name": name}
        else:
            raise ValueError("Exactly one of 'id' and 'name' must be provided.")

        resp = await self._http.get_teams(**params)
        return self._http.build_model(Team, data=resp.data[0], key=None)

    async def _subscribe(
        self,
        subscription: Subscription[Any],
        *,
        transport: TransportMethod,
        session_id: str | MISSING = MISSING,
        conduit_id: str | MISSING = MISSING,
        callback: str | MISSING = MISSING,
        secret: str | MISSING = MISSING,
    ) -> CreateEventSubSubscriptionResponse:
        if transport is TransportMethod.WEBSOCKET:
            extras = {"session_id": session_id}
        elif transport is TransportMethod.CONDUIT:
            extras = {"conduit_id": conduit_id}
        else:
            assert transport is TransportMethod.WEBHOOK
            extras = {"callback": callback, "secret": secret}

        data: CreateEventSubSubscriptionRequestBodyT = {
            **subscription._data,
            "transport": {"method": transport.value, **extras},
        }  # type: ignore
        return await self._http.create_eventsub_subscription(**data)

    async def raw_subscribe_websocket(
        self, subscription: Subscription[Any], *, session_id: str
    ) -> CreateEventSubSubscriptionResponse:
        return await self._subscribe(
            subscription,
            transport=TransportMethod.WEBSOCKET,
            session_id=session_id,
        )

    async def raw_subscribe_webhook(
        self,
        subscription: Subscription[Any],
        *,
        callback: str,
        secret: str,
    ) -> CreateEventSubSubscriptionResponse:
        return await self._subscribe(
            subscription,
            transport=TransportMethod.WEBHOOK,
            callback=callback,
            secret=secret,
        )

    async def raw_subscribe_conduit(
        self, subscription: Subscription[Any], *, conduit_id: str
    ) -> CreateEventSubSubscriptionResponse:
        return await self._subscribe(
            subscription,
            transport=TransportMethod.CONDUIT,
            conduit_id=conduit_id,
        )


class ManagedClient(Client):
    def __init__(
        self,
        conduit_id: str | MISSING = MISSING,
        subscriptions: Sequence[Subscription[Any]] | MISSING = MISSING,
        **options: Unpack[ClientOptionsT],
    ) -> None:
        if options.get("dcf") is True:
            raise RuntimeError("The 'dcf' option is not supported by ManagedClient.")

        super().__init__(**options)
        self._subscriptions: Sequence[Subscription[Any]] | MISSING = subscriptions
        self._conduit_id: str | MISSING = conduit_id
        self._conduit: Conduit | DEFERRED = DEFERRED

    @property
    def conduit(self) -> Conduit | None:
        return self._conduit if self._conduit is not DEFERRED else None

    @override
    async def post_setup(self) -> None: ...

    @override
    async def _setup(self) -> None:
        await super()._setup()
        await self._setup_flow()

    async def _setup_flow(self) -> None:
        conduit: Conduit | None = None
        conduits = await self._http.get_conduits()

        for c in conduits:
            if c.id == self._conduit_id:
                conduit = c
                break

        if not conduit and self._conduit_id is not MISSING:
            raise MissingConduitError(f"Conduit with ID {self._conduit_id} could not be found.")
        elif conduit:
            LOGGER.info("Provided Conduit found: '%s'. Attempting to take ownership.", conduit.id)
        elif conduits:
            conduit = conduits[0]
            LOGGER.info("Conduit found: '%s'. Attempting to take ownership.", conduit.id)

        if not conduit:
            LOGGER.info("No current Conduit found: Attempting to create a new one.")
            conduit = (await self._http.create_conduits(shard_count=2))[0]
            LOGGER.info("New Conduit created: %s.", conduit.id)

        self._conduit = conduit
        await self._subscription_flow()
        LOGGER.info("Successfully set up conduit: '%s'.", conduit.id)

    async def _subscription_flow(self) -> None:
        if self._conduit is DEFERRED:
            raise RuntimeError(f"Missing Conduit on {self.__class__.__name__!r}. Conduit has not been set yet.")

        LOGGER.debug("Starting subscription flow for conduit: '%s'.", self._conduit.id)
        current: list[Subscription[AnyCondition]] = []

        LOGGER.debug("Fetching current subscriptions for conduit: '%s'.", self._conduit.id)
        async for page in self._http._get_eventsub_subscriptions(conduit_id=str(self._conduit.id)):
            data: list[GetEventSubSubscriptionsResponseData] | None = page.data

            to_extend = [
                Subscription(type=SubscriptionType(s.type), version=s.version or "1", condition=s.condition) for s in data
            ]
            current.extend(to_extend)  # type: ignore

        unique = set(current)
        provided: set[Subscription[AnyCondition]] = set(self._subscriptions) if self._subscriptions is not MISSING else set()
        to_add = provided - unique

        if to_add:
            LOGGER.info("Adding %d subscriptions for conduit: '%s'.", len(to_add), self._conduit.id)
            await self._conduit.subscribe(to_add)
