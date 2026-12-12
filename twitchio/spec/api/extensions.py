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
    "CreateExtensionSecretResponse",
    "CreateExtensionSecretResponseData",
    "CreateExtensionSecretResponseDataSecrets",
    "GetExtensionBitsProductsResponse",
    "GetExtensionBitsProductsResponseData",
    "GetExtensionBitsProductsResponseDataCost",
    "GetExtensionConfigurationSegmentResponse",
    "GetExtensionConfigurationSegmentResponseData",
    "GetExtensionLiveChannelsResponse",
    "GetExtensionLiveChannelsResponseData",
    "GetExtensionSecretsResponse",
    "GetExtensionSecretsResponseData",
    "GetExtensionSecretsResponseDataSecrets",
    "GetExtensionsResponse",
    "GetExtensionsResponseData",
    "GetExtensionsResponseDataViews",
    "GetExtensionsResponseDataViewsComponent",
    "GetExtensionsResponseDataViewsConfig",
    "GetExtensionsResponseDataViewsLiveConfig",
    "GetExtensionsResponseDataViewsMobile",
    "GetExtensionsResponseDataViewsPanel",
    "GetExtensionsResponseDataViewsVideoOverlay",
    "GetReleasedExtensionsResponse",
    "GetReleasedExtensionsResponseData",
    "GetReleasedExtensionsResponseDataViews",
    "GetReleasedExtensionsResponseDataViewsComponent",
    "GetReleasedExtensionsResponseDataViewsConfig",
    "GetReleasedExtensionsResponseDataViewsLiveConfig",
    "GetReleasedExtensionsResponseDataViewsMobile",
    "GetReleasedExtensionsResponseDataViewsPanel",
    "GetReleasedExtensionsResponseDataViewsVideoOverlay",
    "SendExtensionChatMessageResponse",
    "SendExtensionPubSubMessageResponse",
    "SetExtensionConfigurationSegmentResponse",
    "SetExtensionRequiredConfigurationResponse",
    "UpdateExtensionBitsProductResponse",
    "UpdateExtensionBitsProductResponseData",
    "UpdateExtensionBitsProductResponseDataCost",
)


class GetExtensionBitsProductsResponseDataCost(msgspec.Struct, kw_only=True):
    amount: int
    type: str


class GetExtensionBitsProductsResponseData(msgspec.Struct, kw_only=True):
    sku: str
    cost: GetExtensionBitsProductsResponseDataCost | None
    in_development: bool
    display_name: str
    expiration: str | None
    is_broadcast: bool


class GetExtensionBitsProductsResponse(msgspec.Struct, kw_only=True):
    data: list[GetExtensionBitsProductsResponseData]


class UpdateExtensionBitsProductResponseDataCost(msgspec.Struct, kw_only=True):
    amount: int
    type: str


class UpdateExtensionBitsProductResponseData(msgspec.Struct, kw_only=True):
    sku: str
    cost: UpdateExtensionBitsProductResponseDataCost
    in_development: bool
    display_name: str
    expiration: str | None
    is_broadcast: bool


class UpdateExtensionBitsProductResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateExtensionBitsProductResponseData]


class GetExtensionsResponseDataViewsMobile(msgspec.Struct, kw_only=True):
    viewer_url: str


class GetExtensionsResponseDataViewsPanel(msgspec.Struct, kw_only=True):
    viewer_url: str
    height: int
    can_link_external_content: bool


class GetExtensionsResponseDataViewsVideoOverlay(msgspec.Struct, kw_only=True):
    viewer_url: str
    can_link_external_content: bool


class GetExtensionsResponseDataViewsComponent(msgspec.Struct, kw_only=True):
    viewer_url: str
    aspect_width: int
    aspect_height: int
    aspect_ratio_x: int
    aspect_ratio_y: int
    autoscale: bool
    scale_pixels: int
    target_height: int
    size: float
    zoom: bool
    zoom_pixels: int
    can_link_external_content: bool


class GetExtensionsResponseDataViewsConfig(msgspec.Struct, kw_only=True):
    viewer_url: str
    can_link_external_content: bool


class GetExtensionsResponseDataViewsLiveConfig(msgspec.Struct, kw_only=True):
    viewer_url: str
    can_link_external_content: bool


class GetExtensionsResponseDataViews(msgspec.Struct, kw_only=True):
    mobile: GetExtensionsResponseDataViewsMobile | None = None
    panel: GetExtensionsResponseDataViewsPanel | None = None
    video_overlay: GetExtensionsResponseDataViewsVideoOverlay | None = None
    component: GetExtensionsResponseDataViewsComponent | None = None
    config: GetExtensionsResponseDataViewsConfig | None = None
    live_config: GetExtensionsResponseDataViewsLiveConfig | None = None


class GetExtensionsResponseData(msgspec.Struct, kw_only=True):
    author_name: str
    bits_enabled: bool
    can_install: bool
    configuration_location: str
    description: str
    eula_tos_url: str
    has_chat_support: bool
    icon_url: str
    icon_urls: dict[str, str]
    id: str
    name: str
    privacy_policy_url: str
    request_identity_link: bool
    screenshot_urls: list[str]
    state: str
    subscriptions_support_level: str
    summary: str
    support_email: str
    version: str
    viewer_summary: str
    views: GetExtensionsResponseDataViews
    allowlisted_config_urls: list[str]
    allowlisted_panel_urls: list[str]


class GetExtensionsResponse(msgspec.Struct, kw_only=True):
    data: list[GetExtensionsResponseData]


class SendExtensionChatMessageResponse(msgspec.Struct, kw_only=True):
    pass


class GetExtensionConfigurationSegmentResponseData(msgspec.Struct, kw_only=True):
    segment: str
    broadcaster_id: str
    content: str
    version: str


class GetExtensionConfigurationSegmentResponse(msgspec.Struct, kw_only=True):
    data: list[GetExtensionConfigurationSegmentResponseData]


class SetExtensionConfigurationSegmentResponse(msgspec.Struct, kw_only=True):
    pass


class GetExtensionSecretsResponseDataSecrets(msgspec.Struct, kw_only=True):
    content: str
    active_at: str
    expires_at: str


class GetExtensionSecretsResponseData(msgspec.Struct, kw_only=True):
    format_version: int
    secrets: list[GetExtensionSecretsResponseDataSecrets]


class GetExtensionSecretsResponse(msgspec.Struct, kw_only=True):
    data: list[GetExtensionSecretsResponseData]


class CreateExtensionSecretResponseDataSecrets(msgspec.Struct, kw_only=True):
    content: str
    active_at: str
    expires_at: str


class CreateExtensionSecretResponseData(msgspec.Struct, kw_only=True):
    format_version: int
    secrets: list[CreateExtensionSecretResponseDataSecrets]


class CreateExtensionSecretResponse(msgspec.Struct, kw_only=True):
    data: list[CreateExtensionSecretResponseData]


class GetExtensionLiveChannelsResponseData(msgspec.Struct, kw_only=True):
    broadcaster_id: str
    broadcaster_name: str
    game_name: str
    game_id: str
    title: str


class GetExtensionLiveChannelsResponse(msgspec.Struct, kw_only=True):
    data: list[GetExtensionLiveChannelsResponseData]
    pagination: str


class SendExtensionPubSubMessageResponse(msgspec.Struct, kw_only=True):
    pass


class GetReleasedExtensionsResponseDataViewsMobile(msgspec.Struct, kw_only=True):
    viewer_url: str


class GetReleasedExtensionsResponseDataViewsPanel(msgspec.Struct, kw_only=True):
    viewer_url: str
    height: int
    can_link_external_content: bool


class GetReleasedExtensionsResponseDataViewsVideoOverlay(msgspec.Struct, kw_only=True):
    viewer_url: str
    can_link_external_content: bool


class GetReleasedExtensionsResponseDataViewsComponent(msgspec.Struct, kw_only=True):
    viewer_url: str
    aspect_width: int
    aspect_height: int
    aspect_ratio_x: int
    aspect_ratio_y: int
    autoscale: bool
    scale_pixels: int
    target_height: int
    size: float
    zoom: bool
    zoom_pixels: int
    can_link_external_content: bool


class GetReleasedExtensionsResponseDataViewsConfig(msgspec.Struct, kw_only=True):
    viewer_url: str
    can_link_external_content: bool


class GetReleasedExtensionsResponseDataViewsLiveConfig(msgspec.Struct, kw_only=True):
    viewer_url: str
    can_link_external_content: bool


class GetReleasedExtensionsResponseDataViews(msgspec.Struct, kw_only=True):
    mobile: GetReleasedExtensionsResponseDataViewsMobile | None = None
    panel: GetReleasedExtensionsResponseDataViewsPanel | None = None
    video_overlay: GetReleasedExtensionsResponseDataViewsVideoOverlay | None = None
    component: GetReleasedExtensionsResponseDataViewsComponent | None = None
    config: GetReleasedExtensionsResponseDataViewsConfig | None = None
    live_config: GetReleasedExtensionsResponseDataViewsLiveConfig | None = None


class GetReleasedExtensionsResponseData(msgspec.Struct, kw_only=True):
    author_name: str
    bits_enabled: bool
    can_install: bool
    configuration_location: str
    description: str
    eula_tos_url: str
    has_chat_support: bool
    icon_url: str
    icon_urls: dict[str, str]
    id: str
    name: str
    privacy_policy_url: str
    request_identity_link: bool
    screenshot_urls: list[str]
    state: str
    subscriptions_support_level: str
    summary: str
    support_email: str
    version: str
    viewer_summary: str
    views: GetReleasedExtensionsResponseDataViews
    allowlisted_config_urls: list[str]
    allowlisted_panel_urls: list[str]


class GetReleasedExtensionsResponse(msgspec.Struct, kw_only=True):
    data: list[GetReleasedExtensionsResponseData]


class SetExtensionRequiredConfigurationResponse(msgspec.Struct, kw_only=True):
    pass
