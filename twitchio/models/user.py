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

import itertools
from typing import TYPE_CHECKING, Literal, Never, override

from ..exceptions import BroadcasterActionError, UnauthorizedError, VideoDeleteError
from ..utils import INCOMPLETE, _date_to_datetime_with_z
from .base import IdentifiableBaseModel, model_transform
lazy from .ads import AdSchedule, CommercialStart, SnoozeAd
lazy from .analytics import ExtensionAnalytics, GameAnalytics
lazy from .raids import PendingRaid
lazy from .teams import ChannelTeam
lazy from .videos import _fetch_videos


if TYPE_CHECKING:
    import datetime
    from collections.abc import AsyncIterator

    from twitchio.spec.eventsub import ChannelChatMessageEvent

    from ..types_.core import IdOr, NonStrSequenceOrSet
    from ..types_.requests import GetExtensionAnalyticsRequestQueryT, GetGameAnalyticsRequestQueryT
    from .game import PartialGame
    from .message import Message
    from .videos import PartialVideo, Video


class PartialUser(IdentifiableBaseModel):
    __slots__ = ("display_name", "id", "login")
    __id_kind__ = "User"

    def __init__(
        self,
        id: str,
        login: str | None = None,
        name: str | None = None,
        display_name: str | None = None,
    ) -> None:
        self.id: str = id
        self.login = login if login is not None else name
        self.display_name = display_name

        if self.login is None and display_name is not None and display_name.isascii():
            self.login = display_name.lower()

    @override
    def __repr__(self) -> str:
        return f"{type(self).__name__}(id={self.id}, login={self.login}, display_name={self.display_name})"

    # Ads
    async def start_commercial(self, *, length: int) -> CommercialStart:
        """Start a commercial on this channel.

        The broadcaster must be a partner or affiliate and currently live. Requires the ``channel:edit:commercial`` scope.

        Parameters
        ----------
        length: int
            The length of the commercial, in seconds. Twitch caps this to the channel's maximum ad break length, which is
            ``180`` seconds for most channels.

        Returns
        -------
        CommercialStart
            The length of the commercial and how long to wait before starting another.
        """
        resp = await self._http.start_commercial(broadcaster_id=self.id, length=length)
        return self._http.build_model(CommercialStart, data=resp.data[0], key=None)

    async def fetch_ad_schedule(self) -> AdSchedule:
        """Fetch the ad schedule of this channel.

        Requires the ``channel:read:ads`` scope.

        Returns
        -------
        AdSchedule
            The ad schedule of this channel.
        """
        resp = await self._http.get_ad_schedule(broadcaster_id=self.id)
        return self._http.build_model(AdSchedule, data=resp.data[0], key=None)

    async def snooze_next_ad(self) -> SnoozeAd:
        """Push back the next scheduled mid-roll ad on this channel by 5 minutes.

        The channel must be live with an upcoming scheduled ad. Requires the ``channel:manage:ads`` scope.

        Returns
        -------
        SnoozeAd
            The remaining snoozes and the new time of the next ad.
        """
        resp = await self._http.snooze_next_ad(broadcaster_id=self.id)
        return self._http.build_model(SnoozeAd, data=resp.data[0], key=None)

    # Analytics
    async def fetch_extension_analytics(
        self,
        *,
        extension_id: str | None = None,
        type: Literal["overview_v2"] = "overview_v2",
        started_at: datetime.date | None = None,
        ended_at: datetime.date | None = None,
        max_results: int | None = None,
    ) -> AsyncIterator[ExtensionAnalytics]:
        """Fetch analytics reports for the extensions owned by this user.

        Requires a user token for this user with the ``analytics:read:extensions`` scope. App tokens are not supported.

        Data can take up to two days to be available.

        Parameters
        ----------
        extension_id: str | None
            The client ID of the extension to fetch a report for. Defaults to ``None``, which fetches a report for each
            extension owned by this user.
        type: Literal["overview_v2"]
            The type of report to fetch.
        started_at: datetime.date | None
            The first date to include in the reports. Must be provided together with ``ended_at``. Defaults to ``None``,
            which includes all available data since January 31, 2018.
        ended_at: datetime.date | None
            The last date to include in the reports. Must be provided together with ``started_at``.
        max_results: int | None
            The maximum number of reports to fetch. Defaults to ``None``, which fetches all available reports.

        Yields
        ------
        ExtensionAnalytics
            A report, including the URL used to download it.

        Raises
        ------
        ValueError
            Only one of ``started_at`` and ``ended_at`` was provided.
        """
        params: GetExtensionAnalyticsRequestQueryT = {"type": type}

        if extension_id is not None:
            params["extension_id"] = extension_id

        if started_at is not None and ended_at is not None:
            params["started_at"] = _date_to_datetime_with_z(started_at)
            params["ended_at"] = _date_to_datetime_with_z(ended_at)
        elif started_at is not None or ended_at is not None:
            raise ValueError("'started_at' and 'ended_at' must be provided together.")

        async for page in self._http.get_extension_analytics(token_for=self.id, max_results=max_results, **params):
            for report in self._http.build_model(ExtensionAnalytics, data=page):
                yield report

    async def fetch_game_analytics(
        self,
        *,
        game_id: IdOr[PartialGame] | None = None,
        type: Literal["overview_v2"] = "overview_v2",
        started_at: datetime.date | None = None,
        ended_at: datetime.date | None = None,
        max_results: int | None = None,
    ) -> AsyncIterator[GameAnalytics]:
        """Fetch analytics reports for the games owned by this user.

        Requires a user token for this user with the ``analytics:read:games`` scope. App tokens are not supported.

        Data can take up to two days to be available.

        Parameters
        ----------
        game_id: str | int | PartialGame | None
            The game, or ID of the game, to fetch a report for. Defaults to ``None``, which fetches a report for each
            game owned by this user.
        type: Literal["overview_v2"]
            The type of report to fetch.
        started_at: datetime.date | None
            The first date to include in the reports. Must be provided together with ``ended_at``. Defaults to ``None``,
            which includes all available data for the last 365 days.
        ended_at: datetime.date | None
            The last date to include in the reports. Must be provided together with ``started_at``.
        max_results: int | None
            The maximum number of reports to fetch. Defaults to ``None``, which fetches all available reports.

        Yields
        ------
        GameAnalytics
            A report, including the URL used to download it.

        Raises
        ------
        ValueError
            Only one of ``started_at`` and ``ended_at`` was provided.
        """
        params: GetGameAnalyticsRequestQueryT = {"type": type}

        if game_id is not None:
            params["game_id"] = game_id

        if started_at is not None and ended_at is not None:
            params["started_at"] = _date_to_datetime_with_z(started_at)
            params["ended_at"] = _date_to_datetime_with_z(ended_at)
        elif started_at is not None or ended_at is not None:
            raise ValueError("'started_at' and 'ended_at' must be provided together.")

        async for page in self._http.get_game_analytics(token_for=self.id, max_results=max_results, **params):
            for report in self._http.build_model(GameAnalytics, data=page):
                yield report

    # Bits
    async def fetch_bits_leaderboard(self) -> INCOMPLETE: ...

    async def fetch_cheermotes(self) -> INCOMPLETE: ...

    async def fetch_custom_powerups(self) -> INCOMPLETE: ...

    # Channels
    async def fetch_channel_info(self) -> INCOMPLETE: ...

    async def modify_channel(self) -> INCOMPLETE: ...

    async def fetch_editors(self) -> INCOMPLETE: ...

    async def fetch_followed_channels(self) -> INCOMPLETE: ...

    async def fetch_followers(self) -> INCOMPLETE: ...

    # Channel Points
    async def create_custom_reward(self) -> INCOMPLETE: ...

    async def fetch_custom_rewards(self) -> INCOMPLETE: ...

    async def update_custom_reward(self) -> INCOMPLETE: ...

    async def delete_custom_reward(self) -> INCOMPLETE: ...

    # Charity
    async def fetch_charity_campaign(self) -> INCOMPLETE: ...

    async def fetch_charity_donations(self) -> INCOMPLETE: ...

    # Chat
    async def fetch_chatters(self) -> INCOMPLETE: ...

    async def fetch_channel_emotes(self) -> INCOMPLETE: ...

    async def fetch_user_emotes(self) -> INCOMPLETE: ...

    async def fetch_badges(self) -> INCOMPLETE: ...

    async def fetch_chat_settings(self) -> INCOMPLETE: ...

    async def update_chat_settings(self) -> INCOMPLETE: ...

    async def fetch_shared_chat_session(self) -> INCOMPLETE: ...

    async def send_announcement(self) -> INCOMPLETE: ...

    async def send_shoutout(self) -> INCOMPLETE: ...

    async def send_message(self) -> INCOMPLETE: ...

    async def fetch_chat_color(self) -> INCOMPLETE: ...

    async def update_chatter_color(self) -> INCOMPLETE: ...

    async def fetch_pinned_message(self) -> INCOMPLETE: ...

    async def pin_message(self) -> INCOMPLETE: ...

    async def update_pin_message(self) -> INCOMPLETE: ...

    async def unpin_message(self) -> INCOMPLETE: ...

    # Clips
    async def create_clip(self) -> INCOMPLETE: ...

    async def create_clip_from_vod(self) -> INCOMPLETE: ...

    async def fetch_clips(self) -> INCOMPLETE: ...

    async def fetch_clips_download(self) -> INCOMPLETE: ...

    # Goals
    async def fetch_goals(self) -> INCOMPLETE: ...

    # Guest Star
    async def fetch_guest_star_settings(self) -> INCOMPLETE: ...

    async def update_guest_star_settings(self) -> INCOMPLETE: ...

    async def fetch_guest_star_session(self) -> INCOMPLETE: ...

    async def create_guest_star_session(self) -> INCOMPLETE: ...

    async def end_guest_star_session(self) -> INCOMPLETE: ...

    async def fetch_guest_star_invites(self) -> INCOMPLETE: ...

    async def send_guest_star_invite(self) -> INCOMPLETE: ...

    async def delete_guest_star_invite(self) -> INCOMPLETE: ...

    async def assign_guest_star_slot(self) -> INCOMPLETE: ...

    async def update_guest_star_slot(self) -> INCOMPLETE: ...

    async def delete_guest_star_slot(self) -> INCOMPLETE: ...

    async def update_guest_star_slot_settings(self) -> INCOMPLETE: ...

    # Hype Train
    async def fetch_hype_train_status(self) -> INCOMPLETE: ...

    # Moderation
    async def check_automod_status(self) -> INCOMPLETE: ...

    async def approve_automod_messages(self) -> INCOMPLETE: ...

    async def deny_automod_messages(self) -> INCOMPLETE: ...

    async def fetch_automod_settings(self) -> INCOMPLETE: ...

    async def update_automod_settings(self) -> INCOMPLETE: ...

    async def fetch_banned_user(self) -> INCOMPLETE: ...

    async def ban_user(self) -> INCOMPLETE: ...

    async def timeout_user(self) -> INCOMPLETE: ...

    async def unban_user(self) -> INCOMPLETE: ...

    async def warn_user(self) -> INCOMPLETE: ...

    async def fetch_unban_requests(self) -> INCOMPLETE: ...

    async def resolve_unban_request(self) -> INCOMPLETE: ...

    async def fetch_blocked_terms(self) -> INCOMPLETE: ...

    async def add_blocked_term(self) -> INCOMPLETE: ...

    async def remove_blocked_term(self) -> INCOMPLETE: ...

    async def delete_chat_messages(self) -> INCOMPLETE: ...

    async def fetch_moderated_channels(self) -> INCOMPLETE: ...

    async def fetch_moderators(self) -> INCOMPLETE: ...

    async def add_moderator(self) -> INCOMPLETE: ...

    async def remove_moderator(self) -> INCOMPLETE: ...

    async def fetch_vips(self) -> INCOMPLETE: ...

    async def add_vip(self) -> INCOMPLETE: ...

    async def remove_vip(self) -> INCOMPLETE: ...

    async def fetch_shield_mode_status(self) -> INCOMPLETE: ...

    async def update_shield_mode_status(self) -> INCOMPLETE: ...

    async def add_suspicious_chat_user(self) -> INCOMPLETE: ...

    async def remove_suspicious_chat_user(self) -> INCOMPLETE: ...

    # Polls
    async def fetch_polls(self) -> INCOMPLETE: ...

    async def create_poll(self) -> INCOMPLETE: ...

    async def end_poll(self) -> INCOMPLETE: ...

    # Predictions
    async def fetch_predictions(self) -> INCOMPLETE: ...

    async def create_prediction(self) -> INCOMPLETE: ...

    async def end_prediction(self) -> INCOMPLETE: ...

    # Raids
    async def start_raid(self, to_broadcaster: IdOr[PartialUser]) -> PendingRaid:
        """Start a raid from this channel to another channel.

        Requires a user token for this user with the ``channel:manage:raids`` scope. App tokens are not supported.

        The raid is pending until the broadcaster clicks "Raid Now" on Twitch, or the 90 second countdown expires. Use
        :meth:`cancel_raid` to cancel it before then. Subscribe to the Channel Raid EventSub event to know whether the raid
        happened.

        This is limited to ``10`` requests within a 10 minute window.

        Parameters
        ----------
        to_broadcaster: str | int | PartialUser
            The broadcaster, or ID of the broadcaster, to raid. Must not be this user.

        Returns
        -------
        PendingRaid
            The pending raid.
        """
        resp = await self._http.start_a_raid(from_broadcaster_id=self.id, to_broadcaster_id=to_broadcaster)
        return self._http.build_model(PendingRaid, data=resp.data[0], key=None)

    async def cancel_raid(self) -> None:
        """Cancel the pending raid from this channel.

        Requires a user token for this user with the ``channel:manage:raids`` scope. App tokens are not supported.

        A raid can be cancelled until the broadcaster clicks "Raid Now" on Twitch, or the 90 second countdown expires.

        This is limited to ``10`` requests within a 10 minute window.

        Raises
        ------
        NotFoundError
            This channel does not have a pending raid.
        """
        await self._http.cancel_a_raid(broadcaster_id=self.id)

    # Schedule
    async def fetch_stream_schedule(self) -> INCOMPLETE: ...

    async def fetch_schedule_icalendar(self) -> INCOMPLETE: ...

    async def update_stream_schedule(self) -> INCOMPLETE: ...

    async def create_schedule_segment(self) -> INCOMPLETE: ...

    async def update_schedule_segment(self) -> INCOMPLETE: ...

    async def delete_schedule_segment(self) -> INCOMPLETE: ...

    # Streams
    async def fetch_stream(self) -> INCOMPLETE: ...

    async def fetch_stream_key(self) -> INCOMPLETE: ...

    async def fetch_followed_streams(self) -> INCOMPLETE: ...

    async def create_stream_marker(self) -> INCOMPLETE: ...

    async def fetch_stream_markers(self) -> INCOMPLETE: ...

    # Subscriptions
    async def fetch_subscription(self) -> INCOMPLETE: ...

    async def fetch_broadcaster_subscriptions(self) -> INCOMPLETE: ...

    # Teams
    async def fetch_channel_teams(self) -> list[ChannelTeam]:
        """Fetch the teams this user is a member of.

        The members of each team are not included. Use :meth:`ChannelTeam.fetch` to fetch them.

        Returns
        -------
        list[ChannelTeam]
            The teams this user is a member of. Empty if this user is not in a team.
        """
        resp = await self._http.get_channel_teams(broadcaster_id=self.id)
        return self._http.build_model(ChannelTeam, data=resp)

    # Users
    async def user(self) -> INCOMPLETE: ...

    async def update(self) -> INCOMPLETE: ...

    async def fetch_auth(self) -> INCOMPLETE: ...

    async def fetch_block_list(self) -> INCOMPLETE: ...

    async def block_user(self) -> INCOMPLETE: ...

    async def unblock_user(self) -> INCOMPLETE: ...

    async def fetch_active_extensions(self) -> INCOMPLETE: ...

    async def fetch_extensions(self) -> INCOMPLETE: ...

    async def update_extensions(self) -> INCOMPLETE: ...

    # Videos
    def fetch_videos(
        self,
        *,
        type: Literal["all", "archive", "highlight", "upload"] = "all",
        period: Literal["all", "day", "month", "week"] = "all",
        sort: Literal["time", "trending", "views"] = "time",
        language: str | None = None,
        max_results: int | None = None,
    ) -> AsyncIterator[Video]:
        """Fetch the videos owned by this user.

        Parameters
        ----------
        type: Literal["all", "archive", "highlight", "upload"]
            The type of videos to fetch. ``"archive"`` fetches past broadcasts. Defaults to ``"all"``.
        period: Literal["all", "day", "month", "week"]
            Only fetch videos published within this period. Defaults to ``"all"``.
        sort: Literal["time", "trending", "views"]
            The order to fetch videos in. ``"time"`` is newest first, ``"trending"`` is the biggest gain in views first and
            ``"views"`` is the most views first. Defaults to ``"time"``.
        language: str | None
            Only fetch videos in this language, as an ISO 639-1 code such as ``"en"``. Use ``"other"`` for languages not
            supported by Twitch. Defaults to ``None``, which fetches videos in every language.
        max_results: int | None
            The maximum number of videos to fetch. Defaults to ``None``, which fetches all available videos.

        Yields
        ------
        Video
            A video, in the order given by ``sort``.
        """
        return _fetch_videos(
            self._http, max_results=max_results, user_id=self.id, type=type, period=period, sort=sort, language=language
        )

    async def delete_videos[T: IdOr[PartialVideo]](self, *, ids: NonStrSequenceOrSet[T]) -> list[str]:
        """Delete videos owned by this user, or by a channel this user is an editor for.

        Requires a user token for this user with the ``channel:manage:videos`` scope. App tokens are not supported.

        Twitch deletes up to ``5`` videos in a request, so the videos are deleted in batches of ``5``. Twitch deletes none
        of the videos in a batch if any of them can't be deleted, and no further batches are tried. Batches before the one
        that failed have already been deleted, and can't be restored.

        Parameters
        ----------
        ids: NonStrSequenceOrSet[str | int | PartialVideo]
            The videos, or IDs of the videos, to delete.

        Returns
        -------
        list[str]
            The IDs of the videos that were deleted.

        Raises
        ------
        ValueError
            No videos were provided.
        VideoDeleteError
            A batch of videos could not be deleted, for example because this user can't delete one of them, or the token
            is not valid or is missing the ``channel:manage:videos`` scope. Its ``deleted`` attribute has the IDs of the
            videos deleted before the failure.
        """
        videos: list[IdOr[PartialVideo]] = [*ids]
        if not videos:
            raise ValueError("At least one video must be provided.")

        deleted: list[str] = []

        for batch in itertools.batched(videos, 5):
            try:
                resp = await self._http.delete_videos(token_for=self.id, id=batch)
            except UnauthorizedError as e:
                failed: list[str] = list(e.route.params["id"])
                raise VideoDeleteError(
                    f"Could not delete a batch of videos; {len(deleted)} were deleted before it.",
                    route=e.route,
                    status=e.status,
                    extras=e.extras,
                    deleted=deleted,
                    failed=failed,
                ) from e

            deleted.extend(resp.data)

        return deleted

    # Whispers

    async def send_whisper(self, *, to_user: IdOr[PartialUser], message: str) -> None:
        """Send a whisper from this user to another user.

        Requires a user token for this user with the ``user:manage:whispers`` scope. App tokens are not supported. This user
        must also have a verified phone number.

        Whispers can be sent to a maximum of ``40`` unique recipients per day, at up to ``3`` whispers per second and ``100``
        whispers per minute.

        .. note::

            Twitch may silently drop whispers it suspects of violating its policies. No error is raised when this happens.

        Parameters
        ----------
        to_user: str | int | PartialUser
            The user, or ID of the user, to send the whisper to. Must not be this user.
        message: str
            The message to send. Must not be empty. Twitch truncates messages longer than ``500`` characters, or ``10,000``
            characters if the recipient has whispered this user before.
        """
        await self._http.send_whisper(from_user_id=self.id, to_user_id=to_user, message=message)


class User(PartialUser):
    __slots__ = ()
    __id_kind__ = "User"


@model_transform(frozen=True)
class Chatter(PartialUser):
    __slots__ = ()
    __id_kind__ = "User"

    def __init__(self, *, payload: Message) -> None:
        raw = payload._data
        id_, login, name = self._identify(raw)
        super().__init__(id=id_, login=login, display_name=name)

    def _identify(self, raw: ChannelChatMessageEvent) -> tuple[str, str, str]:
        return raw.chatter_user_id, raw.chatter_user_login, raw.chatter_user_name

    # Moderation
    async def ban(self) -> INCOMPLETE: ...

    async def unban(self) -> INCOMPLETE: ...

    async def timeout(self) -> INCOMPLETE: ...

    async def warn(self) -> INCOMPLETE: ...

    async def grant_vip(self) -> INCOMPLETE: ...

    async def revoke_vip(self) -> INCOMPLETE: ...

    async def grant_moderator(self) -> INCOMPLETE: ...

    async def revoke_moderator(self) -> INCOMPLETE: ...

    async def mark_suspicious(self) -> INCOMPLETE: ...

    async def unmark_suspicious(self) -> INCOMPLETE: ...

    # Channel
    async def shoutout(self) -> INCOMPLETE: ...

    async def raid(self) -> INCOMPLETE: ...

    async def invite_guest_star(self) -> INCOMPLETE: ...

    async def follow_info(self) -> INCOMPLETE: ...

    async def check_subscription(self) -> INCOMPLETE: ...

    # Bot
    async def whisper(self) -> INCOMPLETE: ...

    async def block(self) -> INCOMPLETE: ...

    async def unblock(self) -> INCOMPLETE: ...


@model_transform(frozen=True)
class BroadcasterChatter(Chatter):
    __slots__ = ()
    __id_kind__ = "User"

    @override
    def _identify(self, raw: ChannelChatMessageEvent) -> tuple[str, str, str]:
        return raw.broadcaster_user_id, raw.broadcaster_user_login, raw.broadcaster_user_name

    @override
    async def ban(self) -> Never:
        raise BroadcasterActionError

    @override
    async def unban(self) -> Never:
        raise BroadcasterActionError

    @override
    async def timeout(self) -> Never:
        raise BroadcasterActionError

    @override
    async def warn(self) -> Never:
        raise BroadcasterActionError

    @override
    async def grant_vip(self) -> Never:
        raise BroadcasterActionError

    @override
    async def revoke_vip(self) -> Never:
        raise BroadcasterActionError

    @override
    async def grant_moderator(self) -> Never:
        raise BroadcasterActionError

    @override
    async def revoke_moderator(self) -> Never:
        raise BroadcasterActionError

    @override
    async def mark_suspicious(self) -> Never:
        raise BroadcasterActionError

    @override
    async def unmark_suspicious(self) -> Never:
        raise BroadcasterActionError

    @override
    async def shoutout(self) -> Never:
        raise BroadcasterActionError

    @override
    async def raid(self) -> Never:
        raise BroadcasterActionError

    @override
    async def invite_guest_star(self) -> Never:
        raise BroadcasterActionError

    # Channel
    async def update_title(self) -> INCOMPLETE: ...

    async def update_category(self) -> INCOMPLETE: ...

    async def update_tags(self) -> INCOMPLETE: ...

    # Chat
    async def announce(self) -> INCOMPLETE: ...

    async def update_chat(self) -> INCOMPLETE: ...

    async def slow_mode(self) -> INCOMPLETE: ...

    async def emote_mode(self) -> INCOMPLETE: ...

    async def follower_mode(self) -> INCOMPLETE: ...

    async def subscriber_mode(self) -> INCOMPLETE: ...

    async def unique_chat_mode(self) -> INCOMPLETE: ...

    async def clear_chat(self) -> INCOMPLETE: ...

    # Moderation
    async def enable_shield_mode(self) -> INCOMPLETE: ...

    async def disable_shield_mode(self) -> INCOMPLETE: ...

    # Polls / Predictions
    @override
    async def end_poll(self) -> INCOMPLETE: ...

    @override
    async def end_prediction(self) -> INCOMPLETE: ...

    async def lock_prediction(self) -> INCOMPLETE: ...
