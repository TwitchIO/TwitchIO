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

import urllib.parse
from typing import TYPE_CHECKING, Any, Self, Unpack, override

from twitchio import eventsub

from ..utils import MISSING


if TYPE_CHECKING:
    from collections.abc import Collection, Mapping

    from ..eventsub.subscriptions import Subscription
    from ..types_.eventsub import ScopesT


__all__ = ("Intent", "Scopes")


class Scopes:
    analytics_read_extensions: bool = False
    analytics_read_games: bool = False
    bits_read: bool = False
    channel_bot: bool = False
    channel_edit_commercial: bool = False
    channel_manage_ads: bool = False
    channel_manage_broadcast: bool = False
    channel_manage_clips: bool = False
    channel_manage_extensions: bool = False
    channel_manage_guest_star: bool = False
    channel_manage_moderators: bool = False
    channel_manage_polls: bool = False
    channel_manage_power_ups: bool = False
    channel_manage_predictions: bool = False
    channel_manage_raids: bool = False
    channel_manage_redemptions: bool = False
    channel_manage_schedule: bool = False
    channel_manage_videos: bool = False
    channel_manage_vips: bool = False
    channel_moderate: bool = False
    channel_read_ads: bool = False
    channel_read_charity: bool = False
    channel_read_editors: bool = False
    channel_read_goals: bool = False
    channel_read_guest_star: bool = False
    channel_read_hype_train: bool = False
    channel_read_polls: bool = False
    channel_read_predictions: bool = False
    channel_read_redemptions: bool = False
    channel_read_stream_key: bool = False
    channel_read_subscriptions: bool = False
    channel_read_vips: bool = False
    clips_edit: bool = False
    editor_manage_clips: bool = False
    moderation_read: bool = False
    moderator_manage_announcements: bool = False
    moderator_manage_automod: bool = False
    moderator_manage_automod_settings: bool = False
    moderator_manage_banned_users: bool = False
    moderator_manage_blocked_terms: bool = False
    moderator_manage_chat_messages: bool = False
    moderator_manage_chat_settings: bool = False
    moderator_manage_guest_star: bool = False
    moderator_manage_shield_mode: bool = False
    moderator_manage_shoutouts: bool = False
    moderator_manage_suspicious_users: bool = False
    moderator_manage_unban_requests: bool = False
    moderator_manage_warnings: bool = False
    moderator_read_automod_settings: bool = False
    moderator_read_banned_users: bool = False
    moderator_read_blocked_terms: bool = False
    moderator_read_chat_messages: bool = False
    moderator_read_chat_settings: bool = False
    moderator_read_chatters: bool = False
    moderator_read_followers: bool = False
    moderator_read_guest_star: bool = False
    moderator_read_moderators: bool = False
    moderator_read_shield_mode: bool = False
    moderator_read_shoutouts: bool = False
    moderator_read_suspicious_users: bool = False
    moderator_read_unban_requests: bool = False
    moderator_read_vips: bool = False
    moderator_read_warnings: bool = False
    user_bot: bool = False
    user_edit: bool = False
    user_edit_broadcast: bool = False
    user_manage_blocked_users: bool = False
    user_manage_chat_color: bool = False
    user_manage_whispers: bool = False
    user_read_blocked_users: bool = False
    user_read_broadcast: bool = False
    user_read_chat: bool = False
    user_read_email: bool = False
    user_read_emotes: bool = False
    user_read_follows: bool = False
    user_read_moderated_channels: bool = False
    user_read_subscriptions: bool = False
    user_read_whispers: bool = False
    user_write_chat: bool = False
    chat_edit: bool = False
    chat_read: bool = False

    @override
    def __setattr__(self, name: str, value: bool) -> None:
        attr = getattr(type(self), name, MISSING)

        if not isinstance(attr, bool):
            raise AttributeError(f"Cannot set attribute {name!r}. Not a valid scope.")

        if not isinstance(value, bool):
            raise TypeError(f"Cannot set attribute {name!r}. Expected type 'bool', got {type(value).__name__!r} instead.")

        super().__setattr__(name, value)

    def __init__(self, **kwargs: Unpack[ScopesT]) -> None:
        for name, value in kwargs.items():
            setattr(self, name, value)

    @override
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Scopes):
            return NotImplemented

        return self.as_list() == other.as_list()

    def __or__(self, other: object) -> Self:
        if not isinstance(other, Scopes):
            return NotImplemented

        new = type(self)()
        new |= self
        new |= other

        return new

    def __ior__(self, other: object) -> Self:
        if not isinstance(other, Scopes):
            return NotImplemented

        set_ = other.as_dict()
        for name, value in set_.items():
            if value is True:
                setattr(self, name, value)

        return self

    def _format(self, name: str, /) -> str:
        name = name.replace("_", ":", 2)
        return name.lower()

    def as_list(self) -> list[str]:
        return [self._format(name) for name, value in self.as_dict().items() if value]

    def as_str(self, *, unquote: bool = False, delimiter: str = "+") -> str:
        set_: list[str] = self.as_list()
        return delimiter.join([s if unquote else urllib.parse.quote(s) for s in set_])

    def as_dict(self) -> dict[str, bool]:
        data: dict[str, bool] = {}

        for name, value in {**vars(type(self)), **vars(self)}.items():
            if not isinstance(value, bool):
                continue

            data[name] = value

        return data

    @classmethod
    def from_url(cls, url: str) -> Scopes:
        self = cls()

        if not url.startswith("http") and "?" not in url:
            for prefix in ("scopes=", "scope="):
                url = url.removeprefix(prefix)

            url = f"http://localhost:4343?scopes={url}"

        qs = urllib.parse.urlparse(url).query
        parsed = urllib.parse.parse_qs(qs)
        scopes: list[str] = []

        for key in ("scope", "scopes"):
            for s in parsed.get(key, []):
                scopes.extend(s.split())

        for scope in scopes:
            if scope == "openid":
                continue

            name: str = scope.replace(":", "_")
            if isinstance(getattr(type(self), name, None), bool):
                setattr(self, name, True)

        return self

    def as_url(self) -> str: ...

    @classmethod
    def from_list(cls, data: list[str]) -> Self:
        self = cls()

        for scope in data:
            name = scope.replace(":", "_")

            if isinstance(getattr(cls, name, None), bool):
                setattr(self, name, True)

        return self


class Intent:
    def __init__(self, *, use_app_token: bool = True) -> None:
        self.user: Scopes = Scopes()
        self.bot: Scopes = Scopes()
        self.use_app_token: bool = use_app_token

    @classmethod
    def from_subscriptions(
        cls,
        subs: Collection[Subscription[Any]],
        *,
        prefer_manage: bool = False,
        use_app_token: bool = True,
    ) -> Self:
        intent: Self = cls(use_app_token=use_app_token)

        for sub in subs:
            if sub.grantor is None:
                continue

            alternatives: tuple[Scopes, ...] = sub.scopes
            selected: Scopes = alternatives[0]

            if prefer_manage:
                selected = next((a for a in alternatives if any(":manage:" in s for s in a.as_list())), alternatives[0])

            condition: Mapping[str, Any] = sub.condition
            broadcaster: str | None = condition.get("broadcaster_user_id")
            holder: str | None = condition.get(sub.grantor)

            if holder == broadcaster:
                intent.user |= selected
            else:
                intent.bot |= selected

            if use_app_token:
                intent.bot |= sub.app_scopes
                intent.user |= sub.user_scopes

        return intent

    def chat_bot(self) -> Self:
        sub = eventsub.ChatMessageSubscription

        self.user |= sub.user_scopes
        self.bot |= sub.scopes[0] if not self.use_app_token else sub.app_scopes

        return self

    def moderator_chat_bot(self) -> Self: ...

    def view_rewards(self) -> Self:
        subs = (
            eventsub.ChannelPointsRewardAddSubscription,
            eventsub.ChannelPointsRewardRemoveSubscription,
            eventsub.ChannelPointsRewardUpdateSubscription,
        )

        for sub in subs:
            self.user |= sub.scopes[0]

            if self.use_app_token:
                self.bot |= sub.app_scopes
                self.user |= sub.user_scopes

        return self

    def manage_rewards(self) -> Self:
        subs = (
            eventsub.ChannelPointsRewardAddSubscription,
            eventsub.ChannelPointsRewardRemoveSubscription,
            eventsub.ChannelPointsRewardUpdateSubscription,
        )

        for sub in subs:
            self.user |= sub.scopes[-1]  # Manage scopes...

            if self.use_app_token:
                self.bot |= sub.app_scopes
                self.user |= sub.user_scopes

        return self
