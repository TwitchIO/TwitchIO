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
    "ChannelPointsAutomaticRewardRedemptionAddEvent",
    "ChannelPointsAutomaticRewardRedemptionAddEventMessage",
    "ChannelPointsAutomaticRewardRedemptionAddEventMessageEmotes",
    "ChannelPointsAutomaticRewardRedemptionAddEventReward",
    "ChannelPointsAutomaticRewardRedemptionAddEventRewardUnlockedEmote",
    "ChannelPointsAutomaticRewardRedemptionAddV2Event",
    "ChannelPointsAutomaticRewardRedemptionAddV2EventMessage",
    "ChannelPointsAutomaticRewardRedemptionAddV2EventMessageFragments",
    "ChannelPointsAutomaticRewardRedemptionAddV2EventMessageFragmentsEmote",
    "ChannelPointsAutomaticRewardRedemptionAddV2EventReward",
    "ChannelPointsAutomaticRewardRedemptionAddV2EventRewardEmote",
    "ChannelPointsCustomRewardAddEvent",
    "ChannelPointsCustomRewardAddEventDefaultImage",
    "ChannelPointsCustomRewardAddEventGlobalCooldown",
    "ChannelPointsCustomRewardAddEventImage",
    "ChannelPointsCustomRewardAddEventMaxPerStream",
    "ChannelPointsCustomRewardAddEventMaxPerUserPerStream",
    "ChannelPointsCustomRewardRedemptionAddEvent",
    "ChannelPointsCustomRewardRedemptionAddEventReward",
    "ChannelPointsCustomRewardRedemptionUpdateEvent",
    "ChannelPointsCustomRewardRedemptionUpdateEventReward",
    "ChannelPointsCustomRewardRemoveEvent",
    "ChannelPointsCustomRewardRemoveEventDefaultImage",
    "ChannelPointsCustomRewardRemoveEventGlobalCooldown",
    "ChannelPointsCustomRewardRemoveEventImage",
    "ChannelPointsCustomRewardRemoveEventMaxPerStream",
    "ChannelPointsCustomRewardRemoveEventMaxPerUserPerStream",
    "ChannelPointsCustomRewardUpdateEvent",
    "ChannelPointsCustomRewardUpdateEventDefaultImage",
    "ChannelPointsCustomRewardUpdateEventGlobalCooldown",
    "ChannelPointsCustomRewardUpdateEventImage",
    "ChannelPointsCustomRewardUpdateEventMaxPerStream",
    "ChannelPointsCustomRewardUpdateEventMaxPerUserPerStream",
)


class ChannelPointsAutomaticRewardRedemptionAddEventRewardUnlockedEmote(msgspec.Struct, kw_only=True):
    id: str
    name: str


class ChannelPointsAutomaticRewardRedemptionAddEventReward(msgspec.Struct, kw_only=True):
    type: str
    cost: int
    unlocked_emote: ChannelPointsAutomaticRewardRedemptionAddEventRewardUnlockedEmote | None


class ChannelPointsAutomaticRewardRedemptionAddEventMessageEmotes(msgspec.Struct, kw_only=True):
    begin: int
    end: int
    id: str


class ChannelPointsAutomaticRewardRedemptionAddEventMessage(msgspec.Struct, kw_only=True):
    text: str
    emotes: list[ChannelPointsAutomaticRewardRedemptionAddEventMessageEmotes] | None


class ChannelPointsAutomaticRewardRedemptionAddEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    id: str
    reward: ChannelPointsAutomaticRewardRedemptionAddEventReward
    message: ChannelPointsAutomaticRewardRedemptionAddEventMessage
    user_input: str | None
    redeemed_at: str


class ChannelPointsAutomaticRewardRedemptionAddV2EventRewardEmote(msgspec.Struct, kw_only=True):
    id: str
    name: str


class ChannelPointsAutomaticRewardRedemptionAddV2EventReward(msgspec.Struct, kw_only=True):
    type: str
    channel_points: int
    emote: ChannelPointsAutomaticRewardRedemptionAddV2EventRewardEmote | None


class ChannelPointsAutomaticRewardRedemptionAddV2EventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str


class ChannelPointsAutomaticRewardRedemptionAddV2EventMessageFragments(msgspec.Struct, kw_only=True):
    text: str
    type: str
    emote: ChannelPointsAutomaticRewardRedemptionAddV2EventMessageFragmentsEmote | None


class ChannelPointsAutomaticRewardRedemptionAddV2EventMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[ChannelPointsAutomaticRewardRedemptionAddV2EventMessageFragments]


class ChannelPointsAutomaticRewardRedemptionAddV2Event(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    id: str
    reward: ChannelPointsAutomaticRewardRedemptionAddV2EventReward
    message: ChannelPointsAutomaticRewardRedemptionAddV2EventMessage | None
    redeemed_at: str


class ChannelPointsCustomRewardRedemptionAddEventReward(msgspec.Struct, kw_only=True):
    id: str
    title: str
    cost: int
    prompt: str


class ChannelPointsCustomRewardRedemptionAddEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    user_input: str
    status: str
    redeemed_at: str
    reward: ChannelPointsCustomRewardRedemptionAddEventReward


class ChannelPointsCustomRewardRedemptionUpdateEventReward(msgspec.Struct, kw_only=True):
    id: str
    title: str
    cost: int
    prompt: str


class ChannelPointsCustomRewardRedemptionUpdateEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    user_input: str
    status: str
    reward: ChannelPointsCustomRewardRedemptionUpdateEventReward
    redeemed_at: str


class ChannelPointsCustomRewardAddEventMaxPerStream(msgspec.Struct, kw_only=True):
    is_enabled: bool
    value: int


class ChannelPointsCustomRewardAddEventMaxPerUserPerStream(msgspec.Struct, kw_only=True):
    is_enabled: bool
    value: int


class ChannelPointsCustomRewardAddEventImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class ChannelPointsCustomRewardAddEventDefaultImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class ChannelPointsCustomRewardAddEventGlobalCooldown(msgspec.Struct, kw_only=True):
    is_enabled: bool
    seconds: int


class ChannelPointsCustomRewardAddEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    is_enabled: bool
    is_paused: bool
    is_in_stock: bool
    title: str
    cost: int
    prompt: str
    is_user_input_required: bool
    should_redemptions_skip_request_queue: bool
    max_per_stream: ChannelPointsCustomRewardAddEventMaxPerStream
    max_per_user_per_stream: ChannelPointsCustomRewardAddEventMaxPerUserPerStream
    background_color: str
    image: ChannelPointsCustomRewardAddEventImage | None
    default_image: ChannelPointsCustomRewardAddEventDefaultImage
    global_cooldown: ChannelPointsCustomRewardAddEventGlobalCooldown
    cooldown_expires_at: str | None
    redemptions_redeemed_current_stream: int | None


class ChannelPointsCustomRewardRemoveEventMaxPerStream(msgspec.Struct, kw_only=True):
    is_enabled: bool
    value: int


class ChannelPointsCustomRewardRemoveEventMaxPerUserPerStream(msgspec.Struct, kw_only=True):
    is_enabled: bool
    value: int


class ChannelPointsCustomRewardRemoveEventImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class ChannelPointsCustomRewardRemoveEventDefaultImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class ChannelPointsCustomRewardRemoveEventGlobalCooldown(msgspec.Struct, kw_only=True):
    is_enabled: bool
    seconds: int


class ChannelPointsCustomRewardRemoveEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    is_enabled: bool
    is_paused: bool
    is_in_stock: bool
    title: str
    cost: int
    prompt: str
    is_user_input_required: bool
    should_redemptions_skip_request_queue: bool
    max_per_stream: ChannelPointsCustomRewardRemoveEventMaxPerStream
    max_per_user_per_stream: ChannelPointsCustomRewardRemoveEventMaxPerUserPerStream
    background_color: str
    image: ChannelPointsCustomRewardRemoveEventImage | None
    default_image: ChannelPointsCustomRewardRemoveEventDefaultImage
    global_cooldown: ChannelPointsCustomRewardRemoveEventGlobalCooldown
    cooldown_expires_at: str | None
    redemptions_redeemed_current_stream: int | None


class ChannelPointsCustomRewardUpdateEventMaxPerStream(msgspec.Struct, kw_only=True):
    is_enabled: bool
    value: int


class ChannelPointsCustomRewardUpdateEventMaxPerUserPerStream(msgspec.Struct, kw_only=True):
    is_enabled: bool
    value: int


class ChannelPointsCustomRewardUpdateEventImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class ChannelPointsCustomRewardUpdateEventDefaultImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class ChannelPointsCustomRewardUpdateEventGlobalCooldown(msgspec.Struct, kw_only=True):
    is_enabled: bool
    seconds: int


class ChannelPointsCustomRewardUpdateEvent(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    is_enabled: bool
    is_paused: bool
    is_in_stock: bool
    title: str
    cost: int
    prompt: str
    is_user_input_required: bool
    should_redemptions_skip_request_queue: bool
    max_per_stream: ChannelPointsCustomRewardUpdateEventMaxPerStream
    max_per_user_per_stream: ChannelPointsCustomRewardUpdateEventMaxPerUserPerStream
    background_color: str
    image: ChannelPointsCustomRewardUpdateEventImage | None
    default_image: ChannelPointsCustomRewardUpdateEventDefaultImage
    global_cooldown: ChannelPointsCustomRewardUpdateEventGlobalCooldown
    cooldown_expires_at: str | None
    redemptions_redeemed_current_stream: int | None
