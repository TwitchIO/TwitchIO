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
    "GetCharityCampaignDonationsResponse",
    "GetCharityCampaignDonationsResponseData",
    "GetCharityCampaignDonationsResponseDataAmount",
    "GetCharityCampaignDonationsResponsePagination",
    "GetCharityCampaignResponse",
    "GetCharityCampaignResponseData",
    "GetCharityCampaignResponseDataCurrentAmount",
    "GetCharityCampaignResponseDataTargetAmount",
)


class GetCharityCampaignResponseDataCurrentAmount(msgspec.Struct, kw_only=True):
    value: int
    decimal_places: int
    currency: str


class GetCharityCampaignResponseDataTargetAmount(msgspec.Struct, kw_only=True):
    value: int
    decimal_places: int
    currency: str


class GetCharityCampaignResponseData(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_id: str
    broadcaster_login: str
    broadcaster_name: str
    charity_name: str
    charity_description: str
    charity_logo: str
    charity_website: str
    current_amount: GetCharityCampaignResponseDataCurrentAmount
    target_amount: GetCharityCampaignResponseDataTargetAmount


class GetCharityCampaignResponse(msgspec.Struct, kw_only=True):
    data: list[GetCharityCampaignResponseData]


class GetCharityCampaignDonationsResponseDataAmount(msgspec.Struct, kw_only=True):
    value: int
    decimal_places: int
    currency: str


class GetCharityCampaignDonationsResponseData(msgspec.Struct, kw_only=True):
    id: str
    campaign_id: str
    user_id: str
    user_login: str
    user_name: str
    amount: GetCharityCampaignDonationsResponseDataAmount


class GetCharityCampaignDonationsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetCharityCampaignDonationsResponse(msgspec.Struct, kw_only=True):
    data: list[GetCharityCampaignDonationsResponseData]
    pagination: GetCharityCampaignDonationsResponsePagination
