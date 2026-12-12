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

import msgspec


__all__ = (
    "ChannelBanEvent",
    "ChannelModerateEvent",
    "ChannelModerateEventAutomodTerms",
    "ChannelModerateEventBan",
    "ChannelModerateEventDelete",
    "ChannelModerateEventFollowers",
    "ChannelModerateEventMod",
    "ChannelModerateEventRaid",
    "ChannelModerateEventSlow",
    "ChannelModerateEventTimeout",
    "ChannelModerateEventUnban",
    "ChannelModerateEventUnbanRequest",
    "ChannelModerateEventUnmod",
    "ChannelModerateEventUnraid",
    "ChannelModerateEventUntimeout",
    "ChannelModerateEventUnvip",
    "ChannelModerateEventVip",
    "ChannelModerateV2Event",
    "ChannelModerateV2EventAutomodTerms",
    "ChannelModerateV2EventBan",
    "ChannelModerateV2EventDelete",
    "ChannelModerateV2EventFollowers",
    "ChannelModerateV2EventMod",
    "ChannelModerateV2EventRaid",
    "ChannelModerateV2EventSlow",
    "ChannelModerateV2EventTimeout",
    "ChannelModerateV2EventUnban",
    "ChannelModerateV2EventUnbanRequest",
    "ChannelModerateV2EventUnmod",
    "ChannelModerateV2EventUnraid",
    "ChannelModerateV2EventUntimeout",
    "ChannelModerateV2EventUnvip",
    "ChannelModerateV2EventVip",
    "ChannelModerateV2EventWarn",
    "ChannelModeratorAddEvent",
    "ChannelModeratorRemoveEvent",
    "ChannelSuspiciousUserMessageEvent",
    "ChannelSuspiciousUserMessageEventMessage",
    "ChannelSuspiciousUserMessageEventMessageFragments",
    "ChannelSuspiciousUserMessageEventMessageFragmentsCheermote",
    "ChannelSuspiciousUserMessageEventMessageFragmentsEmote",
    "ChannelSuspiciousUserUpdateEvent",
    "ChannelUnbanEvent",
    "ChannelUnbanRequestCreateEvent",
    "ChannelUnbanRequestResolveEvent",
    "ChannelWarningAcknowledgementEvent",
    "ChannelWarningSendEvent",
    "ShieldModeBeginEvent",
    "ShieldModeEndEvent",
)


class ChannelBanEvent(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    reason: str
    banned_at: str
    ends_at: str | None
    is_permanent: bool


class ChannelModerateEventFollowers(msgspec.Struct, kw_only=True):
    follow_duration_minutes: int


class ChannelModerateEventSlow(msgspec.Struct, kw_only=True):
    wait_time_seconds: int


class ChannelModerateEventVip(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateEventUnvip(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateEventMod(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateEventUnmod(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateEventBan(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    reason: str | None


class ChannelModerateEventUnban(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateEventTimeout(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    reason: str | None
    expires_at: str


class ChannelModerateEventUntimeout(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateEventRaid(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    viewer_count: int


class ChannelModerateEventUnraid(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateEventDelete(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    message_id: str
    message_body: str


class ChannelModerateEventAutomodTerms(msgspec.Struct, kw_only=True):
    action: str
    list_: str = msgspec.field(name="list")
    terms: list[str]
    from_automod: bool


class ChannelModerateEventUnbanRequest(msgspec.Struct, kw_only=True):
    is_approved: bool
    user_id: str
    user_login: str
    user_name: str
    moderator_message: str


class ChannelModerateEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    source_broadcaster_user_id: str | None
    source_broadcaster_user_login: str | None
    source_broadcaster_user_name: str | None
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    action: str
    followers: ChannelModerateEventFollowers | None
    slow: ChannelModerateEventSlow | None
    vip: ChannelModerateEventVip | None
    unvip: ChannelModerateEventUnvip | None
    mod: ChannelModerateEventMod | None
    unmod: ChannelModerateEventUnmod | None
    ban: ChannelModerateEventBan | None
    unban: ChannelModerateEventUnban | None
    timeout: ChannelModerateEventTimeout | None
    untimeout: ChannelModerateEventUntimeout | None
    raid: ChannelModerateEventRaid | None
    unraid: ChannelModerateEventUnraid | None
    delete: ChannelModerateEventDelete | None
    automod_terms: ChannelModerateEventAutomodTerms | None
    unban_request: ChannelModerateEventUnbanRequest | None
    shared_chat_ban: msgspec.Raw
    shared_chat_unban: msgspec.Raw
    shared_chat_timeout: msgspec.Raw
    shared_chat_untimeout: msgspec.Raw
    shared_chat_delete: msgspec.Raw


class ChannelModerateV2EventFollowers(msgspec.Struct, kw_only=True):
    follow_duration_minutes: int


class ChannelModerateV2EventSlow(msgspec.Struct, kw_only=True):
    wait_time_seconds: int


class ChannelModerateV2EventVip(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateV2EventUnvip(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateV2EventMod(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateV2EventUnmod(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateV2EventBan(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    reason: str | None


class ChannelModerateV2EventUnban(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateV2EventTimeout(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    reason: str | None
    expires_at: str


class ChannelModerateV2EventUntimeout(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateV2EventRaid(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    viewer_count: int


class ChannelModerateV2EventUnraid(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class ChannelModerateV2EventDelete(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    message_id: str
    message_body: str


class ChannelModerateV2EventAutomodTerms(msgspec.Struct, kw_only=True):
    action: str
    list_: str = msgspec.field(name="list")
    terms: list[str]
    from_automod: bool


class ChannelModerateV2EventUnbanRequest(msgspec.Struct, kw_only=True):
    is_approved: bool
    user_id: str
    user_login: str
    user_name: str
    moderator_message: str


class ChannelModerateV2EventWarn(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    reason: str | None
    chat_rules_cited: list[str] | None


class ChannelModerateV2Event(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    source_broadcaster_user_id: str | None
    source_broadcaster_user_login: str | None
    source_broadcaster_user_name: str | None
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    action: str
    followers: ChannelModerateV2EventFollowers | None
    slow: ChannelModerateV2EventSlow | None
    vip: ChannelModerateV2EventVip | None
    unvip: ChannelModerateV2EventUnvip | None
    mod: ChannelModerateV2EventMod | None
    unmod: ChannelModerateV2EventUnmod | None
    ban: ChannelModerateV2EventBan | None
    unban: ChannelModerateV2EventUnban | None
    timeout: ChannelModerateV2EventTimeout | None
    untimeout: ChannelModerateV2EventUntimeout | None
    raid: ChannelModerateV2EventRaid | None
    unraid: ChannelModerateV2EventUnraid | None
    delete: ChannelModerateV2EventDelete | None
    automod_terms: ChannelModerateV2EventAutomodTerms | None
    unban_request: ChannelModerateV2EventUnbanRequest | None
    warn: ChannelModerateV2EventWarn | None
    shared_chat_ban: msgspec.Raw
    shared_chat_unban: msgspec.Raw
    shared_chat_timeout: msgspec.Raw
    shared_chat_untimeout: msgspec.Raw
    shared_chat_delete: msgspec.Raw


class ChannelModeratorAddEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str


class ChannelModeratorRemoveEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str


class ShieldModeBeginEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    started_at: str


class ShieldModeEndEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    ended_at: str


class ChannelSuspiciousUserMessageEventMessageFragmentsCheermote(msgspec.Struct, kw_only=True):
    prefix: str
    bits: int
    tier: int


class ChannelSuspiciousUserMessageEventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str


class ChannelSuspiciousUserMessageEventMessageFragments(msgspec.Struct, kw_only=True):
    type: str
    text: str
    cheermote: ChannelSuspiciousUserMessageEventMessageFragmentsCheermote | None
    emote: ChannelSuspiciousUserMessageEventMessageFragmentsEmote | None


class ChannelSuspiciousUserMessageEventMessage(msgspec.Struct, kw_only=True):
    message_id: str
    text: str
    fragments: list[ChannelSuspiciousUserMessageEventMessageFragments]


class ChannelSuspiciousUserMessageEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    user_id: str
    user_name: str
    user_login: str
    low_trust_status: str
    shared_ban_channel_ids: list[str] | None
    types: list[str]
    ban_evasion_evaluation: str
    message: ChannelSuspiciousUserMessageEventMessage


class ChannelSuspiciousUserUpdateEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    moderator_user_id: str
    moderator_user_name: str
    moderator_user_login: str
    user_id: str
    user_name: str
    user_login: str
    low_trust_status: str


class ChannelUnbanEvent(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str


class ChannelUnbanRequestCreateEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    text: str
    created_at: str


class ChannelUnbanRequestResolveEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str | None
    moderator_user_login: str | None
    moderator_user_name: str | None
    user_id: str
    user_login: str
    user_name: str
    resolution_text: str | None
    status: str


class ChannelWarningAcknowledgementEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str


class ChannelWarningSendEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    user_id: str
    user_login: str
    user_name: str
    reason: str | None
    chat_rules_cited: list[str] | None
