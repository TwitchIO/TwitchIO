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

from collections.abc import Mapping, MutableMapping
from typing import Any, Literal, TypedDict


type HTTPMethodT = Literal["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "HEAD", "CONNECT", "TRACE"]
type ParamMappingT = MutableMapping[str, Any]
type ParamMappingInputT = Mapping[str, Any]


class APIRequestKwargs(TypedDict, total=False):
    headers: dict[str, str]
    data: dict[str, Any]
    params: Any
    json: Any
    token_for: Any  # TODO


class APIRequest(TypedDict, total=False):
    headers: dict[str, str]
    data: dict[str, Any]
    json: Any


class ScopesT(TypedDict, total=False):
    analytics_read_extensions: bool
    analytics_read_games: bool
    bits_read: bool
    channel_bot: bool
    channel_edit_commercial: bool
    channel_manage_ads: bool
    channel_manage_broadcast: bool
    channel_manage_clips: bool
    channel_manage_extensions: bool
    channel_manage_guest_star: bool
    channel_manage_moderators: bool
    channel_manage_polls: bool
    channel_manage_power_ups: bool
    channel_manage_predictions: bool
    channel_manage_raids: bool
    channel_manage_redemptions: bool
    channel_manage_schedule: bool
    channel_manage_videos: bool
    channel_manage_vips: bool
    channel_moderate: bool
    channel_read_ads: bool
    channel_read_charity: bool
    channel_read_editors: bool
    channel_read_goals: bool
    channel_read_guest_star: bool
    channel_read_hype_train: bool
    channel_read_polls: bool
    channel_read_predictions: bool
    channel_read_redemptions: bool
    channel_read_stream_key: bool
    channel_read_subscriptions: bool
    channel_read_vips: bool
    clips_edit: bool
    editor_manage_clips: bool
    moderation_read: bool
    moderator_manage_announcements: bool
    moderator_manage_automod: bool
    moderator_manage_automod_settings: bool
    moderator_manage_banned_users: bool
    moderator_manage_blocked_terms: bool
    moderator_manage_chat_messages: bool
    moderator_manage_chat_settings: bool
    moderator_manage_guest_star: bool
    moderator_manage_shield_mode: bool
    moderator_manage_shoutouts: bool
    moderator_manage_suspicious_users: bool
    moderator_manage_unban_requests: bool
    moderator_manage_warnings: bool
    moderator_read_automod_settings: bool
    moderator_read_banned_users: bool
    moderator_read_blocked_terms: bool
    moderator_read_chat_messages: bool
    moderator_read_chat_settings: bool
    moderator_read_chatters: bool
    moderator_read_followers: bool
    moderator_read_guest_star: bool
    moderator_read_moderators: bool
    moderator_read_shield_mode: bool
    moderator_read_shoutouts: bool
    moderator_read_suspicious_users: bool
    moderator_read_unban_requests: bool
    moderator_read_vips: bool
    moderator_read_warnings: bool
    user_bot: bool
    user_edit: bool
    user_edit_broadcast: bool
    user_manage_blocked_users: bool
    user_manage_chat_color: bool
    user_manage_whispers: bool
    user_read_blocked_users: bool
    user_read_broadcast: bool
    user_read_chat: bool
    user_read_email: bool
    user_read_emotes: bool
    user_read_follows: bool
    user_read_moderated_channels: bool
    user_read_subscriptions: bool
    user_read_whispers: bool
    user_write_chat: bool
    chat_edit: bool
    chat_read: bool
