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
    "GetChannelChatBadgesResponse",
    "GetChannelChatBadgesResponseData",
    "GetChannelChatBadgesResponseDataVersions",
    "GetChannelEmotesResponse",
    "GetChannelEmotesResponseData",
    "GetChannelEmotesResponseDataImages",
    "GetChatSettingsResponse",
    "GetChatSettingsResponseData",
    "GetChattersResponse",
    "GetChattersResponseData",
    "GetChattersResponsePagination",
    "GetEmoteSetsResponse",
    "GetEmoteSetsResponseData",
    "GetEmoteSetsResponseDataImages",
    "GetGlobalChatBadgesResponse",
    "GetGlobalChatBadgesResponseData",
    "GetGlobalChatBadgesResponseDataVersions",
    "GetGlobalEmotesResponse",
    "GetGlobalEmotesResponseData",
    "GetGlobalEmotesResponseDataImages",
    "GetPinnedChatMessageResponse",
    "GetPinnedChatMessageResponseData",
    "GetPinnedChatMessageResponseDataMessage",
    "GetPinnedChatMessageResponseDataMessageFragments",
    "GetPinnedChatMessageResponseDataMessageFragmentsCheermote",
    "GetPinnedChatMessageResponseDataMessageFragmentsEmote",
    "GetPinnedChatMessageResponseDataMessageFragmentsMention",
    "GetSharedChatSessionResponse",
    "GetSharedChatSessionResponseData",
    "GetSharedChatSessionResponseDataParticipants",
    "GetUserChatColorResponse",
    "GetUserChatColorResponseData",
    "GetUserEmotesResponse",
    "GetUserEmotesResponseData",
    "GetUserEmotesResponsePagination",
    "PinChatMessageResponse",
    "SendAShoutoutResponse",
    "SendChatAnnouncementResponse",
    "SendChatMessageResponse",
    "SendChatMessageResponseData",
    "SendChatMessageResponseDataDropReason",
    "UnpinChatMessageResponse",
    "UpdateChatSettingsResponse",
    "UpdateChatSettingsResponseData",
    "UpdatePinnedChatMessageResponse",
    "UpdateUserChatColorResponse",
)


class SendChatAnnouncementResponse(msgspec.Struct, kw_only=True):
    pass


class GetChannelChatBadgesResponseDataVersions(msgspec.Struct, kw_only=True):
    id: str
    image_url_1x: str
    image_url_2x: str
    image_url_4x: str
    title: str
    description: str
    click_action: str | None
    click_url: str | None


class GetChannelChatBadgesResponseData(msgspec.Struct, kw_only=True):
    set_id: str
    versions: list[GetChannelChatBadgesResponseDataVersions]


class GetChannelChatBadgesResponse(msgspec.Struct, kw_only=True):
    data: list[GetChannelChatBadgesResponseData]


class GetGlobalChatBadgesResponseDataVersions(msgspec.Struct, kw_only=True):
    id: str
    image_url_1x: str
    image_url_2x: str
    image_url_4x: str
    title: str
    description: str
    click_action: str | None
    click_url: str | None


class GetGlobalChatBadgesResponseData(msgspec.Struct, kw_only=True):
    set_id: str
    versions: list[GetGlobalChatBadgesResponseDataVersions]


class GetGlobalChatBadgesResponse(msgspec.Struct, kw_only=True):
    data: list[GetGlobalChatBadgesResponseData]


class GetChattersResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class GetChattersResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetChattersResponse(msgspec.Struct, kw_only=True):
    data: list[GetChattersResponseData]
    pagination: GetChattersResponsePagination
    total: int


class GetUserChatColorResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    color: str


class GetUserChatColorResponse(msgspec.Struct, kw_only=True):
    data: list[GetUserChatColorResponseData] | None


class UpdateUserChatColorResponse(msgspec.Struct, kw_only=True):
    pass


class GetChannelEmotesResponseDataImages(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class GetChannelEmotesResponseData(msgspec.Struct, kw_only=True):
    id: str
    name: str
    images: GetChannelEmotesResponseDataImages
    tier: str
    emote_type: str
    emote_set_id: str
    format: list[str]
    scale: list[str]
    theme_mode: list[str]


class GetChannelEmotesResponse(msgspec.Struct, kw_only=True):
    data: list[GetChannelEmotesResponseData]
    template: str


class GetGlobalEmotesResponseDataImages(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class GetGlobalEmotesResponseData(msgspec.Struct, kw_only=True):
    id: str
    name: str
    images: GetGlobalEmotesResponseDataImages
    format: list[str]
    scale: list[str]
    theme_mode: list[str]


class GetGlobalEmotesResponse(msgspec.Struct, kw_only=True):
    data: list[GetGlobalEmotesResponseData]
    template: str


class GetEmoteSetsResponseDataImages(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class GetEmoteSetsResponseData(msgspec.Struct, kw_only=True):
    id: str
    name: str
    images: GetEmoteSetsResponseDataImages
    emote_type: str
    emote_set_id: str
    owner_id: str
    format: list[str]
    scale: list[str]
    theme_mode: list[str]


class GetEmoteSetsResponse(msgspec.Struct, kw_only=True):
    data: list[GetEmoteSetsResponseData]
    template: str


class GetUserEmotesResponseData(msgspec.Struct, kw_only=True):
    id: str
    name: str
    emote_type: str
    emote_set_id: str
    owner_id: str
    format: list[str]
    scale: list[str]
    theme_mode: list[str]


class GetUserEmotesResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetUserEmotesResponse(msgspec.Struct, kw_only=True):
    data: list[GetUserEmotesResponseData]
    template: str
    pagination: GetUserEmotesResponsePagination


class SendChatMessageResponseDataDropReason(msgspec.Struct, kw_only=True):
    code: str
    message: str


class SendChatMessageResponseData(msgspec.Struct, kw_only=True):
    message_id: str
    is_sent: bool
    drop_reason: SendChatMessageResponseDataDropReason | None


class SendChatMessageResponse(msgspec.Struct, kw_only=True):
    data: list[SendChatMessageResponseData]


class GetPinnedChatMessageResponseDataMessageFragmentsCheermote(msgspec.Struct, kw_only=True):
    prefix: str
    bits: int
    tier: int


class GetPinnedChatMessageResponseDataMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str
    owner_id: str
    format: list[str]


class GetPinnedChatMessageResponseDataMessageFragmentsMention(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class GetPinnedChatMessageResponseDataMessageFragments(msgspec.Struct, kw_only=True):
    type: str
    text: str
    cheermote: GetPinnedChatMessageResponseDataMessageFragmentsCheermote | None
    emote: GetPinnedChatMessageResponseDataMessageFragmentsEmote | None
    mention: GetPinnedChatMessageResponseDataMessageFragmentsMention | None


class GetPinnedChatMessageResponseDataMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[GetPinnedChatMessageResponseDataMessageFragments]


class GetPinnedChatMessageResponseData(msgspec.Struct, kw_only=True):
    message_id: str
    broadcaster_id: str
    sender_user_id: str
    sender_user_login: str
    sender_user_name: str
    pinned_by_user_id: str
    pinned_by_user_login: str
    pinned_by_user_name: str
    message: GetPinnedChatMessageResponseDataMessage | None
    starts_at: str
    ends_at: str | None
    updated_at: str


class GetPinnedChatMessageResponse(msgspec.Struct, kw_only=True):
    data: list[GetPinnedChatMessageResponseData]


class PinChatMessageResponse(msgspec.Struct, kw_only=True):
    pass


class UpdatePinnedChatMessageResponse(msgspec.Struct, kw_only=True):
    pass


class UnpinChatMessageResponse(msgspec.Struct, kw_only=True):
    pass


class GetChatSettingsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    emote_mode: bool
    follower_mode: bool
    follower_mode_duration: int | None
    moderator_id: str | None = None
    non_moderator_chat_delay: bool | None = None
    non_moderator_chat_delay_duration: int | None = None
    slow_mode: bool
    slow_mode_wait_time: int | None
    subscriber_mode: bool
    unique_chat_mode: bool


class GetChatSettingsResponse(msgspec.Struct, kw_only=True):
    data: list[GetChatSettingsResponseData]


class UpdateChatSettingsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    emote_mode: bool
    follower_mode: bool
    follower_mode_duration: int | None
    moderator_id: str
    non_moderator_chat_delay: bool
    non_moderator_chat_delay_duration: int | None
    slow_mode: bool
    slow_mode_wait_time: int | None
    subscriber_mode: bool
    unique_chat_mode: bool


class UpdateChatSettingsResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateChatSettingsResponseData]


class SendAShoutoutResponse(msgspec.Struct, kw_only=True):
    pass


class GetSharedChatSessionResponseDataParticipants(msgspec.Struct, kw_only=True):
    broadcaster_id: str


class GetSharedChatSessionResponseData(msgspec.Struct, kw_only=True):
    session_id: str
    host_broadcaster_id: str
    participants: list[GetSharedChatSessionResponseDataParticipants]
    created_at: str
    updated_at: str


class GetSharedChatSessionResponse(msgspec.Struct, kw_only=True):
    data: list[GetSharedChatSessionResponseData]
