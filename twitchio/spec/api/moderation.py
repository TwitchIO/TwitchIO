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
    "AddBlockedTermResponse",
    "AddBlockedTermResponseData",
    "AddChannelModeratorResponse",
    "AddChannelVIPResponse",
    "AddSuspiciousStatusToChatUserResponse",
    "AddSuspiciousStatusToChatUserResponseData",
    "BanUserResponse",
    "BanUserResponseData",
    "CheckAutoModStatusResponse",
    "CheckAutoModStatusResponseData",
    "DeleteChatMessagesResponse",
    "GetAutoModSettingsResponse",
    "GetAutoModSettingsResponseData",
    "GetBannedUsersResponse",
    "GetBannedUsersResponseData",
    "GetBannedUsersResponsePagination",
    "GetBlockedTermsResponse",
    "GetBlockedTermsResponseData",
    "GetBlockedTermsResponsePagination",
    "GetModeratedChannelsResponse",
    "GetModeratedChannelsResponseData",
    "GetModeratedChannelsResponsePagination",
    "GetModeratorsResponse",
    "GetModeratorsResponseData",
    "GetModeratorsResponsePagination",
    "GetShieldModeStatusResponse",
    "GetShieldModeStatusResponseData",
    "GetUnbanRequestsResponse",
    "GetUnbanRequestsResponseData",
    "GetUnbanRequestsResponsePagination",
    "GetVIPsResponse",
    "GetVIPsResponseData",
    "GetVIPsResponsePagination",
    "ManageHeldAutoModMessagesResponse",
    "RemoveBlockedTermResponse",
    "RemoveChannelModeratorResponse",
    "RemoveChannelVIPResponse",
    "RemoveSuspiciousStatusFromChatUserResponse",
    "RemoveSuspiciousStatusFromChatUserResponseData",
    "ResolveUnbanRequestsResponse",
    "ResolveUnbanRequestsResponseData",
    "UnbanUserResponse",
    "UpdateAutoModSettingsResponse",
    "UpdateAutoModSettingsResponseData",
    "UpdateShieldModeStatusResponse",
    "UpdateShieldModeStatusResponseData",
    "WarnChatUserResponse",
    "WarnChatUserResponseData",
)


class GetVIPsResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    user_name: str
    user_login: str


class GetVIPsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetVIPsResponse(msgspec.Struct, kw_only=True):
    data: list[GetVIPsResponseData]
    pagination: GetVIPsResponsePagination


class AddChannelVIPResponse(msgspec.Struct, kw_only=True):
    pass


class RemoveChannelVIPResponse(msgspec.Struct, kw_only=True):
    pass


class ManageHeldAutoModMessagesResponse(msgspec.Struct, kw_only=True):
    pass


class GetAutoModSettingsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    moderator_id: str
    overall_level: int | None
    disability: int
    aggression: int
    sexuality_sex_or_gender: int
    misogyny: int
    bullying: int
    swearing: int
    race_ethnicity_or_religion: int
    sex_based_terms: int


class GetAutoModSettingsResponse(msgspec.Struct, kw_only=True):
    data: list[GetAutoModSettingsResponseData]


class UpdateAutoModSettingsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    moderator_id: str
    overall_level: int | None
    disability: int
    aggression: int
    sexuality_sex_or_gender: int
    misogyny: int
    bullying: int
    swearing: int
    race_ethnicity_or_religion: int
    sex_based_terms: int


class UpdateAutoModSettingsResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateAutoModSettingsResponseData]


class GetBannedUsersResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    expires_at: str
    created_at: str
    reason: str
    moderator_id: str
    moderator_login: str
    moderator_name: str


class GetBannedUsersResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetBannedUsersResponse(msgspec.Struct, kw_only=True):
    data: list[GetBannedUsersResponseData]
    pagination: GetBannedUsersResponsePagination


class BanUserResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    moderator_id: str
    user_id: str
    created_at: str
    end_time: str | None


class BanUserResponse(msgspec.Struct, kw_only=True):
    data: list[BanUserResponseData]


class UnbanUserResponse(msgspec.Struct, kw_only=True):
    pass


class GetBlockedTermsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    moderator_id: str
    id: str
    text: str
    created_at: str
    updated_at: str
    expires_at: str | None


class GetBlockedTermsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetBlockedTermsResponse(msgspec.Struct, kw_only=True):
    data: list[GetBlockedTermsResponseData]
    pagination: GetBlockedTermsResponsePagination


class AddBlockedTermResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    moderator_id: str
    id: str
    text: str
    created_at: str
    updated_at: str
    expires_at: str | None


class AddBlockedTermResponse(msgspec.Struct, kw_only=True):
    data: list[AddBlockedTermResponseData]


class RemoveBlockedTermResponse(msgspec.Struct, kw_only=True):
    pass


class GetModeratedChannelsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str


class GetModeratedChannelsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetModeratedChannelsResponse(msgspec.Struct, kw_only=True):
    data: list[GetModeratedChannelsResponseData]
    pagination: GetModeratedChannelsResponsePagination


class DeleteChatMessagesResponse(msgspec.Struct, kw_only=True):
    pass


class CheckAutoModStatusResponseData(msgspec.Struct, kw_only=True):
    msg_id: str
    is_permitted: bool


class CheckAutoModStatusResponse(msgspec.Struct, kw_only=True):
    data: list[CheckAutoModStatusResponseData]


class GetModeratorsResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str


class GetModeratorsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetModeratorsResponse(msgspec.Struct, kw_only=True):
    data: list[GetModeratorsResponseData]
    pagination: GetModeratorsResponsePagination


class AddChannelModeratorResponse(msgspec.Struct, kw_only=True):
    pass


class RemoveChannelModeratorResponse(msgspec.Struct, kw_only=True):
    pass


class GetShieldModeStatusResponseData(msgspec.Struct, kw_only=True):
    is_active: bool
    moderator_id: str
    moderator_login: str
    moderator_name: str
    last_activated_at: str


class GetShieldModeStatusResponse(msgspec.Struct, kw_only=True):
    data: list[GetShieldModeStatusResponseData]


class UpdateShieldModeStatusResponseData(msgspec.Struct, kw_only=True):
    is_active: bool
    moderator_id: str
    moderator_login: str
    moderator_name: str
    last_activated_at: str


class UpdateShieldModeStatusResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateShieldModeStatusResponseData]


class AddSuspiciousStatusToChatUserResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    broadcaster_id: str
    moderator_id: str
    updated_at: str
    status: str
    types: list[str]


class AddSuspiciousStatusToChatUserResponse(msgspec.Struct, kw_only=True):
    data: list[AddSuspiciousStatusToChatUserResponseData]


class RemoveSuspiciousStatusFromChatUserResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    broadcaster_id: str
    moderator_id: str
    updated_at: str
    status: str
    types: list[str]


class RemoveSuspiciousStatusFromChatUserResponse(msgspec.Struct, kw_only=True):
    data: list[RemoveSuspiciousStatusFromChatUserResponseData]


class GetUnbanRequestsResponseData(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    moderator_id: str | None
    moderator_login: str | None
    moderator_name: str | None
    user_id: str
    user_login: str
    user_name: str
    text: str
    status: str
    created_at: str
    resolved_at: str | None
    resolution_text: str | None


class GetUnbanRequestsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetUnbanRequestsResponse(msgspec.Struct, kw_only=True):
    data: list[GetUnbanRequestsResponseData]
    pagination: GetUnbanRequestsResponsePagination


class ResolveUnbanRequestsResponseData(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    moderator_id: str | None
    moderator_login: str | None
    moderator_name: str | None
    user_id: str
    user_login: str
    user_name: str
    text: str
    status: str
    created_at: str
    resolved_at: str | None
    resolution_text: str | None


class ResolveUnbanRequestsResponse(msgspec.Struct, kw_only=True):
    data: list[ResolveUnbanRequestsResponseData]


class WarnChatUserResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    user_id: str
    moderator_id: str
    reason: str


class WarnChatUserResponse(msgspec.Struct, kw_only=True):
    data: list[WarnChatUserResponseData]
