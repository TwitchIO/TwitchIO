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
    "AssignGuestStarSlotResponse",
    "CreateGuestStarSessionResponse",
    "CreateGuestStarSessionResponseData",
    "CreateGuestStarSessionResponseDataGuests",
    "CreateGuestStarSessionResponseDataGuestsAudio",
    "CreateGuestStarSessionResponseDataGuestsVideo",
    "DeleteGuestStarInviteResponse",
    "DeleteGuestStarSlotResponse",
    "EndGuestStarSessionResponse",
    "EndGuestStarSessionResponseData",
    "EndGuestStarSessionResponseDataGuests",
    "EndGuestStarSessionResponseDataGuestsAudio",
    "EndGuestStarSessionResponseDataGuestsVideo",
    "GetChannelGuestStarSettingsResponse",
    "GetChannelGuestStarSettingsResponseData",
    "GetGuestStarInvitesResponse",
    "GetGuestStarInvitesResponseData",
    "GetGuestStarSessionResponse",
    "GetGuestStarSessionResponseData",
    "GetGuestStarSessionResponseDataGuests",
    "GetGuestStarSessionResponseDataGuestsAudio",
    "GetGuestStarSessionResponseDataGuestsVideo",
    "SendGuestStarInviteResponse",
    "UpdateChannelGuestStarSettingsResponse",
    "UpdateGuestStarSlotResponse",
    "UpdateGuestStarSlotSettingsResponse",
)


class GetChannelGuestStarSettingsResponseData(msgspec.Struct, kw_only=True):
    is_moderator_send_live_enabled: bool
    slot_count: int
    is_browser_source_audio_enabled: bool
    group_layout: str
    browser_source_token: str | None


class GetChannelGuestStarSettingsResponse(msgspec.Struct, kw_only=True):
    data: list[GetChannelGuestStarSettingsResponseData]


class UpdateChannelGuestStarSettingsResponse(msgspec.Struct, kw_only=True):
    pass


class GetGuestStarInvitesResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    invited_at: str
    status: str
    is_video_enabled: bool
    is_audio_enabled: bool
    is_video_available: bool
    is_audio_available: bool


class GetGuestStarInvitesResponse(msgspec.Struct, kw_only=True):
    data: list[GetGuestStarInvitesResponseData]


class SendGuestStarInviteResponse(msgspec.Struct, kw_only=True):
    pass


class DeleteGuestStarInviteResponse(msgspec.Struct, kw_only=True):
    pass


class GetGuestStarSessionResponseDataGuestsAudio(msgspec.Struct, kw_only=True):
    is_host_enabled: bool
    is_guest_enabled: bool
    is_available: bool


class GetGuestStarSessionResponseDataGuestsVideo(msgspec.Struct, kw_only=True):
    is_host_enabled: bool
    is_guest_enabled: bool
    is_available: bool


class GetGuestStarSessionResponseDataGuests(msgspec.Struct, kw_only=True):
    slot_id: str
    is_live: bool
    user_id: str
    volume: int
    assigned_at: str
    audio: GetGuestStarSessionResponseDataGuestsAudio
    video: GetGuestStarSessionResponseDataGuestsVideo


class GetGuestStarSessionResponseData(msgspec.Struct, kw_only=True):
    id: str
    guests: list[GetGuestStarSessionResponseDataGuests]


class GetGuestStarSessionResponse(msgspec.Struct, kw_only=True):
    data: list[GetGuestStarSessionResponseData]


class CreateGuestStarSessionResponseDataGuestsAudio(msgspec.Struct, kw_only=True):
    is_host_enabled: bool
    is_guest_enabled: bool
    is_available: bool


class CreateGuestStarSessionResponseDataGuestsVideo(msgspec.Struct, kw_only=True):
    is_host_enabled: bool
    is_guest_enabled: bool
    is_available: bool


class CreateGuestStarSessionResponseDataGuests(msgspec.Struct, kw_only=True):
    slot_id: str
    is_live: bool
    user_id: str
    volume: int
    assigned_at: str
    audio: CreateGuestStarSessionResponseDataGuestsAudio
    video: CreateGuestStarSessionResponseDataGuestsVideo


class CreateGuestStarSessionResponseData(msgspec.Struct, kw_only=True):
    id: str
    guests: list[CreateGuestStarSessionResponseDataGuests]


class CreateGuestStarSessionResponse(msgspec.Struct, kw_only=True):
    data: list[CreateGuestStarSessionResponseData]


class EndGuestStarSessionResponseDataGuestsAudio(msgspec.Struct, kw_only=True):
    is_host_enabled: bool
    is_guest_enabled: bool
    is_available: bool


class EndGuestStarSessionResponseDataGuestsVideo(msgspec.Struct, kw_only=True):
    is_host_enabled: bool
    is_guest_enabled: bool
    is_available: bool


class EndGuestStarSessionResponseDataGuests(msgspec.Struct, kw_only=True):
    slot_id: str
    is_live: bool
    user_id: str
    volume: int
    assigned_at: str
    audio: EndGuestStarSessionResponseDataGuestsAudio
    video: EndGuestStarSessionResponseDataGuestsVideo


class EndGuestStarSessionResponseData(msgspec.Struct, kw_only=True):
    id: str
    guests: list[EndGuestStarSessionResponseDataGuests]


class EndGuestStarSessionResponse(msgspec.Struct, kw_only=True):
    data: list[EndGuestStarSessionResponseData]


class AssignGuestStarSlotResponse(msgspec.Struct, kw_only=True):
    pass


class UpdateGuestStarSlotResponse(msgspec.Struct, kw_only=True):
    pass


class DeleteGuestStarSlotResponse(msgspec.Struct, kw_only=True):
    pass


class UpdateGuestStarSlotSettingsResponse(msgspec.Struct, kw_only=True):
    pass
