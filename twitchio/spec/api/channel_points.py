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
    "CreateCustomRewardsResponse",
    "CreateCustomRewardsResponseData",
    "CreateCustomRewardsResponseDataDefaultImage",
    "CreateCustomRewardsResponseDataGlobalCooldownSetting",
    "CreateCustomRewardsResponseDataImage",
    "CreateCustomRewardsResponseDataMaxPerStreamSetting",
    "CreateCustomRewardsResponseDataMaxPerUserPerStreamSetting",
    "DeleteCustomRewardResponse",
    "GetCustomRewardRedemptionResponse",
    "GetCustomRewardRedemptionResponseData",
    "GetCustomRewardRedemptionResponseDataReward",
    "GetCustomRewardRedemptionResponsePagination",
    "GetCustomRewardResponse",
    "GetCustomRewardResponseData",
    "GetCustomRewardResponseDataDefaultImage",
    "GetCustomRewardResponseDataGlobalCooldownSetting",
    "GetCustomRewardResponseDataImage",
    "GetCustomRewardResponseDataMaxPerStreamSetting",
    "GetCustomRewardResponseDataMaxPerUserPerStreamSetting",
    "UpdateCustomRewardResponse",
    "UpdateCustomRewardResponseData",
    "UpdateCustomRewardResponseDataDefaultImage",
    "UpdateCustomRewardResponseDataGlobalCooldownSetting",
    "UpdateCustomRewardResponseDataImage",
    "UpdateCustomRewardResponseDataMaxPerStreamSetting",
    "UpdateCustomRewardResponseDataMaxPerUserPerStreamSetting",
    "UpdateRedemptionStatusResponse",
    "UpdateRedemptionStatusResponseData",
    "UpdateRedemptionStatusResponseDataReward",
)


class GetCustomRewardResponseDataImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class GetCustomRewardResponseDataDefaultImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class GetCustomRewardResponseDataMaxPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_stream: int


class GetCustomRewardResponseDataMaxPerUserPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_user_per_stream: int


class GetCustomRewardResponseDataGlobalCooldownSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    global_cooldown_seconds: int


class GetCustomRewardResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    title: str
    prompt: str
    cost: int
    image: GetCustomRewardResponseDataImage | None
    default_image: GetCustomRewardResponseDataDefaultImage
    background_color: str
    is_enabled: bool
    is_user_input_required: bool
    max_per_stream_setting: GetCustomRewardResponseDataMaxPerStreamSetting
    max_per_user_per_stream_setting: GetCustomRewardResponseDataMaxPerUserPerStreamSetting
    global_cooldown_setting: GetCustomRewardResponseDataGlobalCooldownSetting
    is_paused: bool
    is_in_stock: bool
    should_redemptions_skip_request_queue: bool
    redemptions_redeemed_current_stream: int | None
    cooldown_expires_at: str | None


class GetCustomRewardResponse(msgspec.Struct, kw_only=True):
    data: list[GetCustomRewardResponseData]


class CreateCustomRewardsResponseDataImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class CreateCustomRewardsResponseDataDefaultImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class CreateCustomRewardsResponseDataMaxPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_stream: int


class CreateCustomRewardsResponseDataMaxPerUserPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_user_per_stream: int


class CreateCustomRewardsResponseDataGlobalCooldownSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    global_cooldown_seconds: int


class CreateCustomRewardsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    title: str
    prompt: str
    cost: int
    image: CreateCustomRewardsResponseDataImage | None
    default_image: CreateCustomRewardsResponseDataDefaultImage
    background_color: str
    is_enabled: bool
    is_user_input_required: bool
    max_per_stream_setting: CreateCustomRewardsResponseDataMaxPerStreamSetting
    max_per_user_per_stream_setting: CreateCustomRewardsResponseDataMaxPerUserPerStreamSetting
    global_cooldown_setting: CreateCustomRewardsResponseDataGlobalCooldownSetting
    is_paused: bool
    is_in_stock: bool
    should_redemptions_skip_request_queue: bool
    redemptions_redeemed_current_stream: int | None
    cooldown_expires_at: str | None


class CreateCustomRewardsResponse(msgspec.Struct, kw_only=True):
    data: list[CreateCustomRewardsResponseData]


class UpdateCustomRewardResponseDataImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class UpdateCustomRewardResponseDataDefaultImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class UpdateCustomRewardResponseDataMaxPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_stream: int


class UpdateCustomRewardResponseDataMaxPerUserPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_user_per_stream: int


class UpdateCustomRewardResponseDataGlobalCooldownSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    global_cooldown_seconds: int


class UpdateCustomRewardResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    title: str
    prompt: str
    cost: int
    image: UpdateCustomRewardResponseDataImage | None
    default_image: UpdateCustomRewardResponseDataDefaultImage
    background_color: str
    is_enabled: bool
    is_user_input_required: bool
    max_per_stream_setting: UpdateCustomRewardResponseDataMaxPerStreamSetting
    max_per_user_per_stream_setting: UpdateCustomRewardResponseDataMaxPerUserPerStreamSetting
    global_cooldown_setting: UpdateCustomRewardResponseDataGlobalCooldownSetting
    is_paused: bool
    is_in_stock: bool
    should_redemptions_skip_request_queue: bool
    redemptions_redeemed_current_stream: int | None
    cooldown_expires_at: str | None


class UpdateCustomRewardResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateCustomRewardResponseData]


class DeleteCustomRewardResponse(msgspec.Struct, kw_only=True):
    pass


class GetCustomRewardRedemptionResponseDataReward(msgspec.Struct, kw_only=True):
    id: str
    title: str
    prompt: str
    cost: int


class GetCustomRewardRedemptionResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    user_login: str
    user_id: str
    user_name: str
    user_input: str
    status: str
    redeemed_at: str
    reward: GetCustomRewardRedemptionResponseDataReward


class GetCustomRewardRedemptionResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetCustomRewardRedemptionResponse(msgspec.Struct, kw_only=True):
    data: list[GetCustomRewardRedemptionResponseData]
    pagination: GetCustomRewardRedemptionResponsePagination | None = None


class UpdateRedemptionStatusResponseDataReward(msgspec.Struct, kw_only=True):
    id: str
    title: str
    prompt: str
    cost: int


class UpdateRedemptionStatusResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    user_id: str
    user_name: str
    user_login: str
    reward: UpdateRedemptionStatusResponseDataReward
    user_input: str
    status: str
    redeemed_at: str


class UpdateRedemptionStatusResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateRedemptionStatusResponseData]
