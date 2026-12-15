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
import base64
import dataclasses
import errno
import hashlib
import logging
import secrets
import sys
import time
from functools import cached_property
from typing import TYPE_CHECKING, Any, TypeVar, Unpack, overload

import aiohttp
import msgspec

from twitchio import __version__
from twitchio.spec.api import *
from twitchio.spec.authentication import *

from .._spec import dump_spec, load_spec
from ..exceptions import *
from ..models import *
from ..models.base import BaseModel
from ..utils import INCOMPLETE, MISSING
from .routes import RequestManager, Route


if TYPE_CHECKING:
    from collections.abc import AsyncIterator

    from twitchio.types_.eventsub import *

    from ..models.user import PartialUser
    from ..tokens import TokenManagerProtocol
    from ..types_.core import IdOr
    from ..types_.requests import (
        AuthorizationCodeTokenRequestT,
        CancelARaidRequestQueryT,
        ClientCredentialsTokenRequestT,
        CreateConduitsRequestBodyT,
        CreateCustomPowerUpRequestBodyT,
        CreateEventSubSubscriptionRequestBodyT,
        DeleteConduitRequestQueryT,
        DeleteCustomPowerUpRequestQueryT,
        DeleteVideosRequestQueryT,
        GetAdScheduleRequestQueryT,
        GetChannelTeamsRequestQueryT,
        GetConduitShardsRequestQueryT,
        GetContentClassificationLabelsRequestQueryT,
        GetEventSubSubscriptionsRequestQueryT,
        GetExtensionAnalyticsRequestQueryT,
        GetGameAnalyticsRequestQueryT,
        GetGamesRequestQueryT,
        GetTeamsRequestQueryT,
        GetTopGamesRequestQueryT,
        GetVideosRequestQueryT,
        RefreshTokenRequestT,
        RevokeTokenRequestT,
        SendWhisperRequestBodyT,
        SnoozeNextAdRequestQueryT,
        StartARaidRequestQueryT,
        StartCommercialRequestBodyT,
        UpdateConduitShardsRequestBodyT,
        UpdateConduitsRequestBodyT,
        UpdateCustomPowerUpRequestBodyT,
    )


UTF_8_ENC = "UTF-8"
ASCII_ENC = "ASCII"
LOGGER: logging.Logger = logging.getLogger(__name__)
ModelT = TypeVar("ModelT", bound=BaseModel[Any])


@dataclasses.dataclass(frozen=True, slots=True)
class PKCEData:
    code_verifier: str
    code_challenge: str
    state: str
    expires: int  # nanoseconds


class HTTPClient:
    def __init__(
        self,
        *,
        session: aiohttp.ClientSession | MISSING = MISSING,
        connector: aiohttp.TCPConnector | MISSING = MISSING,
        client_id: str,
        client_secret: str | None,
        app_token: str | MISSING = MISSING,
        is_dcf: bool = False,
        prefers_user: bool = False,
        token_manager: TokenManagerProtocol | MISSING = MISSING,
    ) -> None:
        self.__session = session
        self.__connector = connector
        self._user_session: bool = session is not MISSING
        self._client_id = client_id
        self._client_secret = client_secret
        self._app_token = app_token
        self._manager = RequestManager(self, is_dcf=is_dcf, prefers_user=prefers_user, token_manager=token_manager)
        self._has_setup: bool = False

        pyver = f"{sys.version_info[0]}.{sys.version_info[1]}"
        ua = "TwitchIOClient (https://github.com/TwitchIO/TwitchIO {0}) Python/{1} aiohttp/{2}"
        self.user_agent: str = ua.format(__version__, pyver, aiohttp.__version__)

    @cached_property
    def headers(self) -> dict[str, str]:
        return {"User-Agent": self.user_agent, "Client-ID": str(self._client_id)}

    async def setup(self) -> None:
        if self._has_setup:
            return

        if self.__session is not MISSING:
            session = self.__session
        else:
            conn = self.__connector if self.__connector is not MISSING else aiohttp.TCPConnector(ttl_dns_cache=300, limit=0)
            session = aiohttp.ClientSession(connector=conn)

        self.__session = session
        self._has_setup = True

        try:
            await self._manager.setup()
        except Exception:
            await self.close()
            raise
        else:
            LOGGER.debug("Completed setup for %s.", type(self).__qualname__)

    def cleanup(self) -> None:
        if not self._user_session and self.__session is not MISSING and self.__session.closed:
            self.__session = MISSING

        self._has_setup = False

    async def close(self) -> None:
        LOGGER.debug("Gracefully closing %s.", type(self).__name__)

        if not self._user_session and self.__session is not MISSING:
            await self.__session.close()

        await self._manager.close()
        self.cleanup()

    @staticmethod
    async def json_or_text(resp: aiohttp.ClientResponse, /) -> dict[str, Any] | str:
        text = await resp.text(encoding=UTF_8_ENC)

        try:
            if "application/json" in resp.headers["content-type"]:
                return load_spec(text)
        except KeyError:
            pass

        return text

    async def request(self, route: Route) -> Any:
        assert self.__session is not MISSING

        while True:
            container = self._manager.update_route(route, extras=self.headers) or self._manager._app_token
            await container.bucket.acquire(route.cost)
            limiter = container.bucket

            method = route.method
            url = route.url

            LOGGER.debug("Attempting request: %r.", route)

            try:
                async with self.__session.request(method, url, headers=route.headers, json=route.json or None) as resp:
                    limiter.update(resp.headers)
                    data = await self.json_or_text(resp)
                    status = resp.status

                    LOGGER.debug("Received response (%s) for %r: %s", status, route, "<redacted>" if route.use_id else data)

                    if status == 204:
                        return

                    if 200 <= status < 300:
                        return data

                    sleep = await self._manager.handle_error_code(route, resp=resp, status=status)

                if sleep:
                    await asyncio.sleep(sleep)

            except (OSError, aiohttp.ServerDisconnectedError) as e:
                if isinstance(e, OSError) and e.errno != errno.ECONNRESET:
                    raise

                sleep = route.update_retries()
                if sleep is None:
                    raise

                await asyncio.sleep(sleep)

    async def request_json[T](self, route: Route, *, cls: type[T] | MISSING = MISSING) -> T:
        route.headers.update({"Accept": "application/json"})
        data = await self.request(route)
        return self._decode_response(data, cls=cls)

    def _decode_response[T](self, data: Any, *, cls: type[T] | MISSING) -> T:
        if cls is MISSING:
            return data

        return msgspec.json.decode(dump_spec(data), type=cls)

    async def request_paginated[T](self, route: Route, *, cls: type[T] | MISSING = MISSING) -> AsyncIterator[T]:
        max_pages = route.max_pages or float("inf")
        max_results = route.max_results or float("inf")

        while True:
            resp: Any = await self.request_json(route)
            data = resp.get("data")

            if isinstance(data, list) and len(data) > max_results:
                resp["data"] = data[: int(max_results)]

            yield self._decode_response(resp, cls=cls)

            max_pages -= 1
            if max_pages <= 0:
                return

            max_results -= len(resp.get("data", []))
            if max_results <= 0:
                return

            pagination = resp.get("pagination")
            cursor = pagination.get("cursor") if isinstance(pagination, dict) else pagination
            if not cursor:
                return

            route.update_params({"after": cursor})

    @overload
    def build_model(self, model: type[ModelT], *, data: Any, key: None) -> ModelT: ...

    @overload
    def build_model(self, model: type[ModelT], *, data: Any, key: str = "data") -> list[ModelT]: ...

    def build_model(self, model: type[ModelT], *, data: Any, key: str | None = "data") -> ModelT | list[ModelT]:
        if key is None:
            return self._bind_model(model, data)

        if isinstance(data, msgspec.Struct):
            return [self._bind_model(model, i) for i in getattr(data, key) or []]

        extras = {k: v for k, v in data.items() if k != key}
        return [self._bind_model(model, {**extras, **i}) for i in data[key] or []]

    def _bind_model(self, model: type[ModelT], data: Any) -> ModelT:
        instance = model(data) if isinstance(data, msgspec.Struct) else model(**data)
        object.__setattr__(instance, "_bound_http", self)
        return instance

    # async def request_asset_head(self) -> ...: ...

    # async def request_asset(self) -> ...: ...

    # OAuth
    async def _oauth_validate(self, token: str) -> ValidateTokenResponse:
        token = token.removeprefix("OAuth ").removeprefix("Bearer ")
        route = Route("GET", "oauth2/validate", use_id=True, headers={"Authorization": f"OAuth {token}"})

        return await self.request_json(route, cls=ValidateTokenResponse)

    async def oauth_validate(self, token: str) -> OAuthValidatePayload:
        resp = await self._oauth_validate(token)
        return self.build_model(OAuthValidatePayload, data=resp, key=None)

    async def _oauth_refresh(self, **kwargs: Unpack[RefreshTokenRequestT]) -> RefreshTokenResponse:
        # NOTE: Can fail with 401; refresh_token is no longer valid
        # NOTE: 400 (Bad Request) is a custom payload response; invalid refresh_token
        # NOTE: client_secret is not required; public apps
        route = Route("POST", "oauth2/token", params=kwargs, use_id=True, encoded=True)
        return await self.request_json(route, cls=RefreshTokenResponse)

    async def oauth_refresh(self, **kwargs: Unpack[RefreshTokenRequestT]) -> OAuthRefreshPayload:
        resp = await self._oauth_refresh(**kwargs)
        return self.build_model(OAuthRefreshPayload, data=resp, key=None)

    async def _oauth_fetch_user_token(
        self, **kwargs: Unpack[AuthorizationCodeTokenRequestT]
    ) -> AuthorizationCodeTokenResponse:
        route = Route("POST", "oauth2/token", params=kwargs, use_id=True, encoded=True)
        return await self.request_json(route, cls=AuthorizationCodeTokenResponse)

    async def oauth_fetch_user_token(self, **kwargs: Unpack[AuthorizationCodeTokenRequestT]) -> OAuthAuthFlowPayload:
        resp = await self._oauth_fetch_user_token(**kwargs)
        return self.build_model(OAuthAuthFlowPayload, data=resp, key=None)

    async def _oauth_fetch_client_credentials(
        self, **kwargs: Unpack[ClientCredentialsTokenRequestT]
    ) -> ClientCredentialsTokenResponse:
        route = Route("POST", "oauth2/token", params=kwargs, use_id=True, encoded=True)
        return await self.request_json(route, cls=ClientCredentialsTokenResponse)

    async def oauth_fetch_client_credentials(
        self, **kwargs: Unpack[ClientCredentialsTokenRequestT]
    ) -> OAuthClientCredentialsPayload:
        resp = await self._oauth_fetch_client_credentials(**kwargs)
        return self.build_model(OAuthClientCredentialsPayload, data=resp, key=None)

    async def oauth_revoke_token(self, **kwargs: Unpack[RevokeTokenRequestT]) -> None:
        # NOTE: 400 Bad Request if the client ID is valid but the access token is not.
        # NOTE: 404 Not Found if the client ID is not valid.
        route = Route("POST", "oauth2/revoke", params=kwargs, use_id=True, encoded=True)
        return await self.request_json(route)

    async def _oauth_dcf(self) -> INCOMPLETE: ...

    async def _oauth_dcf_authorize(self) -> INCOMPLETE: ...

    def _get_auth_url(self) -> INCOMPLETE: ...

    def _pkce_code_verifier(self, size: int = 32, /) -> str:
        if not (32 <= size <= 96):
            raise ValueError("'size' must be between 32 and 96 (bytes).")

        return secrets.token_urlsafe(size)

    def _pkce_code_challenge(self, *, state: str | MISSING = MISSING) -> PKCEData:
        verifier = self._pkce_code_verifier()
        state = state if state is not MISSING else self._pkce_code_verifier()

        hashed = hashlib.sha256(verifier.encode(ASCII_ENC))
        encoded = base64.urlsafe_b64encode(hashed.digest())

        challenge = encoded.rstrip(b"=").decode(ASCII_ENC)
        expires = time.monotonic_ns() + (600 * 10**9)

        return PKCEData(code_challenge=challenge, code_verifier=verifier, state=state, expires=expires)

    # -- Ads --
    async def start_commercial(self, **kwargs: Unpack[StartCommercialRequestBodyT]) -> StartCommercialResponse:
        route = Route("POST", "channels/commercial", could_404=True, json=kwargs)
        return await self.request_json(route, cls=StartCommercialResponse)

    async def get_ad_schedule(self, **kwargs: Unpack[GetAdScheduleRequestQueryT]) -> GetAdScheduleResponse:
        route = Route("GET", "channels/ads", could_404=True, params=kwargs)
        return await self.request_json(route, cls=GetAdScheduleResponse)

    async def snooze_next_ad(self, **kwargs: Unpack[SnoozeNextAdRequestQueryT]) -> SnoozeNextAdResponse:
        route = Route("POST", "channels/ads/schedule/snooze", could_404=True, params=kwargs)
        return await self.request_json(route, cls=SnoozeNextAdResponse)

    # -- Analytics --
    def get_extension_analytics(
        self, *, token_for: str, max_results: int | None = None, **kwargs: Unpack[GetExtensionAnalyticsRequestQueryT]
    ) -> AsyncIterator[GetExtensionAnalyticsResponse]:
        route = Route(
            "GET",
            "analytics/extensions",
            no_app=True,
            could_404=True,
            max_results=max_results,
            params=kwargs,
            token_for=token_for,
        )
        return self.request_paginated(route, cls=GetExtensionAnalyticsResponse)

    def get_game_analytics(
        self, *, token_for: str, max_results: int | None = None, **kwargs: Unpack[GetGameAnalyticsRequestQueryT]
    ) -> AsyncIterator[GetGameAnalyticsResponse]:
        route = Route(
            "GET",
            "analytics/games",
            no_app=True,
            could_404=True,
            max_results=max_results,
            params=kwargs,
            token_for=token_for,
        )
        return self.request_paginated(route, cls=GetGameAnalyticsResponse)

    # -- Bits --
    async def get_bits_leaderboard(self) -> INCOMPLETE: ...
    async def get_cheermotes(self) -> INCOMPLETE: ...
    async def get_custom_powerup(self) -> INCOMPLETE: ...

    async def create_custom_powerup(
        self, *, broadcaster_id: str, **kwargs: Unpack[CreateCustomPowerUpRequestBodyT]
    ) -> CreateCustomPowerUpResponse:
        route = Route("POST", "bits/custom_power_ups", params={"broadcaster_id": broadcaster_id}, json=kwargs)
        return await self.request_json(route, cls=CreateCustomPowerUpResponse)

    async def update_custom_powerup(
        self, *, broadcaster_id: str, id: str, **kwargs: Unpack[UpdateCustomPowerUpRequestBodyT]
    ) -> UpdateCustomPowerUpResponse:
        params = {"broadcaster_id": broadcaster_id, "id": id}
        route = Route("PATCH", "bits/custom_power_ups", could_404=True, params=params, json=kwargs)
        return await self.request_json(route, cls=UpdateCustomPowerUpResponse)

    async def delete_custom_powerup(self, **kwargs: Unpack[DeleteCustomPowerUpRequestQueryT]) -> None:
        route = Route("DELETE", "bits/custom_power_ups", could_404=True, params=kwargs)
        return await self.request(route)

    async def get_extension_transactions(self) -> INCOMPLETE: ...

    # -- Channels --
    async def get_channel_information(self) -> INCOMPLETE: ...
    async def modify_channel_information(self) -> INCOMPLETE: ...
    async def get_channel_editors(self) -> INCOMPLETE: ...
    async def get_followed_channels(self) -> INCOMPLETE: ...
    async def get_channel_followers(self) -> INCOMPLETE: ...

    # -- Channel Points --
    async def create_custom_rewards(self) -> INCOMPLETE: ...
    async def delete_custom_reward(self) -> INCOMPLETE: ...
    async def get_custom_reward(self) -> INCOMPLETE: ...
    async def get_custom_reward_redemption(self) -> INCOMPLETE: ...
    async def update_custom_reward(self) -> INCOMPLETE: ...
    async def update_redemption_status(self) -> INCOMPLETE: ...

    # -- Charity --
    async def get_charity_campaign(self) -> INCOMPLETE: ...
    async def get_charity_campaign_donations(self) -> INCOMPLETE: ...

    # -- Chat --
    async def get_chatters(self) -> INCOMPLETE: ...
    async def get_channel_emotes(self) -> INCOMPLETE: ...
    async def get_global_emotes(self) -> INCOMPLETE: ...
    async def get_emote_sets(self) -> INCOMPLETE: ...
    async def get_channel_chat_badges(self) -> INCOMPLETE: ...
    async def get_global_chat_badges(self) -> INCOMPLETE: ...
    async def get_chat_settings(self) -> INCOMPLETE: ...
    async def get_shared_chat_session(self) -> INCOMPLETE: ...
    async def get_user_emotes(self) -> INCOMPLETE: ...
    async def update_chat_settings(self) -> INCOMPLETE: ...
    async def send_chat_announcement(self) -> INCOMPLETE: ...
    async def send_a_shoutout(self) -> INCOMPLETE: ...
    async def send_chat_message(self) -> INCOMPLETE: ...
    async def get_pinned_chat_message(self) -> INCOMPLETE: ...
    async def pin_chat_message(self) -> INCOMPLETE: ...
    async def update_pinned_chat_message(self) -> INCOMPLETE: ...
    async def unpin_chat_message(self) -> INCOMPLETE: ...
    async def get_user_chat_color(self) -> INCOMPLETE: ...
    async def update_user_chat_color(self) -> INCOMPLETE: ...

    # -- Clips --
    async def create_clip(self) -> INCOMPLETE: ...
    async def create_clip_from_vod(self) -> INCOMPLETE: ...
    async def get_clips(self) -> INCOMPLETE: ...
    async def get_clips_download(self) -> INCOMPLETE: ...

    # -- Conduits --
    async def _get_conduits(self) -> GetConduitsResponse:
        route = Route("GET", "eventsub/conduits")
        return await self.request_json(route, cls=GetConduitsResponse)

    async def get_conduits(self) -> list[Conduit]:
        resp = await self._get_conduits()
        return self.build_model(Conduit, data=resp)

    async def _create_conduits(self, **kwargs: Unpack[CreateConduitsRequestBodyT]) -> CreateConduitsResponse:
        route = Route("POST", "eventsub/conduits", json=kwargs)
        return await self.request_json(route, cls=CreateConduitsResponse)

    async def create_conduits(self, **kwargs: Unpack[CreateConduitsRequestBodyT]) -> list[Conduit]:
        resp = await self._create_conduits(**kwargs)
        return self.build_model(Conduit, data=resp)

    async def _update_conduits(self, **kwargs: Unpack[UpdateConduitsRequestBodyT]) -> UpdateConduitsResponse:
        route = Route("PATCH", "eventsub/conduits", json=kwargs)
        return await self.request_json(route, cls=UpdateConduitsResponse)

    async def update_conduits(self, **kwargs: Unpack[UpdateConduitsRequestBodyT]) -> list[Conduit]:
        resp: UpdateConduitsResponse = await self._update_conduits(**kwargs)
        return self.build_model(Conduit, data=resp)

    async def delete_conduit(self, **kwargs: Unpack[DeleteConduitRequestQueryT]) -> None:
        # NOTE: 400 Bad Request	The id query parameter is required.
        # NOTE: 401 Unauthenticated	Authorization header required with an app access token.
        # NOTE: 404 Conduit not found; Conduit's owner must match the client ID in the access token.
        route = Route("DELETE", "eventsub/conduits", params=kwargs)
        return await self.request(route)

    def get_conduit_shards(self, **kwargs: Unpack[GetConduitShardsRequestQueryT]) -> AsyncIterator[GetConduitShardsResponse]:
        route = Route("GET", "eventsub/conduits/shards", params=kwargs)
        return self.request_paginated(route, cls=GetConduitShardsResponse)

    async def _update_conduit_shards(self, **kwargs: Unpack[UpdateConduitShardsRequestBodyT]) -> UpdateConduitShardsResponse:
        route = Route("PATCH", "eventsub/conduits/shards", could_404=True, json=kwargs)

        return await self.request_json(route, cls=UpdateConduitShardsResponse)

    async def update_conduit_shards(self, **kwargs: Unpack[UpdateConduitShardsRequestBodyT]) -> UpdatedShardPayload:
        resp: UpdateConduitShardsResponse = await self._update_conduit_shards(**kwargs)
        return UpdatedShardPayload(resp)

    # -- CCLs --
    async def get_content_classification_labels(
        self, **kwargs: Unpack[GetContentClassificationLabelsRequestQueryT]
    ) -> GetContentClassificationLabelsResponse:
        route = Route("GET", "content_classification_labels", params=kwargs)
        return await self.request_json(route, cls=GetContentClassificationLabelsResponse)

    # -- Entitlements --
    async def get_drops_entitlements(self) -> INCOMPLETE: ...
    async def update_drops_entitlements(self) -> INCOMPLETE: ...

    # -- Extensions --
    async def get_extension_configuration_segment(self) -> INCOMPLETE: ...
    async def set_extension_configuration_segment(self) -> INCOMPLETE: ...
    async def set_extension_required_configuration(self) -> INCOMPLETE: ...
    async def send_extension_pubsub_message(self) -> INCOMPLETE: ...
    async def get_extension_live_channels(self) -> INCOMPLETE: ...
    async def get_extension_secrets(self) -> INCOMPLETE: ...
    async def create_extension_secret(self) -> INCOMPLETE: ...
    async def send_extension_chat_message(self) -> INCOMPLETE: ...
    async def get_extensions(self) -> INCOMPLETE: ...
    async def get_released_extensions(self) -> INCOMPLETE: ...
    async def get_extension_bits_products(self) -> INCOMPLETE: ...
    async def update_extension_bits_product(self) -> INCOMPLETE: ...

    # -- EventSub --
    async def create_eventsub_subscription(
        self, **kwargs: Unpack[CreateEventSubSubscriptionRequestBodyT]
    ) -> CreateEventSubSubscriptionResponse:
        route = Route("POST", "eventsub/subscriptions", json=kwargs)
        return await self.request_json(route, cls=CreateEventSubSubscriptionResponse)

    async def delete_eventsub_subscription(self) -> INCOMPLETE: ...

    def _get_eventsub_subscriptions(
        self, **kwargs: Unpack[GetEventSubSubscriptionsRequestQueryT]
    ) -> AsyncIterator[GetEventSubSubscriptionsResponse]:
        route = Route("GET", "eventsub/subscriptions", params=kwargs)
        return self.request_paginated(route, cls=GetEventSubSubscriptionsResponse)

    # -- Games --
    def get_top_games(
        self, *, max_results: int | None = None, **kwargs: Unpack[GetTopGamesRequestQueryT]
    ) -> AsyncIterator[GetTopGamesResponse]:
        route = Route("GET", "games/top", max_results=max_results, params=kwargs)
        return self.request_paginated(route, cls=GetTopGamesResponse)

    async def get_games(self, **kwargs: Unpack[GetGamesRequestQueryT]) -> GetGamesResponse:
        route = Route("GET", "games", params=kwargs)
        return await self.request_json(route, cls=GetGamesResponse)

    # -- Goals --
    async def get_creator_goals(self) -> INCOMPLETE: ...

    # -- Guest Star --
    async def get_channel_guest_star_settings(self) -> INCOMPLETE: ...
    async def update_channel_guest_star_settings(self) -> INCOMPLETE: ...
    async def get_guest_star_session(self) -> INCOMPLETE: ...
    async def create_guest_star_session(self) -> INCOMPLETE: ...
    async def end_guest_star_session(self) -> INCOMPLETE: ...
    async def get_guest_star_invites(self) -> INCOMPLETE: ...
    async def send_guest_star_invite(self) -> INCOMPLETE: ...
    async def delete_guest_star_invite(self) -> INCOMPLETE: ...
    async def assign_guest_star_slot(self) -> INCOMPLETE: ...
    async def update_guest_star_slot(self) -> INCOMPLETE: ...
    async def delete_guest_star_slot(self) -> INCOMPLETE: ...
    async def update_guest_star_slot_settings(self) -> INCOMPLETE: ...

    # -- Hype Train --
    async def get_hype_train_status(self) -> INCOMPLETE: ...

    # -- Moderation --
    async def check_automod_status(self) -> INCOMPLETE: ...
    async def manage_held_automod_messages(self) -> INCOMPLETE: ...
    async def get_automod_settings(self) -> INCOMPLETE: ...
    async def update_automod_settings(self) -> INCOMPLETE: ...
    async def get_banned_users(self) -> INCOMPLETE: ...
    async def ban_user(self) -> INCOMPLETE: ...
    async def unban_user(self) -> INCOMPLETE: ...
    async def get_unban_requests(self) -> INCOMPLETE: ...
    async def resolve_unban_requests(self) -> INCOMPLETE: ...
    async def get_blocked_terms(self) -> INCOMPLETE: ...
    async def add_blocked_term(self) -> INCOMPLETE: ...
    async def remove_blocked_term(self) -> INCOMPLETE: ...
    async def delete_chat_messages(self) -> INCOMPLETE: ...
    async def get_moderated_channels(self) -> INCOMPLETE: ...
    async def get_moderators(self) -> INCOMPLETE: ...
    async def add_channel_moderator(self) -> INCOMPLETE: ...
    async def remove_channel_moderator(self) -> INCOMPLETE: ...
    async def get_vips(self) -> INCOMPLETE: ...
    async def add_channel_vip(self) -> INCOMPLETE: ...
    async def remove_channel_vip(self) -> INCOMPLETE: ...
    async def update_shield_mode_status(self) -> INCOMPLETE: ...
    async def get_shield_mode_status(self) -> INCOMPLETE: ...
    async def warn_chat_user(self) -> INCOMPLETE: ...
    async def add_suspicious_status_to_chat_user(self) -> INCOMPLETE: ...
    async def remove_suspicious_status_from_chat_user(self) -> INCOMPLETE: ...

    # -- Polls --
    async def get_polls(self) -> INCOMPLETE: ...
    async def create_poll(self) -> INCOMPLETE: ...
    async def end_poll(self) -> INCOMPLETE: ...

    # -- Predictions --
    async def get_predictions(self) -> INCOMPLETE: ...
    async def create_prediction(self) -> INCOMPLETE: ...
    async def end_prediction(self) -> INCOMPLETE: ...

    # -- Raids --
    async def start_a_raid(self, **kwargs: Unpack[StartARaidRequestQueryT]) -> StartARaidResponse:
        token_for = kwargs["from_broadcaster_id"]
        route = Route("POST", "raids", no_app=True, could_404=True, params=kwargs, token_for=token_for)
        return await self.request_json(route, cls=StartARaidResponse)

    async def cancel_a_raid(self, **kwargs: Unpack[CancelARaidRequestQueryT]) -> None:
        token_for = kwargs["broadcaster_id"]
        route = Route("DELETE", "raids", no_app=True, could_404=True, params=kwargs, token_for=token_for)
        return await self.request(route)

    # -- Schedule --
    async def get_channel_stream_schedule(self) -> INCOMPLETE: ...
    async def get_channel_icalendar(self) -> INCOMPLETE: ...
    async def update_channel_stream_schedule(self) -> INCOMPLETE: ...
    async def create_channel_stream_schedule_segment(self) -> INCOMPLETE: ...
    async def update_channel_stream_schedule_segment(self) -> INCOMPLETE: ...
    async def delete_channel_stream_schedule_segment(self) -> INCOMPLETE: ...

    # -- Search --
    async def search_categories(self) -> INCOMPLETE: ...
    async def search_channels(self) -> INCOMPLETE: ...

    # -- Streams --
    async def get_stream_key(self) -> INCOMPLETE: ...
    async def get_streams(self) -> INCOMPLETE: ...
    async def get_followed_streams(self) -> INCOMPLETE: ...
    async def create_stream_marker(self) -> INCOMPLETE: ...
    async def get_stream_markers(self) -> INCOMPLETE: ...

    # -- Subscriptions --
    async def get_broadcaster_subscriptions(self) -> INCOMPLETE: ...
    async def check_user_subscription(self) -> INCOMPLETE: ...

    # -- Tags --
    async def get_all_stream_tags(self) -> INCOMPLETE: ...
    async def get_stream_tags(self) -> INCOMPLETE: ...

    # -- Teams --
    async def get_channel_teams(self, **kwargs: Unpack[GetChannelTeamsRequestQueryT]) -> GetChannelTeamsResponse:
        route = Route("GET", "teams/channel", could_404=True, params=kwargs)
        return await self.request_json(route, cls=GetChannelTeamsResponse)

    async def get_teams(self, **kwargs: Unpack[GetTeamsRequestQueryT]) -> GetTeamsResponse:
        route = Route("GET", "teams", could_404=True, params=kwargs)
        return await self.request_json(route, cls=GetTeamsResponse)

    # -- Users --
    async def get_users(self) -> INCOMPLETE: ...
    async def update_user(self) -> INCOMPLETE: ...
    async def get_authorization_by_user(self) -> INCOMPLETE: ...
    async def get_user_block_list(self) -> INCOMPLETE: ...
    async def block_user(self) -> INCOMPLETE: ...
    async def unblock_user(self) -> INCOMPLETE: ...
    async def get_user_extensions(self) -> INCOMPLETE: ...
    async def get_user_active_extensions(self) -> INCOMPLETE: ...
    async def update_user_extensions(self) -> INCOMPLETE: ...

    # -- Videos --
    def get_videos(
        self, *, max_results: int | None = None, **kwargs: Unpack[GetVideosRequestQueryT]
    ) -> AsyncIterator[GetVideosResponse]:
        route = Route("GET", "videos", could_404=True, max_results=max_results, params=kwargs)
        return self.request_paginated(route, cls=GetVideosResponse)

    async def delete_videos(self, *, token_for: str, **kwargs: Unpack[DeleteVideosRequestQueryT]) -> DeleteVideosResponse:
        route = Route("DELETE", "videos", no_app=True, params=kwargs, token_for=token_for)
        return await self.request_json(route, cls=DeleteVideosResponse)

    # -- Whispers --
    async def send_whisper(
        self, *, from_user_id: str, to_user_id: IdOr[PartialUser], **kwargs: Unpack[SendWhisperRequestBodyT]
    ) -> None:
        params = {"from_user_id": from_user_id, "to_user_id": to_user_id}
        route = Route("POST", "whispers", no_app=True, could_404=True, params=params, json=kwargs, token_for=from_user_id)
        return await self.request(route)
