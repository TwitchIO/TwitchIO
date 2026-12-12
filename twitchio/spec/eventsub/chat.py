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
    "ChannelChatClearEvent",
    "ChannelChatClearUserMessagesEvent",
    "ChannelChatMessageDeleteEvent",
    "ChannelChatMessageEvent",
    "ChannelChatMessageEventBadges",
    "ChannelChatMessageEventCheer",
    "ChannelChatMessageEventMessage",
    "ChannelChatMessageEventMessageFragments",
    "ChannelChatMessageEventMessageFragmentsCheermote",
    "ChannelChatMessageEventMessageFragmentsEmote",
    "ChannelChatMessageEventMessageFragmentsGif",
    "ChannelChatMessageEventMessageFragmentsMention",
    "ChannelChatMessageEventReply",
    "ChannelChatMessageEventSourceBadges",
    "ChannelChatNotificationEvent",
    "ChannelChatNotificationEventAnnouncement",
    "ChannelChatNotificationEventBadges",
    "ChannelChatNotificationEventBitsBadgeTier",
    "ChannelChatNotificationEventCharityDonation",
    "ChannelChatNotificationEventCharityDonationAmount",
    "ChannelChatNotificationEventCommunitySubGift",
    "ChannelChatNotificationEventGiftPaidUpgrade",
    "ChannelChatNotificationEventGiftedDropsSummary",
    "ChannelChatNotificationEventMessage",
    "ChannelChatNotificationEventMessageFragments",
    "ChannelChatNotificationEventMessageFragmentsEmote",
    "ChannelChatNotificationEventMessageFragmentsMention",
    "ChannelChatNotificationEventModiversary",
    "ChannelChatNotificationEventPayItForward",
    "ChannelChatNotificationEventPrimePaidUpgrade",
    "ChannelChatNotificationEventRaid",
    "ChannelChatNotificationEventResub",
    "ChannelChatNotificationEventSourceBadges",
    "ChannelChatNotificationEventSub",
    "ChannelChatNotificationEventSubGift",
    "ChannelChatNotificationEventWatchStreak",
    "ChannelChatSettingsUpdateEvent",
    "ChannelChatUserMessageHoldEvent",
    "ChannelChatUserMessageHoldEventMessage",
    "ChannelChatUserMessageHoldEventMessageFragments",
    "ChannelChatUserMessageHoldEventMessageFragmentsCheermote",
    "ChannelChatUserMessageHoldEventMessageFragmentsEmote",
    "ChannelChatUserMessageUpdateEvent",
    "ChannelChatUserMessageUpdateEventMessage",
    "ChannelChatUserMessageUpdateEventMessageFragments",
    "ChannelChatUserMessageUpdateEventMessageFragmentsCheermote",
    "ChannelChatUserMessageUpdateEventMessageFragmentsEmote",
    "ChannelSharedChatSessionBeginEvent",
    "ChannelSharedChatSessionBeginEventParticipants",
    "ChannelSharedChatSessionEndEvent",
    "ChannelSharedChatSessionUpdateEvent",
    "ChannelSharedChatSessionUpdateEventParticipants",
)


class ChannelChatSettingsUpdateEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    emote_mode: bool
    follower_mode: bool
    follower_mode_duration_minutes: int | None
    slow_mode: bool
    slow_mode_wait_time_seconds: int | None
    subscriber_mode: bool
    unique_chat_mode: bool


class ChannelChatClearEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str


class ChannelChatClearUserMessagesEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    target_user_id: str
    target_user_name: str
    target_user_login: str


class ChannelChatMessageEventMessageFragmentsCheermote(msgspec.Struct, kw_only=True):
    prefix: str
    bits: int
    tier: int


class ChannelChatMessageEventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str
    owner_id: str
    format: list[str]


class ChannelChatMessageEventMessageFragmentsMention(msgspec.Struct, kw_only=True):
    user_id: str
    user_name: str
    user_login: str


class ChannelChatMessageEventMessageFragmentsGif(msgspec.Struct, kw_only=True):
    id: str
    url: str


class ChannelChatMessageEventMessageFragments(msgspec.Struct, kw_only=True):
    type: str
    text: str
    cheermote: ChannelChatMessageEventMessageFragmentsCheermote | None
    emote: ChannelChatMessageEventMessageFragmentsEmote | None
    mention: ChannelChatMessageEventMessageFragmentsMention | None
    gif: ChannelChatMessageEventMessageFragmentsGif | None


class ChannelChatMessageEventMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[ChannelChatMessageEventMessageFragments]


class ChannelChatMessageEventBadges(msgspec.Struct, kw_only=True):
    set_id: str
    id: str
    info: str


class ChannelChatMessageEventCheer(msgspec.Struct, kw_only=True):
    bits: int


class ChannelChatMessageEventReply(msgspec.Struct, kw_only=True):
    parent_message_id: str
    parent_message_body: str
    parent_user_id: str
    parent_user_name: str
    parent_user_login: str
    thread_message_id: str
    thread_user_id: str
    thread_user_name: str
    thread_user_login: str


class ChannelChatMessageEventSourceBadges(msgspec.Struct, kw_only=True):
    set_id: str
    id: str
    info: str


class ChannelChatMessageEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    chatter_user_id: str
    chatter_user_name: str
    chatter_user_login: str
    message_id: str
    message: ChannelChatMessageEventMessage
    message_type: str
    badges: list[ChannelChatMessageEventBadges]
    cheer: ChannelChatMessageEventCheer | None
    color: str
    reply: ChannelChatMessageEventReply | None
    channel_points_custom_reward_id: str | None
    channel_points_animation_id: str | None
    source_broadcaster_user_id: str | None
    source_broadcaster_user_name: str | None
    source_broadcaster_user_login: str | None
    source_message_id: str | None
    source_badges: list[ChannelChatMessageEventSourceBadges] | None
    is_source_only: bool | None


class ChannelChatMessageDeleteEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    target_user_id: str
    target_user_name: str
    target_user_login: str
    message_id: str


class ChannelChatNotificationEventBadges(msgspec.Struct, kw_only=True):
    set_id: str
    id: str
    info: str


class ChannelChatNotificationEventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str
    owner_id: str
    format: list[str]


class ChannelChatNotificationEventMessageFragmentsMention(msgspec.Struct, kw_only=True):
    user_id: str
    user_name: str
    user_login: str


class ChannelChatNotificationEventMessageFragments(msgspec.Struct, kw_only=True):
    type: str
    text: str
    cheermote: msgspec.Raw
    emote: ChannelChatNotificationEventMessageFragmentsEmote | None
    mention: ChannelChatNotificationEventMessageFragmentsMention | None


class ChannelChatNotificationEventMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[ChannelChatNotificationEventMessageFragments]


class ChannelChatNotificationEventSub(msgspec.Struct, kw_only=True):
    sub_tier: str
    is_prime: bool
    duration_months: int
    is_free_trial: bool


class ChannelChatNotificationEventResub(msgspec.Struct, kw_only=True):
    cumulative_months: int
    duration_months: int
    streak_months: int | None
    sub_tier: str
    is_prime: bool
    is_gift: bool
    gifter_is_anonymous: bool | None
    gifter_user_id: str | None
    gifter_user_name: str | None
    gifter_user_login: str | None
    is_free_trial: bool


class ChannelChatNotificationEventSubGift(msgspec.Struct, kw_only=True):
    duration_months: int
    cumulative_total: int | None
    recipient_user_id: str
    recipient_user_name: str
    recipient_user_login: str
    sub_tier: str
    community_gift_id: str | None


class ChannelChatNotificationEventCommunitySubGift(msgspec.Struct, kw_only=True):
    id: str
    total: int
    sub_tier: str
    cumulative_total: int | None


class ChannelChatNotificationEventGiftPaidUpgrade(msgspec.Struct, kw_only=True):
    gifter_is_anonymous: bool
    gifter_user_id: str | None
    gifter_user_name: str | None
    gifter_user_login: str | None


class ChannelChatNotificationEventPrimePaidUpgrade(msgspec.Struct, kw_only=True):
    sub_tier: str


class ChannelChatNotificationEventPayItForward(msgspec.Struct, kw_only=True):
    recipient_user_id: str | None
    recipient_user_name: str | None
    recipient_user_login: str | None
    gifter_is_anonymous: bool
    gifter_user_id: str | None
    gifter_user_name: str | None
    gifter_user_login: str | None


class ChannelChatNotificationEventRaid(msgspec.Struct, kw_only=True):
    user_id: str
    user_name: str
    user_login: str
    viewer_count: int
    profile_image_url: str


class ChannelChatNotificationEventAnnouncement(msgspec.Struct, kw_only=True):
    color: str


class ChannelChatNotificationEventBitsBadgeTier(msgspec.Struct, kw_only=True):
    tier: int


class ChannelChatNotificationEventCharityDonationAmount(msgspec.Struct, kw_only=True):
    value: int
    decimal_places: int
    currency: str


class ChannelChatNotificationEventCharityDonation(msgspec.Struct, kw_only=True):
    charity_name: str
    amount: ChannelChatNotificationEventCharityDonationAmount


class ChannelChatNotificationEventWatchStreak(msgspec.Struct, kw_only=True):
    streak_count: int
    channel_points_awarded: int


class ChannelChatNotificationEventModiversary(msgspec.Struct, kw_only=True):
    months: int


class ChannelChatNotificationEventGiftedDropsSummary(msgspec.Struct, kw_only=True):
    recipient_count: int


class ChannelChatNotificationEventSourceBadges(msgspec.Struct, kw_only=True):
    set_id: str
    id: str
    info: str


class ChannelChatNotificationEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    chatter_user_id: str | None
    chatter_user_name: str | None
    chatter_user_login: str | None
    chatter_is_anonymous: bool
    color: str
    badges: list[ChannelChatNotificationEventBadges]
    system_message: str
    message_id: str
    message: ChannelChatNotificationEventMessage
    notice_type: str
    sub: ChannelChatNotificationEventSub | None
    resub: ChannelChatNotificationEventResub | None
    sub_gift: ChannelChatNotificationEventSubGift | None
    community_sub_gift: ChannelChatNotificationEventCommunitySubGift | None
    gift_paid_upgrade: ChannelChatNotificationEventGiftPaidUpgrade | None
    prime_paid_upgrade: ChannelChatNotificationEventPrimePaidUpgrade | None
    pay_it_forward: ChannelChatNotificationEventPayItForward | None
    raid: ChannelChatNotificationEventRaid | None
    unraid: msgspec.Raw
    announcement: ChannelChatNotificationEventAnnouncement | None
    bits_badge_tier: ChannelChatNotificationEventBitsBadgeTier | None
    charity_donation: ChannelChatNotificationEventCharityDonation | None
    watch_streak: ChannelChatNotificationEventWatchStreak | None
    modiversary: ChannelChatNotificationEventModiversary | None
    gifted_drops_summary: ChannelChatNotificationEventGiftedDropsSummary | None
    source_broadcaster_user_id: str | None
    source_broadcaster_user_name: str | None
    source_broadcaster_user_login: str | None
    source_message_id: str | None
    source_badges: list[ChannelChatNotificationEventSourceBadges] | None
    is_source_only: bool | None
    shared_chat_sub: msgspec.Raw
    shared_chat_resub: msgspec.Raw
    shared_chat_sub_gift: msgspec.Raw
    shared_chat_community_sub_gift: msgspec.Raw
    shared_chat_gift_paid_upgrade: msgspec.Raw
    shared_chat_prime_paid_upgrade: msgspec.Raw
    shared_chat_pay_it_forward: msgspec.Raw
    shared_chat_raid: msgspec.Raw
    shared_chat_announcement: msgspec.Raw
    shared_chat_modiversary: msgspec.Raw
    shared_chat_gifted_drops_summary: msgspec.Raw


class ChannelChatUserMessageHoldEventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str


class ChannelChatUserMessageHoldEventMessageFragmentsCheermote(msgspec.Struct, kw_only=True):
    prefix: str
    bits: int
    tier: int


class ChannelChatUserMessageHoldEventMessageFragments(msgspec.Struct, kw_only=True):
    type: str
    text: str
    emote: ChannelChatUserMessageHoldEventMessageFragmentsEmote | None
    cheermote: ChannelChatUserMessageHoldEventMessageFragmentsCheermote | None


class ChannelChatUserMessageHoldEventMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[ChannelChatUserMessageHoldEventMessageFragments]


class ChannelChatUserMessageHoldEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    message_id: str
    message: ChannelChatUserMessageHoldEventMessage


class ChannelChatUserMessageUpdateEventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str


class ChannelChatUserMessageUpdateEventMessageFragmentsCheermote(msgspec.Struct, kw_only=True):
    prefix: str
    bits: int
    tier: int


class ChannelChatUserMessageUpdateEventMessageFragments(msgspec.Struct, kw_only=True):
    type: str
    text: str
    emote: ChannelChatUserMessageUpdateEventMessageFragmentsEmote | None
    cheermote: ChannelChatUserMessageUpdateEventMessageFragmentsCheermote | None


class ChannelChatUserMessageUpdateEventMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[ChannelChatUserMessageUpdateEventMessageFragments]


class ChannelChatUserMessageUpdateEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    status: str
    message_id: str
    message: ChannelChatUserMessageUpdateEventMessage


class ChannelSharedChatSessionBeginEventParticipants(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str


class ChannelSharedChatSessionBeginEvent(msgspec.Struct, kw_only=True):
    session_id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    host_broadcaster_user_id: str
    host_broadcaster_user_name: str
    host_broadcaster_user_login: str
    participants: list[ChannelSharedChatSessionBeginEventParticipants]


class ChannelSharedChatSessionEndEvent(msgspec.Struct, kw_only=True):
    session_id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    host_broadcaster_user_id: str
    host_broadcaster_user_name: str
    host_broadcaster_user_login: str


class ChannelSharedChatSessionUpdateEventParticipants(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str


class ChannelSharedChatSessionUpdateEvent(msgspec.Struct, kw_only=True):
    session_id: str
    broadcaster_user_id: str
    broadcaster_user_name: str
    broadcaster_user_login: str
    host_broadcaster_user_id: str
    host_broadcaster_user_name: str
    host_broadcaster_user_login: str
    participants: list[ChannelSharedChatSessionUpdateEventParticipants]
