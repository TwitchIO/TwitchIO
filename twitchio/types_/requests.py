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

from typing import Any, Literal, NotRequired, TypedDict
lazy from collections.abc import Mapping

lazy from twitchio.models.game import PartialGame
lazy from twitchio.models.teams import PartialTeam
lazy from twitchio.models.user import PartialUser
lazy from twitchio.models.videos import PartialVideo
lazy from twitchio.types_.core import IdOr, NonStrSequenceOrSet


class GetAdScheduleRequestQueryT(TypedDict):
    broadcaster_id: str


class GetAdScheduleRequestT(TypedDict):
    query: GetAdScheduleRequestQueryT


class SnoozeNextAdRequestQueryT(TypedDict):
    broadcaster_id: str


class SnoozeNextAdRequestT(TypedDict):
    query: SnoozeNextAdRequestQueryT


class StartCommercialRequestBodyT(TypedDict):
    broadcaster_id: str
    length: int


class StartCommercialRequestT(TypedDict):
    body: StartCommercialRequestBodyT


class GetExtensionAnalyticsRequestQueryT(TypedDict):
    extension_id: NotRequired[str]
    type: NotRequired[str]
    started_at: NotRequired[str]
    ended_at: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]


class GetExtensionAnalyticsRequestT(TypedDict):
    query: GetExtensionAnalyticsRequestQueryT


class GetGameAnalyticsRequestQueryT(TypedDict):
    game_id: NotRequired[IdOr[PartialGame]]
    type: NotRequired[str]
    started_at: NotRequired[str]
    ended_at: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]


class GetGameAnalyticsRequestT(TypedDict):
    query: GetGameAnalyticsRequestQueryT


class GetCheermotesRequestQueryT(TypedDict):
    broadcaster_id: NotRequired[str]


class GetCheermotesRequestT(TypedDict):
    query: GetCheermotesRequestQueryT


class GetCustomPowerUpRequestQueryT(TypedDict):
    broadcaster_id: str
    id: NotRequired[str]
    only_manageable_rewards: NotRequired[bool]


class GetCustomPowerUpRequestT(TypedDict):
    query: GetCustomPowerUpRequestQueryT


class CreateCustomPowerUpRequestQueryT(TypedDict):
    broadcaster_id: str


class CreateCustomPowerUpRequestBodyT(TypedDict):
    title: str
    bits: int
    prompt: NotRequired[str]
    is_enabled: NotRequired[bool]
    background_color: NotRequired[str]
    is_user_input_required: NotRequired[bool]
    is_max_per_stream_enabled: NotRequired[bool]
    max_per_stream: NotRequired[int]
    is_max_per_user_per_stream_enabled: NotRequired[bool]
    max_per_user_per_stream: NotRequired[int]
    is_global_cooldown_enabled: NotRequired[bool]
    global_cooldown_seconds: NotRequired[int]


class CreateCustomPowerUpRequestT(TypedDict):
    query: CreateCustomPowerUpRequestQueryT
    body: CreateCustomPowerUpRequestBodyT


class UpdateCustomPowerUpRequestQueryT(TypedDict):
    broadcaster_id: str
    id: str


class UpdateCustomPowerUpRequestBodyT(TypedDict):
    is_paused: NotRequired[bool]
    title: NotRequired[str]
    bits: NotRequired[int]
    prompt: NotRequired[str]
    is_enabled: NotRequired[bool]
    background_color: NotRequired[str]
    is_user_input_required: NotRequired[bool]
    is_max_per_stream_enabled: NotRequired[bool]
    max_per_stream: NotRequired[int]
    is_max_per_user_per_stream_enabled: NotRequired[bool]
    max_per_user_per_stream: NotRequired[int]
    is_global_cooldown_enabled: NotRequired[bool]
    global_cooldown_seconds: NotRequired[int]


class UpdateCustomPowerUpRequestT(TypedDict):
    query: UpdateCustomPowerUpRequestQueryT
    body: UpdateCustomPowerUpRequestBodyT


class DeleteCustomPowerUpRequestQueryT(TypedDict):
    broadcaster_id: str
    id: str


class DeleteCustomPowerUpRequestT(TypedDict):
    query: DeleteCustomPowerUpRequestQueryT


class GetBitsLeaderboardRequestQueryT(TypedDict):
    count: NotRequired[int]
    period: NotRequired[str]
    started_at: NotRequired[str]
    user_id: NotRequired[str]


class GetBitsLeaderboardRequestT(TypedDict):
    query: GetBitsLeaderboardRequestQueryT


class GetExtensionTransactionsRequestQueryT(TypedDict):
    extension_id: str
    id: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]


class GetExtensionTransactionsRequestT(TypedDict):
    query: GetExtensionTransactionsRequestQueryT


class GetContentClassificationLabelsRequestQueryT(TypedDict):
    locale: NotRequired[str]


class GetContentClassificationLabelsRequestT(TypedDict):
    query: GetContentClassificationLabelsRequestQueryT


class GetCustomRewardRequestQueryT(TypedDict):
    broadcaster_id: str
    id: NotRequired[str]
    only_manageable_rewards: NotRequired[bool]


class GetCustomRewardRequestT(TypedDict):
    query: GetCustomRewardRequestQueryT


class CreateCustomRewardsRequestQueryT(TypedDict):
    broadcaster_id: str


class CreateCustomRewardsRequestBodyT(TypedDict):
    title: str
    cost: int
    prompt: NotRequired[str]
    is_enabled: NotRequired[bool]
    background_color: NotRequired[str]
    is_user_input_required: NotRequired[bool]
    is_max_per_stream_enabled: NotRequired[bool]
    max_per_stream: NotRequired[int]
    is_max_per_user_per_stream_enabled: NotRequired[bool]
    max_per_user_per_stream: NotRequired[int]
    is_global_cooldown_enabled: NotRequired[bool]
    global_cooldown_seconds: NotRequired[int]
    should_redemptions_skip_request_queue: NotRequired[bool]


class CreateCustomRewardsRequestT(TypedDict):
    query: CreateCustomRewardsRequestQueryT
    body: CreateCustomRewardsRequestBodyT


class UpdateCustomRewardRequestQueryT(TypedDict):
    broadcaster_id: str
    id: str


class UpdateCustomRewardRequestBodyT(TypedDict):
    title: NotRequired[str]
    prompt: NotRequired[str]
    cost: NotRequired[int]
    background_color: NotRequired[str]
    is_enabled: NotRequired[bool]
    is_user_input_required: NotRequired[bool]
    is_max_per_stream_enabled: NotRequired[bool]
    max_per_stream: NotRequired[int]
    is_max_per_user_per_stream_enabled: NotRequired[bool]
    max_per_user_per_stream: NotRequired[int]
    is_global_cooldown_enabled: NotRequired[bool]
    global_cooldown_seconds: NotRequired[int]
    is_paused: NotRequired[bool]
    should_redemptions_skip_request_queue: NotRequired[bool]


class UpdateCustomRewardRequestT(TypedDict):
    query: UpdateCustomRewardRequestQueryT
    body: UpdateCustomRewardRequestBodyT


class DeleteCustomRewardRequestQueryT(TypedDict):
    broadcaster_id: str
    id: str


class DeleteCustomRewardRequestT(TypedDict):
    query: DeleteCustomRewardRequestQueryT


class GetCustomRewardRedemptionRequestQueryT(TypedDict):
    broadcaster_id: str
    reward_id: str
    status: NotRequired[str]
    id: NotRequired[str]
    sort: NotRequired[str]
    after: NotRequired[str]
    first: NotRequired[int]


class GetCustomRewardRedemptionRequestT(TypedDict):
    query: GetCustomRewardRedemptionRequestQueryT


class UpdateRedemptionStatusRequestQueryT(TypedDict):
    id: str
    broadcaster_id: str
    reward_id: str


class UpdateRedemptionStatusRequestBodyT(TypedDict):
    status: str


class UpdateRedemptionStatusRequestT(TypedDict):
    query: UpdateRedemptionStatusRequestQueryT
    body: UpdateRedemptionStatusRequestBodyT


class GetChannelInformationRequestQueryT(TypedDict):
    broadcaster_id: str


class GetChannelInformationRequestT(TypedDict):
    query: GetChannelInformationRequestQueryT


class ModifyChannelInformationRequestQueryT(TypedDict):
    broadcaster_id: str


class ModifyChannelInformationRequestBodyContentClassificationLabelsT(TypedDict):
    id: str
    is_enabled: bool


class ModifyChannelInformationRequestBodyT(TypedDict):
    game_id: NotRequired[str]
    broadcaster_language: NotRequired[str]
    title: NotRequired[str]
    delay: NotRequired[int]
    tags: NotRequired[list[str]]
    content_classification_labels: NotRequired[list[ModifyChannelInformationRequestBodyContentClassificationLabelsT]]
    is_branded_content: NotRequired[bool]


class ModifyChannelInformationRequestT(TypedDict):
    query: ModifyChannelInformationRequestQueryT
    body: ModifyChannelInformationRequestBodyT


class GetChannelEditorsRequestQueryT(TypedDict):
    broadcaster_id: str


class GetChannelEditorsRequestT(TypedDict):
    query: GetChannelEditorsRequestQueryT


class GetFollowedChannelsRequestQueryT(TypedDict):
    user_id: str
    broadcaster_id: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]


class GetFollowedChannelsRequestT(TypedDict):
    query: GetFollowedChannelsRequestQueryT


class GetChannelFollowersRequestQueryT(TypedDict):
    user_id: NotRequired[str]
    broadcaster_id: str
    first: NotRequired[int]
    after: NotRequired[str]


class GetChannelFollowersRequestT(TypedDict):
    query: GetChannelFollowersRequestQueryT


class GetCharityCampaignRequestQueryT(TypedDict):
    broadcaster_id: str


class GetCharityCampaignRequestT(TypedDict):
    query: GetCharityCampaignRequestQueryT


class GetCharityCampaignDonationsRequestQueryT(TypedDict):
    broadcaster_id: str
    first: NotRequired[int]
    after: NotRequired[str]


class GetCharityCampaignDonationsRequestT(TypedDict):
    query: GetCharityCampaignDonationsRequestQueryT


class SendChatAnnouncementRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class SendChatAnnouncementRequestBodyT(TypedDict):
    message: str
    color: NotRequired[str]
    for_source_only: NotRequired[bool]


class SendChatAnnouncementRequestT(TypedDict):
    query: SendChatAnnouncementRequestQueryT
    body: SendChatAnnouncementRequestBodyT


class GetChannelChatBadgesRequestQueryT(TypedDict):
    broadcaster_id: str


class GetChannelChatBadgesRequestT(TypedDict):
    query: GetChannelChatBadgesRequestQueryT


class GetGlobalChatBadgesRequestT(TypedDict):
    pass


class GetChattersRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    first: NotRequired[int]
    after: NotRequired[str]


class GetChattersRequestT(TypedDict):
    query: GetChattersRequestQueryT


class GetUserChatColorRequestQueryT(TypedDict):
    user_id: str


class GetUserChatColorRequestT(TypedDict):
    query: GetUserChatColorRequestQueryT


class UpdateUserChatColorRequestQueryT(TypedDict):
    user_id: str
    color: str


class UpdateUserChatColorRequestT(TypedDict):
    query: UpdateUserChatColorRequestQueryT


class GetChannelEmotesRequestQueryT(TypedDict):
    broadcaster_id: str


class GetChannelEmotesRequestT(TypedDict):
    query: GetChannelEmotesRequestQueryT


class GetGlobalEmotesRequestT(TypedDict):
    pass


class GetEmoteSetsRequestQueryT(TypedDict):
    emote_set_id: str


class GetEmoteSetsRequestT(TypedDict):
    query: GetEmoteSetsRequestQueryT


class GetUserEmotesRequestQueryT(TypedDict):
    user_id: str
    after: NotRequired[str]
    broadcaster_id: NotRequired[str]


class GetUserEmotesRequestT(TypedDict):
    query: GetUserEmotesRequestQueryT


class SendChatMessageRequestBodyT(TypedDict):
    broadcaster_id: str
    sender_id: str
    message: str
    reply_parent_message_id: NotRequired[str]
    for_source_only: NotRequired[bool]
    pin: NotRequired[bool]


class SendChatMessageRequestT(TypedDict):
    body: SendChatMessageRequestBodyT


class GetPinnedChatMessageRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class GetPinnedChatMessageRequestT(TypedDict):
    query: GetPinnedChatMessageRequestQueryT


class PinChatMessageRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    message_id: str
    duration_seconds: NotRequired[int]


class PinChatMessageRequestT(TypedDict):
    query: PinChatMessageRequestQueryT


class UpdatePinnedChatMessageRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    message_id: str
    duration_seconds: NotRequired[int]


class UpdatePinnedChatMessageRequestT(TypedDict):
    query: UpdatePinnedChatMessageRequestQueryT


class UnpinChatMessageRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    message_id: str


class UnpinChatMessageRequestT(TypedDict):
    query: UnpinChatMessageRequestQueryT


class GetChatSettingsRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: NotRequired[str]


class GetChatSettingsRequestT(TypedDict):
    query: GetChatSettingsRequestQueryT


class UpdateChatSettingsRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class UpdateChatSettingsRequestBodyT(TypedDict):
    emote_mode: NotRequired[bool]
    follower_mode: NotRequired[bool]
    follower_mode_duration: NotRequired[int]
    non_moderator_chat_delay: NotRequired[bool]
    non_moderator_chat_delay_duration: NotRequired[int]
    slow_mode: NotRequired[bool]
    slow_mode_wait_time: NotRequired[int]
    subscriber_mode: NotRequired[bool]
    unique_chat_mode: NotRequired[bool]


class UpdateChatSettingsRequestT(TypedDict):
    query: UpdateChatSettingsRequestQueryT
    body: UpdateChatSettingsRequestBodyT


class SendAShoutoutRequestQueryT(TypedDict):
    from_broadcaster_id: str
    to_broadcaster_id: str
    moderator_id: str


class SendAShoutoutRequestT(TypedDict):
    query: SendAShoutoutRequestQueryT


class GetSharedChatSessionRequestQueryT(TypedDict):
    broadcaster_id: str


class GetSharedChatSessionRequestT(TypedDict):
    query: GetSharedChatSessionRequestQueryT


class GetClipsRequestQueryT(TypedDict):
    broadcaster_id: NotRequired[str]
    game_id: NotRequired[str]
    id: NotRequired[str]
    started_at: NotRequired[str]
    ended_at: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]
    is_featured: NotRequired[bool]


class GetClipsRequestT(TypedDict):
    query: GetClipsRequestQueryT


class CreateClipRequestQueryT(TypedDict):
    broadcaster_id: str
    title: NotRequired[str]
    duration: NotRequired[float]


class CreateClipRequestT(TypedDict):
    query: CreateClipRequestQueryT


class GetClipsDownloadRequestQueryT(TypedDict):
    editor_id: str
    broadcaster_id: str
    clip_id: str


class GetClipsDownloadRequestT(TypedDict):
    query: GetClipsDownloadRequestQueryT


class CreateClipFromVODRequestQueryT(TypedDict):
    editor_id: str
    broadcaster_id: str
    vod_id: str
    vod_offset: int
    duration: NotRequired[float]
    title: str


class CreateClipFromVODRequestT(TypedDict):
    query: CreateClipFromVODRequestQueryT


class GetConduitsRequestT(TypedDict):
    pass


class CreateConduitsRequestBodyT(TypedDict):
    shard_count: int


class CreateConduitsRequestT(TypedDict):
    body: CreateConduitsRequestBodyT


class UpdateConduitsRequestBodyT(TypedDict):
    id: str
    shard_count: int


class UpdateConduitsRequestT(TypedDict):
    body: UpdateConduitsRequestBodyT


class DeleteConduitRequestQueryT(TypedDict):
    id: str


class DeleteConduitRequestT(TypedDict):
    query: DeleteConduitRequestQueryT


class GetConduitShardsRequestQueryT(TypedDict):
    conduit_id: str
    status: NotRequired[str]
    after: NotRequired[str]


class GetConduitShardsRequestT(TypedDict):
    query: GetConduitShardsRequestQueryT


class UpdateConduitShardsRequestBodyShardsTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]


class UpdateConduitShardsRequestBodyShardsT(TypedDict):
    id: str
    transport: UpdateConduitShardsRequestBodyShardsTransportT


class UpdateConduitShardsRequestBodyT(TypedDict):
    conduit_id: str
    shards: list[UpdateConduitShardsRequestBodyShardsT]


class UpdateConduitShardsRequestT(TypedDict):
    body: UpdateConduitShardsRequestBodyT


class GetDropsEntitlementsRequestQueryT(TypedDict):
    id: NotRequired[str]
    user_id: NotRequired[str]
    game_id: NotRequired[str]
    fulfillment_status: NotRequired[str]
    after: NotRequired[str]
    first: NotRequired[int]


class GetDropsEntitlementsRequestT(TypedDict):
    query: GetDropsEntitlementsRequestQueryT


class UpdateDropsEntitlementsRequestBodyT(TypedDict):
    entitlement_ids: list[str]
    fulfillment_status: str


class UpdateDropsEntitlementsRequestT(TypedDict):
    body: UpdateDropsEntitlementsRequestBodyT


class GetEventSubSubscriptionsRequestQueryT(TypedDict):
    status: NotRequired[str]
    type: NotRequired[str]
    user_id: NotRequired[str]
    subscription_id: NotRequired[str]
    conduit_id: NotRequired[str]
    after: NotRequired[str]


class GetEventSubSubscriptionsRequestT(TypedDict):
    query: GetEventSubSubscriptionsRequestQueryT


class CreateEventSubSubscriptionRequestBodyTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class CreateEventSubSubscriptionRequestBodyT(TypedDict):
    type: str
    version: str
    condition: Mapping[str, Any]
    transport: CreateEventSubSubscriptionRequestBodyTransportT
    is_batching_enabled: NotRequired[bool]


class CreateEventSubSubscriptionRequestT(TypedDict):
    body: CreateEventSubSubscriptionRequestBodyT


class DeleteEventSubSubscriptionRequestQueryT(TypedDict):
    id: str


class DeleteEventSubSubscriptionRequestT(TypedDict):
    query: DeleteEventSubSubscriptionRequestQueryT


class GetExtensionBitsProductsRequestQueryT(TypedDict):
    should_include_all: NotRequired[bool]


class GetExtensionBitsProductsRequestT(TypedDict):
    query: GetExtensionBitsProductsRequestQueryT


class UpdateExtensionBitsProductRequestBodyCostT(TypedDict):
    amount: int
    type: str


class UpdateExtensionBitsProductRequestBodyT(TypedDict):
    sku: str
    cost: UpdateExtensionBitsProductRequestBodyCostT
    display_name: str
    in_development: NotRequired[bool]
    expiration: NotRequired[str]
    is_broadcast: NotRequired[bool]


class UpdateExtensionBitsProductRequestT(TypedDict):
    body: UpdateExtensionBitsProductRequestBodyT


class GetExtensionsRequestQueryT(TypedDict):
    extension_id: str
    extension_version: NotRequired[str]


class GetExtensionsRequestT(TypedDict):
    query: GetExtensionsRequestQueryT


class SendExtensionChatMessageRequestQueryT(TypedDict):
    broadcaster_id: str


class SendExtensionChatMessageRequestBodyT(TypedDict):
    text: str
    extension_id: str
    extension_version: str


class SendExtensionChatMessageRequestT(TypedDict):
    query: SendExtensionChatMessageRequestQueryT
    body: SendExtensionChatMessageRequestBodyT


class GetExtensionConfigurationSegmentRequestQueryT(TypedDict):
    broadcaster_id: NotRequired[str]
    extension_id: str
    segment: NotRequired[list[str]]


class GetExtensionConfigurationSegmentRequestT(TypedDict):
    query: GetExtensionConfigurationSegmentRequestQueryT


class SetExtensionConfigurationSegmentRequestBodyT(TypedDict):
    extension_id: str
    segment: str
    broadcaster_id: NotRequired[str]
    content: NotRequired[str]
    version: NotRequired[str]


class SetExtensionConfigurationSegmentRequestT(TypedDict):
    body: SetExtensionConfigurationSegmentRequestBodyT


class GetExtensionSecretsRequestQueryT(TypedDict):
    extension_id: str


class GetExtensionSecretsRequestT(TypedDict):
    query: GetExtensionSecretsRequestQueryT


class CreateExtensionSecretRequestQueryT(TypedDict):
    extension_id: str
    delay: NotRequired[int]


class CreateExtensionSecretRequestT(TypedDict):
    query: CreateExtensionSecretRequestQueryT


class GetExtensionLiveChannelsRequestQueryT(TypedDict):
    extension_id: str
    first: NotRequired[int]
    after: NotRequired[str]


class GetExtensionLiveChannelsRequestT(TypedDict):
    query: GetExtensionLiveChannelsRequestQueryT


class SendExtensionPubSubMessageRequestBodyT(TypedDict):
    target: list[str]
    broadcaster_id: NotRequired[str]
    is_global_broadcast: NotRequired[bool]
    message: str


class SendExtensionPubSubMessageRequestT(TypedDict):
    body: SendExtensionPubSubMessageRequestBodyT


class GetReleasedExtensionsRequestQueryT(TypedDict):
    extension_id: str
    extension_version: NotRequired[str]


class GetReleasedExtensionsRequestT(TypedDict):
    query: GetReleasedExtensionsRequestQueryT


class SetExtensionRequiredConfigurationRequestQueryT(TypedDict):
    broadcaster_id: str


class SetExtensionRequiredConfigurationRequestBodyT(TypedDict):
    extension_id: str
    extension_version: str
    required_configuration: str


class SetExtensionRequiredConfigurationRequestT(TypedDict):
    query: SetExtensionRequiredConfigurationRequestQueryT
    body: SetExtensionRequiredConfigurationRequestBodyT


class GetGamesRequestQueryT(TypedDict):
    id: NotRequired[NonStrSequenceOrSet[IdOr[PartialGame]]]
    name: NotRequired[NonStrSequenceOrSet[str]]
    igdb_id: NotRequired[NonStrSequenceOrSet[str]]


class GetGamesRequestT(TypedDict):
    query: GetGamesRequestQueryT


class GetTopGamesRequestQueryT(TypedDict):
    first: NotRequired[int]
    after: NotRequired[str]


class GetTopGamesRequestT(TypedDict):
    query: GetTopGamesRequestQueryT


class GetCreatorGoalsRequestQueryT(TypedDict):
    broadcaster_id: str


class GetCreatorGoalsRequestT(TypedDict):
    query: GetCreatorGoalsRequestQueryT


class GetChannelGuestStarSettingsRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class GetChannelGuestStarSettingsRequestT(TypedDict):
    query: GetChannelGuestStarSettingsRequestQueryT


class UpdateChannelGuestStarSettingsRequestQueryT(TypedDict):
    broadcaster_id: str


class UpdateChannelGuestStarSettingsRequestBodyT(TypedDict):
    is_moderator_send_live_enabled: NotRequired[bool]
    slot_count: NotRequired[int]
    is_browser_source_audio_enabled: NotRequired[bool]
    group_layout: NotRequired[str]
    regenerate_browser_sources: NotRequired[bool]


class UpdateChannelGuestStarSettingsRequestT(TypedDict):
    query: UpdateChannelGuestStarSettingsRequestQueryT
    body: UpdateChannelGuestStarSettingsRequestBodyT


class GetGuestStarInvitesRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    session_id: str


class GetGuestStarInvitesRequestT(TypedDict):
    query: GetGuestStarInvitesRequestQueryT


class SendGuestStarInviteRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    session_id: str
    guest_id: str


class SendGuestStarInviteRequestT(TypedDict):
    query: SendGuestStarInviteRequestQueryT


class DeleteGuestStarInviteRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    session_id: str
    guest_id: str


class DeleteGuestStarInviteRequestT(TypedDict):
    query: DeleteGuestStarInviteRequestQueryT


class GetGuestStarSessionRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class GetGuestStarSessionRequestT(TypedDict):
    query: GetGuestStarSessionRequestQueryT


class CreateGuestStarSessionRequestQueryT(TypedDict):
    broadcaster_id: str


class CreateGuestStarSessionRequestT(TypedDict):
    query: CreateGuestStarSessionRequestQueryT


class EndGuestStarSessionRequestQueryT(TypedDict):
    broadcaster_id: str
    session_id: str


class EndGuestStarSessionRequestT(TypedDict):
    query: EndGuestStarSessionRequestQueryT


class AssignGuestStarSlotRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    session_id: str
    guest_id: str
    slot_id: str


class AssignGuestStarSlotRequestT(TypedDict):
    query: AssignGuestStarSlotRequestQueryT


class UpdateGuestStarSlotRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    session_id: str
    source_slot_id: str
    destination_slot_id: str


class UpdateGuestStarSlotRequestT(TypedDict):
    query: UpdateGuestStarSlotRequestQueryT


class DeleteGuestStarSlotRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    session_id: str
    guest_id: str
    slot_id: str
    should_reinvite_guest: NotRequired[bool]


class DeleteGuestStarSlotRequestT(TypedDict):
    query: DeleteGuestStarSlotRequestQueryT


class UpdateGuestStarSlotSettingsRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    session_id: str
    slot_id: str
    is_audio_enabled: NotRequired[bool]
    is_video_enabled: NotRequired[bool]
    is_live: NotRequired[bool]


class UpdateGuestStarSlotSettingsRequestT(TypedDict):
    query: UpdateGuestStarSlotSettingsRequestQueryT


class GetHypeTrainStatusRequestQueryT(TypedDict):
    broadcaster_id: str


class GetHypeTrainStatusRequestT(TypedDict):
    query: GetHypeTrainStatusRequestQueryT


class GetVIPsRequestQueryT(TypedDict):
    user_id: NotRequired[str]
    broadcaster_id: str
    first: NotRequired[int]
    after: NotRequired[str]


class GetVIPsRequestT(TypedDict):
    query: GetVIPsRequestQueryT


class AddChannelVIPRequestQueryT(TypedDict):
    user_id: str
    broadcaster_id: str


class AddChannelVIPRequestT(TypedDict):
    query: AddChannelVIPRequestQueryT


class RemoveChannelVIPRequestQueryT(TypedDict):
    user_id: str
    broadcaster_id: str


class RemoveChannelVIPRequestT(TypedDict):
    query: RemoveChannelVIPRequestQueryT


class ManageHeldAutoModMessagesRequestBodyT(TypedDict):
    user_id: str
    msg_id: str
    action: str


class ManageHeldAutoModMessagesRequestT(TypedDict):
    body: ManageHeldAutoModMessagesRequestBodyT


class GetAutoModSettingsRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class GetAutoModSettingsRequestT(TypedDict):
    query: GetAutoModSettingsRequestQueryT


class UpdateAutoModSettingsRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class UpdateAutoModSettingsRequestBodyT(TypedDict):
    aggression: NotRequired[int]
    bullying: NotRequired[int]
    disability: NotRequired[int]
    misogyny: NotRequired[int]
    overall_level: NotRequired[int]
    race_ethnicity_or_religion: NotRequired[int]
    sex_based_terms: NotRequired[int]
    sexuality_sex_or_gender: NotRequired[int]
    swearing: NotRequired[int]


class UpdateAutoModSettingsRequestT(TypedDict):
    query: UpdateAutoModSettingsRequestQueryT
    body: UpdateAutoModSettingsRequestBodyT


class GetBannedUsersRequestQueryT(TypedDict):
    broadcaster_id: str
    user_id: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]


class GetBannedUsersRequestT(TypedDict):
    query: GetBannedUsersRequestQueryT


class BanUserRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class BanUserRequestBodyDataT(TypedDict):
    user_id: str
    duration: NotRequired[int]
    reason: NotRequired[str]


class BanUserRequestBodyT(TypedDict):
    data: BanUserRequestBodyDataT


class BanUserRequestT(TypedDict):
    query: BanUserRequestQueryT
    body: BanUserRequestBodyT


class UnbanUserRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    user_id: str


class UnbanUserRequestT(TypedDict):
    query: UnbanUserRequestQueryT


class GetBlockedTermsRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    first: NotRequired[int]
    after: NotRequired[str]


class GetBlockedTermsRequestT(TypedDict):
    query: GetBlockedTermsRequestQueryT


class AddBlockedTermRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class AddBlockedTermRequestBodyT(TypedDict):
    text: str


class AddBlockedTermRequestT(TypedDict):
    query: AddBlockedTermRequestQueryT
    body: AddBlockedTermRequestBodyT


class RemoveBlockedTermRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    id: str


class RemoveBlockedTermRequestT(TypedDict):
    query: RemoveBlockedTermRequestQueryT


class GetModeratedChannelsRequestQueryT(TypedDict):
    user_id: str
    after: NotRequired[str]
    first: NotRequired[int]


class GetModeratedChannelsRequestT(TypedDict):
    query: GetModeratedChannelsRequestQueryT


class DeleteChatMessagesRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    message_id: NotRequired[str]


class DeleteChatMessagesRequestT(TypedDict):
    query: DeleteChatMessagesRequestQueryT


class CheckAutoModStatusRequestQueryT(TypedDict):
    broadcaster_id: str


class CheckAutoModStatusRequestBodyDataT(TypedDict):
    msg_id: str
    msg_text: str


class CheckAutoModStatusRequestBodyT(TypedDict):
    data: list[CheckAutoModStatusRequestBodyDataT]


class CheckAutoModStatusRequestT(TypedDict):
    query: CheckAutoModStatusRequestQueryT
    body: CheckAutoModStatusRequestBodyT


class GetModeratorsRequestQueryT(TypedDict):
    broadcaster_id: str
    user_id: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]


class GetModeratorsRequestT(TypedDict):
    query: GetModeratorsRequestQueryT


class AddChannelModeratorRequestQueryT(TypedDict):
    broadcaster_id: str
    user_id: str


class AddChannelModeratorRequestT(TypedDict):
    query: AddChannelModeratorRequestQueryT


class RemoveChannelModeratorRequestQueryT(TypedDict):
    broadcaster_id: str
    user_id: str


class RemoveChannelModeratorRequestT(TypedDict):
    query: RemoveChannelModeratorRequestQueryT


class GetShieldModeStatusRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class GetShieldModeStatusRequestT(TypedDict):
    query: GetShieldModeStatusRequestQueryT


class UpdateShieldModeStatusRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class UpdateShieldModeStatusRequestBodyT(TypedDict):
    is_active: bool


class UpdateShieldModeStatusRequestT(TypedDict):
    query: UpdateShieldModeStatusRequestQueryT
    body: UpdateShieldModeStatusRequestBodyT


class AddSuspiciousStatusToChatUserRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class AddSuspiciousStatusToChatUserRequestBodyT(TypedDict):
    user_id: str
    status: str


class AddSuspiciousStatusToChatUserRequestT(TypedDict):
    query: AddSuspiciousStatusToChatUserRequestQueryT
    body: AddSuspiciousStatusToChatUserRequestBodyT


class RemoveSuspiciousStatusFromChatUserRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    user_id: str


class RemoveSuspiciousStatusFromChatUserRequestT(TypedDict):
    query: RemoveSuspiciousStatusFromChatUserRequestQueryT


class GetUnbanRequestsRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    status: str
    user_id: NotRequired[str]
    after: NotRequired[str]
    first: NotRequired[int]


class GetUnbanRequestsRequestT(TypedDict):
    query: GetUnbanRequestsRequestQueryT


class ResolveUnbanRequestsRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str
    unban_request_id: str
    status: str
    resolution_text: NotRequired[str]


class ResolveUnbanRequestsRequestT(TypedDict):
    query: ResolveUnbanRequestsRequestQueryT


class WarnChatUserRequestQueryT(TypedDict):
    broadcaster_id: str
    moderator_id: str


class WarnChatUserRequestBodyDataT(TypedDict):
    user_id: str
    reason: str


class WarnChatUserRequestBodyT(TypedDict):
    data: WarnChatUserRequestBodyDataT


class WarnChatUserRequestT(TypedDict):
    query: WarnChatUserRequestQueryT
    body: WarnChatUserRequestBodyT


class GetPollsRequestQueryT(TypedDict):
    broadcaster_id: str
    id: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]


class GetPollsRequestT(TypedDict):
    query: GetPollsRequestQueryT


class CreatePollRequestBodyChoicesT(TypedDict):
    title: str


class CreatePollRequestBodyT(TypedDict):
    broadcaster_id: str
    title: str
    choices: list[CreatePollRequestBodyChoicesT]
    duration: int
    channel_points_voting_enabled: NotRequired[bool]
    channel_points_per_vote: NotRequired[int]


class CreatePollRequestT(TypedDict):
    body: CreatePollRequestBodyT


class EndPollRequestBodyT(TypedDict):
    broadcaster_id: str
    id: str
    status: str


class EndPollRequestT(TypedDict):
    body: EndPollRequestBodyT


class GetPredictionsRequestQueryT(TypedDict):
    broadcaster_id: str
    id: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]


class GetPredictionsRequestT(TypedDict):
    query: GetPredictionsRequestQueryT


class CreatePredictionRequestBodyOutcomesT(TypedDict):
    title: str


class CreatePredictionRequestBodyT(TypedDict):
    broadcaster_id: str
    title: str
    outcomes: list[CreatePredictionRequestBodyOutcomesT]
    prediction_window: int


class CreatePredictionRequestT(TypedDict):
    body: CreatePredictionRequestBodyT


class EndPredictionRequestBodyT(TypedDict):
    broadcaster_id: str
    id: str
    status: str
    winning_outcome_id: NotRequired[str]


class EndPredictionRequestT(TypedDict):
    body: EndPredictionRequestBodyT


class StartARaidRequestQueryT(TypedDict):
    from_broadcaster_id: str
    to_broadcaster_id: IdOr[PartialUser]


class StartARaidRequestT(TypedDict):
    query: StartARaidRequestQueryT


class CancelARaidRequestQueryT(TypedDict):
    broadcaster_id: str


class CancelARaidRequestT(TypedDict):
    query: CancelARaidRequestQueryT


class GetChannelStreamScheduleRequestQueryT(TypedDict):
    broadcaster_id: str
    id: NotRequired[str]
    start_time: NotRequired[str]
    utc_offset: NotRequired[int]
    first: NotRequired[int]
    after: NotRequired[str]


class GetChannelStreamScheduleRequestT(TypedDict):
    query: GetChannelStreamScheduleRequestQueryT


class GetChannelICalendarRequestQueryT(TypedDict):
    broadcaster_id: str


class GetChannelICalendarRequestT(TypedDict):
    query: GetChannelICalendarRequestQueryT


class CreateChannelStreamScheduleSegmentRequestQueryT(TypedDict):
    broadcaster_id: str


class CreateChannelStreamScheduleSegmentRequestBodyT(TypedDict):
    start_time: str
    timezone: str
    duration: int
    is_recurring: NotRequired[bool]
    category_id: NotRequired[str]
    title: NotRequired[str]


class CreateChannelStreamScheduleSegmentRequestT(TypedDict):
    query: CreateChannelStreamScheduleSegmentRequestQueryT
    body: CreateChannelStreamScheduleSegmentRequestBodyT


class UpdateChannelStreamScheduleSegmentRequestQueryT(TypedDict):
    broadcaster_id: str
    id: str


class UpdateChannelStreamScheduleSegmentRequestBodyT(TypedDict):
    start_time: NotRequired[str]
    duration: NotRequired[int]
    category_id: NotRequired[str]
    title: NotRequired[str]
    is_canceled: NotRequired[bool]
    timezone: NotRequired[str]


class UpdateChannelStreamScheduleSegmentRequestT(TypedDict):
    query: UpdateChannelStreamScheduleSegmentRequestQueryT
    body: UpdateChannelStreamScheduleSegmentRequestBodyT


class DeleteChannelStreamScheduleSegmentRequestQueryT(TypedDict):
    broadcaster_id: str
    id: str


class DeleteChannelStreamScheduleSegmentRequestT(TypedDict):
    query: DeleteChannelStreamScheduleSegmentRequestQueryT


class UpdateChannelStreamScheduleRequestQueryT(TypedDict):
    broadcaster_id: str
    is_vacation_enabled: NotRequired[bool]
    vacation_start_time: NotRequired[str]
    vacation_end_time: NotRequired[str]
    timezone: NotRequired[str]


class UpdateChannelStreamScheduleRequestT(TypedDict):
    query: UpdateChannelStreamScheduleRequestQueryT


class SearchCategoriesRequestQueryT(TypedDict):
    query: str
    first: NotRequired[int]
    after: NotRequired[str]


class SearchCategoriesRequestT(TypedDict):
    query: SearchCategoriesRequestQueryT


class SearchChannelsRequestQueryT(TypedDict):
    query: str
    live_only: NotRequired[bool]
    first: NotRequired[int]
    after: NotRequired[str]


class SearchChannelsRequestT(TypedDict):
    query: SearchChannelsRequestQueryT


class GetStreamsRequestQueryT(TypedDict):
    user_id: NotRequired[str]
    user_login: NotRequired[str]
    game_id: NotRequired[str]
    type: NotRequired[str]
    language: NotRequired[str]
    first: NotRequired[int]
    before: NotRequired[str]
    after: NotRequired[str]


class GetStreamsRequestT(TypedDict):
    query: GetStreamsRequestQueryT


class GetFollowedStreamsRequestQueryT(TypedDict):
    user_id: str
    first: NotRequired[int]
    after: NotRequired[str]


class GetFollowedStreamsRequestT(TypedDict):
    query: GetFollowedStreamsRequestQueryT


class GetStreamKeyRequestQueryT(TypedDict):
    broadcaster_id: str


class GetStreamKeyRequestT(TypedDict):
    query: GetStreamKeyRequestQueryT


class GetStreamMarkersRequestQueryT(TypedDict):
    user_id: NotRequired[str]
    video_id: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]


class GetStreamMarkersRequestT(TypedDict):
    query: GetStreamMarkersRequestQueryT


class CreateStreamMarkerRequestBodyT(TypedDict):
    user_id: str
    description: NotRequired[str]


class CreateStreamMarkerRequestT(TypedDict):
    body: CreateStreamMarkerRequestBodyT


class GetBroadcasterSubscriptionsRequestQueryT(TypedDict):
    broadcaster_id: str
    user_id: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]
    before: NotRequired[str]


class GetBroadcasterSubscriptionsRequestT(TypedDict):
    query: GetBroadcasterSubscriptionsRequestQueryT


class CheckUserSubscriptionRequestQueryT(TypedDict):
    broadcaster_id: str
    user_id: str


class CheckUserSubscriptionRequestT(TypedDict):
    query: CheckUserSubscriptionRequestQueryT


class GetTeamsRequestQueryT(TypedDict):
    name: NotRequired[str]
    id: NotRequired[IdOr[PartialTeam]]


class GetTeamsRequestT(TypedDict):
    query: GetTeamsRequestQueryT


class GetChannelTeamsRequestQueryT(TypedDict):
    broadcaster_id: str


class GetChannelTeamsRequestT(TypedDict):
    query: GetChannelTeamsRequestQueryT


class GetAuthorizationByUserRequestQueryT(TypedDict):
    user_id: str


class GetAuthorizationByUserRequestT(TypedDict):
    query: GetAuthorizationByUserRequestQueryT


class GetUsersRequestQueryT(TypedDict):
    id: NotRequired[str]
    login: NotRequired[str]


class GetUsersRequestT(TypedDict):
    query: GetUsersRequestQueryT


class UpdateUserRequestQueryT(TypedDict):
    description: NotRequired[str]


class UpdateUserRequestT(TypedDict):
    query: UpdateUserRequestQueryT


class GetUserBlockListRequestQueryT(TypedDict):
    broadcaster_id: str
    user_id: NotRequired[str]
    first: NotRequired[int]
    after: NotRequired[str]


class GetUserBlockListRequestT(TypedDict):
    query: GetUserBlockListRequestQueryT


class BlockUserRequestQueryT(TypedDict):
    target_user_id: str
    source_context: NotRequired[str]
    reason: NotRequired[str]


class BlockUserRequestT(TypedDict):
    query: BlockUserRequestQueryT


class UnblockUserRequestQueryT(TypedDict):
    target_user_id: str


class UnblockUserRequestT(TypedDict):
    query: UnblockUserRequestQueryT


class GetUserActiveExtensionsRequestQueryT(TypedDict):
    user_id: NotRequired[str]


class GetUserActiveExtensionsRequestT(TypedDict):
    query: GetUserActiveExtensionsRequestQueryT


class UpdateUserExtensionsRequestBodyT(TypedDict):
    data: Mapping[str, Any]


class UpdateUserExtensionsRequestT(TypedDict):
    body: UpdateUserExtensionsRequestBodyT


class GetUserExtensionsRequestT(TypedDict):
    pass


class GetVideosRequestQueryT(TypedDict):
    id: NotRequired[NonStrSequenceOrSet[IdOr[PartialVideo]]]
    user_id: NotRequired[IdOr[PartialUser]]
    game_id: NotRequired[IdOr[PartialGame]]
    language: NotRequired[str]
    period: NotRequired[Literal["all", "day", "month", "week"]]
    sort: NotRequired[Literal["time", "trending", "views"]]
    type: NotRequired[Literal["all", "archive", "highlight", "upload"]]
    first: NotRequired[int]
    after: NotRequired[str]
    before: NotRequired[str]


class GetVideosRequestT(TypedDict):
    query: GetVideosRequestQueryT


class DeleteVideosRequestQueryT(TypedDict):
    id: NonStrSequenceOrSet[IdOr[PartialVideo]]


class DeleteVideosRequestT(TypedDict):
    query: DeleteVideosRequestQueryT


class SendWhisperRequestQueryT(TypedDict):
    from_user_id: str
    to_user_id: IdOr[PartialUser]


class SendWhisperRequestBodyT(TypedDict):
    message: str


class SendWhisperRequestT(TypedDict):
    query: SendWhisperRequestQueryT
    body: SendWhisperRequestBodyT


class RefreshTokenRequestT(TypedDict):
    client_id: str
    client_secret: str
    grant_type: str
    refresh_token: str


class RevokeTokenRequestT(TypedDict):
    client_id: str
    token: str


class ImplicitGrantAuthorizeRequestT(TypedDict):
    client_id: str
    force_verify: NotRequired[bool]
    redirect_uri: str
    response_type: str
    scope: str
    state: NotRequired[str]


class ClientCredentialsTokenRequestT(TypedDict):
    client_id: str
    client_secret: str
    grant_type: str


class PkceAuthorizeRequestT(TypedDict):
    client_id: str
    code_challenge: str
    code_challenge_method: str
    force_verify: NotRequired[bool]
    redirect_uri: str
    response_type: str
    scope: str
    state: NotRequired[str]


class PkceTokenRequestT(TypedDict):
    client_id: str
    client_secret: NotRequired[str]
    code: str
    code_verifier: str
    grant_type: str
    redirect_uri: str


class AuthorizationCodeAuthorizeRequestT(TypedDict):
    client_id: str
    force_verify: NotRequired[bool]
    redirect_uri: str
    response_type: str
    scope: str
    state: NotRequired[str]


class AuthorizationCodeTokenRequestT(TypedDict):
    client_id: str
    client_secret: str
    code: str
    grant_type: str
    redirect_uri: str


class DeviceAuthorizationRequestT(TypedDict):
    client_id: str
    scopes: str


class DeviceTokenRequestT(TypedDict):
    client_id: str
    scopes: str
    device_code: str
    grant_type: str


class OidcImplicitAuthorizeRequestT(TypedDict):
    claims: NotRequired[str]
    client_id: str
    force_verify: NotRequired[bool]
    nonce: NotRequired[str]
    redirect_uri: str
    response_type: str
    scope: str
    state: NotRequired[str]


class OidcAuthorizationCodeAuthorizeRequestT(TypedDict):
    claims: NotRequired[str]
    client_id: str
    force_verify: NotRequired[bool]
    nonce: NotRequired[str]
    redirect_uri: str
    response_type: str
    scope: str
    state: NotRequired[str]


class OidcAuthorizationCodeTokenRequestT(TypedDict):
    client_id: str
    client_secret: str
    code: str
    grant_type: str
    redirect_uri: str


class AutoModMessageHoldRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class AutoModMessageHoldRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class AutoModMessageHoldRequestT(TypedDict):
    type: str
    version: str
    condition: AutoModMessageHoldRequestConditionT
    transport: AutoModMessageHoldRequestTransportT


class AutoModMessageHoldV2RequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class AutoModMessageHoldV2RequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class AutoModMessageHoldV2RequestT(TypedDict):
    type: str
    version: str
    condition: AutoModMessageHoldV2RequestConditionT
    transport: AutoModMessageHoldV2RequestTransportT


class AutoModMessageUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class AutoModMessageUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class AutoModMessageUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: AutoModMessageUpdateRequestConditionT
    transport: AutoModMessageUpdateRequestTransportT


class AutoModMessageUpdateV2RequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class AutoModMessageUpdateV2RequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class AutoModMessageUpdateV2RequestT(TypedDict):
    type: str
    version: str
    condition: AutoModMessageUpdateV2RequestConditionT
    transport: AutoModMessageUpdateV2RequestTransportT


class AutoModSettingsUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class AutoModSettingsUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class AutoModSettingsUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: AutoModSettingsUpdateRequestConditionT
    transport: AutoModSettingsUpdateRequestTransportT


class AutoModTermsUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class AutoModTermsUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class AutoModTermsUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: AutoModTermsUpdateRequestConditionT
    transport: AutoModTermsUpdateRequestTransportT


class ChannelAdBreakBeginRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelAdBreakBeginRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelAdBreakBeginRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelAdBreakBeginRequestConditionT
    transport: ChannelAdBreakBeginRequestTransportT


class ChannelBitsUseRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelBitsUseRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelBitsUseRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelBitsUseRequestConditionT
    transport: ChannelBitsUseRequestTransportT


class ChannelCheerRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelCheerRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelCheerRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelCheerRequestConditionT
    transport: ChannelCheerRequestTransportT


class ChannelCustomPowerUpsRedemptionAddRequestConditionT(TypedDict):
    broadcaster_user_id: str
    reward_id: NotRequired[str | None]


class ChannelCustomPowerUpsRedemptionAddRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelCustomPowerUpsRedemptionAddRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelCustomPowerUpsRedemptionAddRequestConditionT
    transport: ChannelCustomPowerUpsRedemptionAddRequestTransportT


class ChannelFollowRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ChannelFollowRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelFollowRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelFollowRequestConditionT
    transport: ChannelFollowRequestTransportT


class ChannelRaidRequestConditionT(TypedDict):
    from_broadcaster_user_id: NotRequired[str]
    to_broadcaster_user_id: NotRequired[str]


class ChannelRaidRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelRaidRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelRaidRequestConditionT
    transport: ChannelRaidRequestTransportT


class ShoutoutCreateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ShoutoutCreateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ShoutoutCreateRequestT(TypedDict):
    type: str
    version: str
    condition: ShoutoutCreateRequestConditionT
    transport: ShoutoutCreateRequestTransportT


class ShoutoutReceivedRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ShoutoutReceivedRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ShoutoutReceivedRequestT(TypedDict):
    type: str
    version: str
    condition: ShoutoutReceivedRequestConditionT
    transport: ShoutoutReceivedRequestTransportT


class ChannelSubscribeRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelSubscribeRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelSubscribeRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelSubscribeRequestConditionT
    transport: ChannelSubscribeRequestTransportT


class ChannelSubscriptionEndRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelSubscriptionEndRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelSubscriptionEndRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelSubscriptionEndRequestConditionT
    transport: ChannelSubscriptionEndRequestTransportT


class ChannelSubscriptionGiftRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelSubscriptionGiftRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelSubscriptionGiftRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelSubscriptionGiftRequestConditionT
    transport: ChannelSubscriptionGiftRequestTransportT


class ChannelSubscriptionMessageRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelSubscriptionMessageRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelSubscriptionMessageRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelSubscriptionMessageRequestConditionT
    transport: ChannelSubscriptionMessageRequestTransportT


class ChannelUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelUpdateRequestConditionT
    transport: ChannelUpdateRequestTransportT


class ChannelVIPAddRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelVIPAddRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelVIPAddRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelVIPAddRequestConditionT
    transport: ChannelVIPAddRequestTransportT


class ChannelVIPRemoveRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelVIPRemoveRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelVIPRemoveRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelVIPRemoveRequestConditionT
    transport: ChannelVIPRemoveRequestTransportT


class ChannelBanRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelBanRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelBanRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelBanRequestConditionT
    transport: ChannelBanRequestTransportT


class ChannelModerateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ChannelModerateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelModerateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelModerateRequestConditionT
    transport: ChannelModerateRequestTransportT


class ChannelModerateV2RequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ChannelModerateV2RequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelModerateV2RequestT(TypedDict):
    type: str
    version: str
    condition: ChannelModerateV2RequestConditionT
    transport: ChannelModerateV2RequestTransportT


class ChannelModeratorAddRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelModeratorAddRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelModeratorAddRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelModeratorAddRequestConditionT
    transport: ChannelModeratorAddRequestTransportT


class ChannelModeratorRemoveRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelModeratorRemoveRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelModeratorRemoveRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelModeratorRemoveRequestConditionT
    transport: ChannelModeratorRemoveRequestTransportT


class ShieldModeBeginRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ShieldModeBeginRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ShieldModeBeginRequestT(TypedDict):
    type: str
    version: str
    condition: ShieldModeBeginRequestConditionT
    transport: ShieldModeBeginRequestTransportT


class ShieldModeEndRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ShieldModeEndRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ShieldModeEndRequestT(TypedDict):
    type: str
    version: str
    condition: ShieldModeEndRequestConditionT
    transport: ShieldModeEndRequestTransportT


class ChannelSuspiciousUserMessageRequestConditionT(TypedDict):
    moderator_user_id: str
    broadcaster_user_id: str


class ChannelSuspiciousUserMessageRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelSuspiciousUserMessageRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelSuspiciousUserMessageRequestConditionT
    transport: ChannelSuspiciousUserMessageRequestTransportT


class ChannelSuspiciousUserUpdateRequestConditionT(TypedDict):
    moderator_user_id: str
    broadcaster_user_id: str


class ChannelSuspiciousUserUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelSuspiciousUserUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelSuspiciousUserUpdateRequestConditionT
    transport: ChannelSuspiciousUserUpdateRequestTransportT


class ChannelUnbanRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelUnbanRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelUnbanRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelUnbanRequestConditionT
    transport: ChannelUnbanRequestTransportT


class ChannelUnbanRequestCreateRequestConditionT(TypedDict):
    moderator_user_id: str
    broadcaster_user_id: str


class ChannelUnbanRequestCreateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelUnbanRequestCreateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelUnbanRequestCreateRequestConditionT
    transport: ChannelUnbanRequestCreateRequestTransportT


class ChannelUnbanRequestResolveRequestConditionT(TypedDict):
    moderator_user_id: str
    broadcaster_user_id: str


class ChannelUnbanRequestResolveRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelUnbanRequestResolveRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelUnbanRequestResolveRequestConditionT
    transport: ChannelUnbanRequestResolveRequestTransportT


class ChannelWarningAcknowledgementRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ChannelWarningAcknowledgementRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelWarningAcknowledgementRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelWarningAcknowledgementRequestConditionT
    transport: ChannelWarningAcknowledgementRequestTransportT


class ChannelWarningSendRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ChannelWarningSendRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelWarningSendRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelWarningSendRequestConditionT
    transport: ChannelWarningSendRequestTransportT


class ChannelPointsAutomaticRewardRedemptionAddRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelPointsAutomaticRewardRedemptionAddRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPointsAutomaticRewardRedemptionAddRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPointsAutomaticRewardRedemptionAddRequestConditionT
    transport: ChannelPointsAutomaticRewardRedemptionAddRequestTransportT


class ChannelPointsAutomaticRewardRedemptionAddV2RequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelPointsAutomaticRewardRedemptionAddV2RequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPointsAutomaticRewardRedemptionAddV2RequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPointsAutomaticRewardRedemptionAddV2RequestConditionT
    transport: ChannelPointsAutomaticRewardRedemptionAddV2RequestTransportT


class ChannelPointsCustomRewardRedemptionAddRequestConditionT(TypedDict):
    broadcaster_user_id: str
    reward_id: NotRequired[str | None]


class ChannelPointsCustomRewardRedemptionAddRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPointsCustomRewardRedemptionAddRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPointsCustomRewardRedemptionAddRequestConditionT
    transport: ChannelPointsCustomRewardRedemptionAddRequestTransportT


class ChannelPointsCustomRewardRedemptionUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    reward_id: NotRequired[str | None]


class ChannelPointsCustomRewardRedemptionUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPointsCustomRewardRedemptionUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPointsCustomRewardRedemptionUpdateRequestConditionT
    transport: ChannelPointsCustomRewardRedemptionUpdateRequestTransportT


class ChannelPointsCustomRewardAddRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelPointsCustomRewardAddRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPointsCustomRewardAddRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPointsCustomRewardAddRequestConditionT
    transport: ChannelPointsCustomRewardAddRequestTransportT


class ChannelPointsCustomRewardRemoveRequestConditionT(TypedDict):
    broadcaster_user_id: str
    reward_id: NotRequired[str | None]


class ChannelPointsCustomRewardRemoveRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPointsCustomRewardRemoveRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPointsCustomRewardRemoveRequestConditionT
    transport: ChannelPointsCustomRewardRemoveRequestTransportT


class ChannelPointsCustomRewardUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    reward_id: NotRequired[str | None]


class ChannelPointsCustomRewardUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPointsCustomRewardUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPointsCustomRewardUpdateRequestConditionT
    transport: ChannelPointsCustomRewardUpdateRequestTransportT


class CharityDonationRequestConditionT(TypedDict):
    broadcaster_user_id: str


class CharityDonationRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class CharityDonationRequestT(TypedDict):
    type: str
    version: str
    condition: CharityDonationRequestConditionT
    transport: CharityDonationRequestTransportT


class CharityCampaignProgressRequestConditionT(TypedDict):
    broadcaster_user_id: str


class CharityCampaignProgressRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class CharityCampaignProgressRequestT(TypedDict):
    type: str
    version: str
    condition: CharityCampaignProgressRequestConditionT
    transport: CharityCampaignProgressRequestTransportT


class CharityCampaignStartRequestConditionT(TypedDict):
    broadcaster_user_id: str


class CharityCampaignStartRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class CharityCampaignStartRequestT(TypedDict):
    type: str
    version: str
    condition: CharityCampaignStartRequestConditionT
    transport: CharityCampaignStartRequestTransportT


class CharityCampaignStopRequestConditionT(TypedDict):
    broadcaster_user_id: str


class CharityCampaignStopRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class CharityCampaignStopRequestT(TypedDict):
    type: str
    version: str
    condition: CharityCampaignStopRequestConditionT
    transport: CharityCampaignStopRequestTransportT


class ChannelChatSettingsUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    user_id: str


class ChannelChatSettingsUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelChatSettingsUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelChatSettingsUpdateRequestConditionT
    transport: ChannelChatSettingsUpdateRequestTransportT


class ChannelChatClearRequestConditionT(TypedDict):
    broadcaster_user_id: str
    user_id: str


class ChannelChatClearRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelChatClearRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelChatClearRequestConditionT
    transport: ChannelChatClearRequestTransportT


class ChannelChatClearUserMessagesRequestConditionT(TypedDict):
    broadcaster_user_id: str
    user_id: str


class ChannelChatClearUserMessagesRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelChatClearUserMessagesRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelChatClearUserMessagesRequestConditionT
    transport: ChannelChatClearUserMessagesRequestTransportT


class ChannelChatMessageRequestConditionT(TypedDict):
    broadcaster_user_id: str
    user_id: str


class ChannelChatMessageRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelChatMessageRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelChatMessageRequestConditionT
    transport: ChannelChatMessageRequestTransportT


class ChannelChatMessageDeleteRequestConditionT(TypedDict):
    broadcaster_user_id: str
    user_id: str


class ChannelChatMessageDeleteRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelChatMessageDeleteRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelChatMessageDeleteRequestConditionT
    transport: ChannelChatMessageDeleteRequestTransportT


class ChannelChatNotificationRequestConditionT(TypedDict):
    broadcaster_user_id: str
    user_id: str


class ChannelChatNotificationRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelChatNotificationRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelChatNotificationRequestConditionT
    transport: ChannelChatNotificationRequestTransportT


class ChannelChatUserMessageHoldRequestConditionT(TypedDict):
    broadcaster_user_id: str
    user_id: str


class ChannelChatUserMessageHoldRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelChatUserMessageHoldRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelChatUserMessageHoldRequestConditionT
    transport: ChannelChatUserMessageHoldRequestTransportT


class ChannelChatUserMessageUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    user_id: str


class ChannelChatUserMessageUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelChatUserMessageUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelChatUserMessageUpdateRequestConditionT
    transport: ChannelChatUserMessageUpdateRequestTransportT


class ChannelSharedChatSessionBeginRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelSharedChatSessionBeginRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelSharedChatSessionBeginRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelSharedChatSessionBeginRequestConditionT
    transport: ChannelSharedChatSessionBeginRequestTransportT


class ChannelSharedChatSessionEndRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelSharedChatSessionEndRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelSharedChatSessionEndRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelSharedChatSessionEndRequestConditionT
    transport: ChannelSharedChatSessionEndRequestTransportT


class ChannelSharedChatSessionUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelSharedChatSessionUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelSharedChatSessionUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelSharedChatSessionUpdateRequestConditionT
    transport: ChannelSharedChatSessionUpdateRequestTransportT


class ConduitShardDisabledRequestConditionT(TypedDict):
    client_id: str
    conduit_id: NotRequired[str]


class ConduitShardDisabledRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ConduitShardDisabledRequestT(TypedDict):
    type: str
    version: str
    condition: ConduitShardDisabledRequestConditionT
    transport: ConduitShardDisabledRequestTransportT


class DropEntitlementGrantRequestConditionT(TypedDict):
    organization_id: str
    category_id: NotRequired[str]
    campaign_id: NotRequired[str]


class DropEntitlementGrantRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class DropEntitlementGrantRequestT(TypedDict):
    type: str
    version: str
    condition: DropEntitlementGrantRequestConditionT
    transport: DropEntitlementGrantRequestTransportT
    is_batching_enabled: bool


class ExtensionBitsTransactionCreateRequestConditionT(TypedDict):
    extension_client_id: str


class ExtensionBitsTransactionCreateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ExtensionBitsTransactionCreateRequestT(TypedDict):
    type: str
    version: str
    condition: ExtensionBitsTransactionCreateRequestConditionT
    transport: ExtensionBitsTransactionCreateRequestTransportT


class GoalBeginRequestConditionT(TypedDict):
    broadcaster_user_id: str


class GoalBeginRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class GoalBeginRequestT(TypedDict):
    type: str
    version: str
    condition: GoalBeginRequestConditionT
    transport: GoalBeginRequestTransportT


class GoalEndRequestConditionT(TypedDict):
    broadcaster_user_id: str


class GoalEndRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class GoalEndRequestT(TypedDict):
    type: str
    version: str
    condition: GoalEndRequestConditionT
    transport: GoalEndRequestTransportT


class GoalProgressRequestConditionT(TypedDict):
    broadcaster_user_id: str


class GoalProgressRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class GoalProgressRequestT(TypedDict):
    type: str
    version: str
    condition: GoalProgressRequestConditionT
    transport: GoalProgressRequestTransportT


class ChannelGuestStarGuestUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ChannelGuestStarGuestUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelGuestStarGuestUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelGuestStarGuestUpdateRequestConditionT
    transport: ChannelGuestStarGuestUpdateRequestTransportT


class ChannelGuestStarSessionBeginRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ChannelGuestStarSessionBeginRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelGuestStarSessionBeginRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelGuestStarSessionBeginRequestConditionT
    transport: ChannelGuestStarSessionBeginRequestTransportT


class ChannelGuestStarSessionEndRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ChannelGuestStarSessionEndRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelGuestStarSessionEndRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelGuestStarSessionEndRequestConditionT
    transport: ChannelGuestStarSessionEndRequestTransportT


class ChannelGuestStarSettingsUpdateRequestConditionT(TypedDict):
    broadcaster_user_id: str
    moderator_user_id: str


class ChannelGuestStarSettingsUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelGuestStarSettingsUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelGuestStarSettingsUpdateRequestConditionT
    transport: ChannelGuestStarSettingsUpdateRequestTransportT


class HypeTrainBeginRequestConditionT(TypedDict):
    broadcaster_user_id: str


class HypeTrainBeginRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class HypeTrainBeginRequestT(TypedDict):
    type: str
    version: str
    condition: HypeTrainBeginRequestConditionT
    transport: HypeTrainBeginRequestTransportT


class HypeTrainEndRequestConditionT(TypedDict):
    broadcaster_user_id: str


class HypeTrainEndRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class HypeTrainEndRequestT(TypedDict):
    type: str
    version: str
    condition: HypeTrainEndRequestConditionT
    transport: HypeTrainEndRequestTransportT


class HypeTrainProgressRequestConditionT(TypedDict):
    broadcaster_user_id: str


class HypeTrainProgressRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class HypeTrainProgressRequestT(TypedDict):
    type: str
    version: str
    condition: HypeTrainProgressRequestConditionT
    transport: HypeTrainProgressRequestTransportT


class ChannelPollBeginRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelPollBeginRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPollBeginRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPollBeginRequestConditionT
    transport: ChannelPollBeginRequestTransportT


class ChannelPollEndRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelPollEndRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPollEndRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPollEndRequestConditionT
    transport: ChannelPollEndRequestTransportT


class ChannelPollProgressRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelPollProgressRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPollProgressRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPollProgressRequestConditionT
    transport: ChannelPollProgressRequestTransportT


class ChannelPredictionBeginRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelPredictionBeginRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPredictionBeginRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPredictionBeginRequestConditionT
    transport: ChannelPredictionBeginRequestTransportT


class ChannelPredictionEndRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelPredictionEndRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPredictionEndRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPredictionEndRequestConditionT
    transport: ChannelPredictionEndRequestTransportT


class ChannelPredictionLockRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelPredictionLockRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPredictionLockRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPredictionLockRequestConditionT
    transport: ChannelPredictionLockRequestTransportT


class ChannelPredictionProgressRequestConditionT(TypedDict):
    broadcaster_user_id: str


class ChannelPredictionProgressRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class ChannelPredictionProgressRequestT(TypedDict):
    type: str
    version: str
    condition: ChannelPredictionProgressRequestConditionT
    transport: ChannelPredictionProgressRequestTransportT


class StreamOfflineRequestConditionT(TypedDict):
    broadcaster_user_id: str


class StreamOfflineRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class StreamOfflineRequestT(TypedDict):
    type: str
    version: str
    condition: StreamOfflineRequestConditionT
    transport: StreamOfflineRequestTransportT


class StreamOnlineRequestConditionT(TypedDict):
    broadcaster_user_id: str


class StreamOnlineRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class StreamOnlineRequestT(TypedDict):
    type: str
    version: str
    condition: StreamOnlineRequestConditionT
    transport: StreamOnlineRequestTransportT


class UserAuthorizationGrantRequestConditionT(TypedDict):
    client_id: str


class UserAuthorizationGrantRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class UserAuthorizationGrantRequestT(TypedDict):
    type: str
    version: str
    condition: UserAuthorizationGrantRequestConditionT
    transport: UserAuthorizationGrantRequestTransportT


class UserAuthorizationRevokeRequestConditionT(TypedDict):
    client_id: str


class UserAuthorizationRevokeRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class UserAuthorizationRevokeRequestT(TypedDict):
    type: str
    version: str
    condition: UserAuthorizationRevokeRequestConditionT
    transport: UserAuthorizationRevokeRequestTransportT


class UserUpdateRequestConditionT(TypedDict):
    user_id: str


class UserUpdateRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class UserUpdateRequestT(TypedDict):
    type: str
    version: str
    condition: UserUpdateRequestConditionT
    transport: UserUpdateRequestTransportT


class WhisperReceivedRequestConditionT(TypedDict):
    user_id: str


class WhisperReceivedRequestTransportT(TypedDict):
    method: str
    callback: NotRequired[str]
    secret: NotRequired[str]
    session_id: NotRequired[str]
    conduit_id: NotRequired[str]


class WhisperReceivedRequestT(TypedDict):
    type: str
    version: str
    condition: WhisperReceivedRequestConditionT
    transport: WhisperReceivedRequestTransportT
