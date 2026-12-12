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
    "ChannelAdBreakBeginEvent",
    "ChannelBitsUseEvent",
    "ChannelBitsUseEventCustomPowerUp",
    "ChannelBitsUseEventMessage",
    "ChannelBitsUseEventMessageFragments",
    "ChannelBitsUseEventMessageFragmentsCheermote",
    "ChannelBitsUseEventMessageFragmentsEmote",
    "ChannelBitsUseEventPowerUp",
    "ChannelBitsUseEventPowerUpEmote",
    "ChannelCheerEvent",
    "ChannelCustomPowerUpsRedemptionAddEvent",
    "ChannelCustomPowerUpsRedemptionAddEventCustomPowerUp",
    "ChannelFollowEvent",
    "ChannelRaidEvent",
    "ChannelSubscribeEvent",
    "ChannelSubscriptionEndEvent",
    "ChannelSubscriptionGiftEvent",
    "ChannelSubscriptionMessageEvent",
    "ChannelSubscriptionMessageEventMessage",
    "ChannelSubscriptionMessageEventMessageEmotes",
    "ChannelUpdateEvent",
    "ChannelVIPAddEvent",
    "ChannelVIPRemoveEvent",
    "ShoutoutCreateEvent",
    "ShoutoutReceivedEvent",
)


class ChannelAdBreakBeginEvent(msgspec.Struct, kw_only=True):
    duration_seconds: int
    started_at: str
    is_automatic: bool
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    requester_user_id: str
    requester_user_login: str
    requester_user_name: str


class ChannelBitsUseEventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str
    owner_id: str
    format: list[str]


class ChannelBitsUseEventMessageFragmentsCheermote(msgspec.Struct, kw_only=True):
    prefix: str
    bits: int
    tier: int


class ChannelBitsUseEventMessageFragments(msgspec.Struct, kw_only=True):
    text: str
    type: str
    emote: ChannelBitsUseEventMessageFragmentsEmote | None
    cheermote: ChannelBitsUseEventMessageFragmentsCheermote | None


class ChannelBitsUseEventMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[ChannelBitsUseEventMessageFragments]


class ChannelBitsUseEventPowerUpEmote(msgspec.Struct, kw_only=True):
    id: str
    name: str


class ChannelBitsUseEventPowerUp(msgspec.Struct, kw_only=True):
    type: str
    emote: ChannelBitsUseEventPowerUpEmote | None
    message_effect_id: str | None


class ChannelBitsUseEventCustomPowerUp(msgspec.Struct, kw_only=True):
    title: str
    reward_id: str


class ChannelBitsUseEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    bits: int
    type: str
    message: ChannelBitsUseEventMessage
    power_up: ChannelBitsUseEventPowerUp | None
    custom_power_up: ChannelBitsUseEventCustomPowerUp | None


class ChannelCheerEvent(msgspec.Struct, kw_only=True):
    is_anonymous: bool
    user_id: str | None
    user_login: str | None
    user_name: str | None
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    message: str
    bits: int


class ChannelCustomPowerUpsRedemptionAddEventCustomPowerUp(msgspec.Struct, kw_only=True):
    id: str
    title: str
    bits: int
    prompt: str


class ChannelCustomPowerUpsRedemptionAddEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    user_input: str
    status: str
    custom_power_up: ChannelCustomPowerUpsRedemptionAddEventCustomPowerUp
    redeemed_at: str


class ChannelFollowEvent(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    followed_at: str


class ChannelRaidEvent(msgspec.Struct, kw_only=True):
    from_broadcaster_user_id: str
    from_broadcaster_user_login: str
    from_broadcaster_user_name: str
    to_broadcaster_user_id: str
    to_broadcaster_user_login: str
    to_broadcaster_user_name: str
    viewers: int


class ShoutoutCreateEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    to_broadcaster_user_id: str
    to_broadcaster_user_login: str
    to_broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    viewer_count: int
    started_at: str
    cooldown_ends_at: str
    target_cooldown_ends_at: str


class ShoutoutReceivedEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    from_broadcaster_user_id: str
    from_broadcaster_user_login: str
    from_broadcaster_user_name: str
    viewer_count: int
    started_at: str


class ChannelSubscribeEvent(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    tier: str
    is_gift: bool
    is_free_trial: bool


class ChannelSubscriptionEndEvent(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    tier: str
    is_gift: bool
    is_free_trial: bool


class ChannelSubscriptionGiftEvent(msgspec.Struct, kw_only=True):
    user_id: str | None
    user_login: str | None
    user_name: str | None
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    total: int
    tier: str
    cumulative_total: int | None
    is_anonymous: bool


class ChannelSubscriptionMessageEventMessageEmotes(msgspec.Struct, kw_only=True):
    begin: int
    end: int
    id: str


class ChannelSubscriptionMessageEventMessage(msgspec.Struct, kw_only=True):
    text: str
    emotes: list[ChannelSubscriptionMessageEventMessageEmotes] | None


class ChannelSubscriptionMessageEvent(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    tier: str
    message: ChannelSubscriptionMessageEventMessage
    cumulative_months: int
    streak_months: int | None
    duration_months: int


class ChannelUpdateEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    title: str
    language: str
    category_id: str
    category_name: str
    content_classification_labels: list[str]


class ChannelVIPAddEvent(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str


class ChannelVIPRemoveEvent(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
