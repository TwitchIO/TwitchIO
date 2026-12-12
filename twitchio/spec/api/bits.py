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
    "CreateCustomPowerUpResponse",
    "CreateCustomPowerUpResponseData",
    "CreateCustomPowerUpResponseDataDefaultImage",
    "CreateCustomPowerUpResponseDataGlobalCooldownSetting",
    "CreateCustomPowerUpResponseDataImage",
    "CreateCustomPowerUpResponseDataMaxPerStreamSetting",
    "CreateCustomPowerUpResponseDataMaxPerUserPerStreamSetting",
    "DeleteCustomPowerUpResponse",
    "GetBitsLeaderboardResponse",
    "GetBitsLeaderboardResponseData",
    "GetBitsLeaderboardResponseDateRange",
    "GetCheermotesResponse",
    "GetCheermotesResponseData",
    "GetCheermotesResponseDataTiers",
    "GetCheermotesResponseDataTiersImages",
    "GetCheermotesResponseDataTiersImagesDark",
    "GetCheermotesResponseDataTiersImagesDarkAnimated",
    "GetCheermotesResponseDataTiersImagesDarkStatic",
    "GetCheermotesResponseDataTiersImagesLight",
    "GetCheermotesResponseDataTiersImagesLightAnimated",
    "GetCheermotesResponseDataTiersImagesLightStatic",
    "GetCustomPowerUpResponse",
    "GetCustomPowerUpResponseData",
    "GetCustomPowerUpResponseDataDefaultImage",
    "GetCustomPowerUpResponseDataGlobalCooldownSetting",
    "GetCustomPowerUpResponseDataImage",
    "GetCustomPowerUpResponseDataMaxPerStreamSetting",
    "GetCustomPowerUpResponseDataMaxPerUserPerStreamSetting",
    "GetExtensionTransactionsResponse",
    "GetExtensionTransactionsResponseData",
    "GetExtensionTransactionsResponseDataProductData",
    "GetExtensionTransactionsResponseDataProductDataCost",
    "GetExtensionTransactionsResponsePagination",
    "UpdateCustomPowerUpResponse",
    "UpdateCustomPowerUpResponseData",
    "UpdateCustomPowerUpResponseDataDefaultImage",
    "UpdateCustomPowerUpResponseDataGlobalCooldownSetting",
    "UpdateCustomPowerUpResponseDataImage",
    "UpdateCustomPowerUpResponseDataMaxPerStreamSetting",
    "UpdateCustomPowerUpResponseDataMaxPerUserPerStreamSetting",
)


class GetCheermotesResponseDataTiersImagesDarkAnimated(msgspec.Struct, kw_only=True):
    x1: str = msgspec.field(name="1")
    x1_5: str = msgspec.field(name="1.5")
    x2: str = msgspec.field(name="2")
    x3: str = msgspec.field(name="3")
    x4: str = msgspec.field(name="4")


class GetCheermotesResponseDataTiersImagesDarkStatic(msgspec.Struct, kw_only=True):
    x1: str = msgspec.field(name="1")
    x1_5: str = msgspec.field(name="1.5")
    x2: str = msgspec.field(name="2")
    x3: str = msgspec.field(name="3")
    x4: str = msgspec.field(name="4")


class GetCheermotesResponseDataTiersImagesDark(msgspec.Struct, kw_only=True):
    animated: GetCheermotesResponseDataTiersImagesDarkAnimated
    static: GetCheermotesResponseDataTiersImagesDarkStatic


class GetCheermotesResponseDataTiersImagesLightAnimated(msgspec.Struct, kw_only=True):
    x1: str = msgspec.field(name="1")
    x1_5: str = msgspec.field(name="1.5")
    x2: str = msgspec.field(name="2")
    x3: str = msgspec.field(name="3")
    x4: str = msgspec.field(name="4")


class GetCheermotesResponseDataTiersImagesLightStatic(msgspec.Struct, kw_only=True):
    x1: str = msgspec.field(name="1")
    x1_5: str = msgspec.field(name="1.5")
    x2: str = msgspec.field(name="2")
    x3: str = msgspec.field(name="3")
    x4: str = msgspec.field(name="4")


class GetCheermotesResponseDataTiersImagesLight(msgspec.Struct, kw_only=True):
    animated: GetCheermotesResponseDataTiersImagesLightAnimated
    static: GetCheermotesResponseDataTiersImagesLightStatic


class GetCheermotesResponseDataTiersImages(msgspec.Struct, kw_only=True):
    dark: GetCheermotesResponseDataTiersImagesDark
    light: GetCheermotesResponseDataTiersImagesLight


class GetCheermotesResponseDataTiers(msgspec.Struct, kw_only=True):
    min_bits: int
    id: str
    color: str
    images: GetCheermotesResponseDataTiersImages
    can_cheer: bool
    show_in_bits_card: bool


class GetCheermotesResponseData(msgspec.Struct, kw_only=True):
    prefix: str
    tiers: list[GetCheermotesResponseDataTiers]
    type: str
    order: int
    last_updated: str
    is_charitable: bool


class GetCheermotesResponse(msgspec.Struct, kw_only=True):
    data: list[GetCheermotesResponseData]


class GetCustomPowerUpResponseDataImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class GetCustomPowerUpResponseDataDefaultImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class GetCustomPowerUpResponseDataMaxPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_stream: int


class GetCustomPowerUpResponseDataMaxPerUserPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_user_per_stream: int


class GetCustomPowerUpResponseDataGlobalCooldownSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    global_cooldown_seconds: int


class GetCustomPowerUpResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    title: str
    prompt: str
    bits: int
    image: GetCustomPowerUpResponseDataImage | None
    default_image: GetCustomPowerUpResponseDataDefaultImage
    background_color: str
    is_enabled: bool
    is_user_input_required: bool
    max_per_stream_setting: GetCustomPowerUpResponseDataMaxPerStreamSetting
    max_per_user_per_stream_setting: GetCustomPowerUpResponseDataMaxPerUserPerStreamSetting
    global_cooldown_setting: GetCustomPowerUpResponseDataGlobalCooldownSetting
    is_paused: bool
    is_in_stock: bool
    redemptions_redeemed_current_stream: int | None
    cooldown_expires_at: str | None


class GetCustomPowerUpResponse(msgspec.Struct, kw_only=True):
    data: list[GetCustomPowerUpResponseData]


class CreateCustomPowerUpResponseDataImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class CreateCustomPowerUpResponseDataDefaultImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class CreateCustomPowerUpResponseDataMaxPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_stream: int


class CreateCustomPowerUpResponseDataMaxPerUserPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_user_per_stream: int


class CreateCustomPowerUpResponseDataGlobalCooldownSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    global_cooldown_seconds: int


class CreateCustomPowerUpResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    title: str
    prompt: str
    bits: int
    image: CreateCustomPowerUpResponseDataImage | None
    default_image: CreateCustomPowerUpResponseDataDefaultImage
    background_color: str
    is_enabled: bool
    is_user_input_required: bool
    max_per_stream_setting: CreateCustomPowerUpResponseDataMaxPerStreamSetting
    max_per_user_per_stream_setting: CreateCustomPowerUpResponseDataMaxPerUserPerStreamSetting
    global_cooldown_setting: CreateCustomPowerUpResponseDataGlobalCooldownSetting
    is_paused: bool
    is_in_stock: bool
    redemptions_redeemed_current_stream: int | None
    cooldown_expires_at: str | None


class CreateCustomPowerUpResponse(msgspec.Struct, kw_only=True):
    data: list[CreateCustomPowerUpResponseData]


class UpdateCustomPowerUpResponseDataImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class UpdateCustomPowerUpResponseDataDefaultImage(msgspec.Struct, kw_only=True):
    url_1x: str
    url_2x: str
    url_4x: str


class UpdateCustomPowerUpResponseDataMaxPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_stream: int


class UpdateCustomPowerUpResponseDataMaxPerUserPerStreamSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    max_per_user_per_stream: int


class UpdateCustomPowerUpResponseDataGlobalCooldownSetting(msgspec.Struct, kw_only=True):
    is_enabled: bool
    global_cooldown_seconds: int


class UpdateCustomPowerUpResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    id: str
    title: str
    prompt: str
    bits: int
    image: UpdateCustomPowerUpResponseDataImage | None
    default_image: UpdateCustomPowerUpResponseDataDefaultImage
    background_color: str
    is_enabled: bool
    is_user_input_required: bool
    max_per_stream_setting: UpdateCustomPowerUpResponseDataMaxPerStreamSetting
    max_per_user_per_stream_setting: UpdateCustomPowerUpResponseDataMaxPerUserPerStreamSetting
    global_cooldown_setting: UpdateCustomPowerUpResponseDataGlobalCooldownSetting
    is_paused: bool
    is_in_stock: bool
    redemptions_redeemed_current_stream: int | None
    cooldown_expires_at: str | None


class UpdateCustomPowerUpResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateCustomPowerUpResponseData]


class DeleteCustomPowerUpResponse(msgspec.Struct, kw_only=True):
    pass


class GetBitsLeaderboardResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    user_name: str
    rank: int
    score: int


class GetBitsLeaderboardResponseDateRange(msgspec.Struct, kw_only=True):
    started_at: str
    ended_at: str


class GetBitsLeaderboardResponse(msgspec.Struct, kw_only=True):
    data: list[GetBitsLeaderboardResponseData]
    date_range: GetBitsLeaderboardResponseDateRange
    total: int


class GetExtensionTransactionsResponseDataProductDataCost(msgspec.Struct, kw_only=True):
    amount: int
    type: str


class GetExtensionTransactionsResponseDataProductData(msgspec.Struct, kw_only=True):
    sku: str
    domain: str
    cost: GetExtensionTransactionsResponseDataProductDataCost
    inDevelopment: bool
    displayName: str
    expiration: str
    broadcast: bool


class GetExtensionTransactionsResponseData(msgspec.Struct, kw_only=True):
    id: str
    timestamp: str
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    user_id: str
    user_login: str
    user_name: str
    product_type: str
    product_data: GetExtensionTransactionsResponseDataProductData


class GetExtensionTransactionsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetExtensionTransactionsResponse(msgspec.Struct, kw_only=True):
    data: list[GetExtensionTransactionsResponseData]
    pagination: GetExtensionTransactionsResponsePagination | None = None
