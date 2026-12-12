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
    "BlockUserResponse",
    "GetAuthorizationByUserResponse",
    "GetAuthorizationByUserResponseData",
    "GetUserActiveExtensionsResponse",
    "GetUserActiveExtensionsResponseData",
    "GetUserActiveExtensionsResponseDataComponent",
    "GetUserActiveExtensionsResponseDataOverlay",
    "GetUserActiveExtensionsResponseDataPanel",
    "GetUserBlockListResponse",
    "GetUserBlockListResponseData",
    "GetUserBlockListResponsePagination",
    "GetUserExtensionsResponse",
    "GetUserExtensionsResponseData",
    "GetUsersResponse",
    "GetUsersResponseData",
    "UnblockUserResponse",
    "UpdateUserExtensionsResponse",
    "UpdateUserExtensionsResponseData",
    "UpdateUserExtensionsResponseDataComponent",
    "UpdateUserExtensionsResponseDataOverlay",
    "UpdateUserExtensionsResponseDataPanel",
    "UpdateUserResponse",
    "UpdateUserResponseData",
)


class GetAuthorizationByUserResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    user_name: str
    user_login: str
    scopes: list[str]
    has_authorized: bool


class GetAuthorizationByUserResponse(msgspec.Struct, kw_only=True):
    data: list[GetAuthorizationByUserResponseData]


class GetUsersResponseData(msgspec.Struct, kw_only=True):
    id: str
    login: str
    display_name: str
    type: str
    broadcaster_type: str
    description: str
    profile_image_url: str
    offline_image_url: str
    view_count: int
    email: str | None = None
    created_at: str


class GetUsersResponse(msgspec.Struct, kw_only=True):
    data: list[GetUsersResponseData]


class UpdateUserResponseData(msgspec.Struct, kw_only=True):
    id: str
    login: str
    display_name: str
    type: str
    broadcaster_type: str
    description: str
    profile_image_url: str
    offline_image_url: str
    view_count: int
    email: str | None = None
    created_at: str


class UpdateUserResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateUserResponseData]


class GetUserBlockListResponseData(msgspec.Struct, kw_only=True):
    user_id: str
    user_login: str
    display_name: str


class GetUserBlockListResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetUserBlockListResponse(msgspec.Struct, kw_only=True):
    data: list[GetUserBlockListResponseData]
    pagination: GetUserBlockListResponsePagination


class BlockUserResponse(msgspec.Struct, kw_only=True):
    pass


class UnblockUserResponse(msgspec.Struct, kw_only=True):
    pass


class GetUserActiveExtensionsResponseDataPanel(msgspec.Struct, kw_only=True):
    active: bool
    id: str | None = None
    version: str | None = None
    name: str | None = None


class GetUserActiveExtensionsResponseDataOverlay(msgspec.Struct, kw_only=True):
    active: bool
    id: str | None = None
    version: str | None = None
    name: str | None = None


class GetUserActiveExtensionsResponseDataComponent(msgspec.Struct, kw_only=True):
    active: bool
    id: str | None = None
    version: str | None = None
    name: str | None = None
    x: int | None = None
    y: int | None = None


class GetUserActiveExtensionsResponseData(msgspec.Struct, kw_only=True):
    panel: dict[str, GetUserActiveExtensionsResponseDataPanel]
    overlay: dict[str, GetUserActiveExtensionsResponseDataOverlay]
    component: dict[str, GetUserActiveExtensionsResponseDataComponent]


class GetUserActiveExtensionsResponse(msgspec.Struct, kw_only=True):
    data: GetUserActiveExtensionsResponseData


class UpdateUserExtensionsResponseDataPanel(msgspec.Struct, kw_only=True):
    active: bool
    id: str | None = None
    version: str | None = None
    name: str | None = None


class UpdateUserExtensionsResponseDataOverlay(msgspec.Struct, kw_only=True):
    active: bool
    id: str | None = None
    version: str | None = None
    name: str | None = None


class UpdateUserExtensionsResponseDataComponent(msgspec.Struct, kw_only=True):
    active: bool
    id: str | None = None
    version: str | None = None
    name: str | None = None
    x: int | None = None
    y: int | None = None


class UpdateUserExtensionsResponseData(msgspec.Struct, kw_only=True):
    panel: dict[str, UpdateUserExtensionsResponseDataPanel]
    overlay: dict[str, UpdateUserExtensionsResponseDataOverlay]
    component: dict[str, UpdateUserExtensionsResponseDataComponent]


class UpdateUserExtensionsResponse(msgspec.Struct, kw_only=True):
    data: UpdateUserExtensionsResponseData


class GetUserExtensionsResponseData(msgspec.Struct, kw_only=True):
    id: str
    version: str
    name: str
    can_activate: bool
    type: list[str]


class GetUserExtensionsResponse(msgspec.Struct, kw_only=True):
    data: list[GetUserExtensionsResponseData]
