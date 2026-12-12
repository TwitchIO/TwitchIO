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
    "AutoModMessageHoldEvent",
    "AutoModMessageHoldEventMessage",
    "AutoModMessageHoldEventMessageFragments",
    "AutoModMessageHoldEventMessageFragmentsCheermote",
    "AutoModMessageHoldEventMessageFragmentsEmote",
    "AutoModMessageHoldV2Event",
    "AutoModMessageHoldV2EventAutomod",
    "AutoModMessageHoldV2EventAutomodBoundaries",
    "AutoModMessageHoldV2EventBlockedTerm",
    "AutoModMessageHoldV2EventBlockedTermTermsFound",
    "AutoModMessageHoldV2EventBlockedTermTermsFoundBoundary",
    "AutoModMessageHoldV2EventMessage",
    "AutoModMessageHoldV2EventMessageFragments",
    "AutoModMessageHoldV2EventMessageFragmentsCheermote",
    "AutoModMessageHoldV2EventMessageFragmentsEmote",
    "AutoModMessageUpdateEvent",
    "AutoModMessageUpdateEventMessage",
    "AutoModMessageUpdateEventMessageFragments",
    "AutoModMessageUpdateEventMessageFragmentsCheermote",
    "AutoModMessageUpdateEventMessageFragmentsEmote",
    "AutoModMessageUpdateV2Event",
    "AutoModMessageUpdateV2EventAutomod",
    "AutoModMessageUpdateV2EventAutomodBoundaries",
    "AutoModMessageUpdateV2EventBlockedTerm",
    "AutoModMessageUpdateV2EventBlockedTermTermsFound",
    "AutoModMessageUpdateV2EventBlockedTermTermsFoundBoundary",
    "AutoModMessageUpdateV2EventMessage",
    "AutoModMessageUpdateV2EventMessageFragments",
    "AutoModMessageUpdateV2EventMessageFragmentsCheermote",
    "AutoModMessageUpdateV2EventMessageFragmentsEmote",
    "AutoModSettingsUpdateEvent",
    "AutoModTermsUpdateEvent",
)


class AutoModMessageHoldEventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str


class AutoModMessageHoldEventMessageFragmentsCheermote(msgspec.Struct, kw_only=True):
    prefix: str
    bits: int
    tier: int


class AutoModMessageHoldEventMessageFragments(msgspec.Struct, kw_only=True):
    type: str
    text: str
    emote: AutoModMessageHoldEventMessageFragmentsEmote | None
    cheermote: AutoModMessageHoldEventMessageFragmentsCheermote | None


class AutoModMessageHoldEventMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[AutoModMessageHoldEventMessageFragments]


class AutoModMessageHoldEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    message_id: str
    message: AutoModMessageHoldEventMessage
    category: str
    level: int
    held_at: str


class AutoModMessageHoldV2EventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str


class AutoModMessageHoldV2EventMessageFragmentsCheermote(msgspec.Struct, kw_only=True):
    prefix: str
    bits: int
    tier: int


class AutoModMessageHoldV2EventMessageFragments(msgspec.Struct, kw_only=True):
    type: str
    text: str
    emote: AutoModMessageHoldV2EventMessageFragmentsEmote | None
    cheermote: AutoModMessageHoldV2EventMessageFragmentsCheermote | None


class AutoModMessageHoldV2EventMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[AutoModMessageHoldV2EventMessageFragments]


class AutoModMessageHoldV2EventAutomodBoundaries(msgspec.Struct, kw_only=True):
    start_pos: int
    end_pos: int


class AutoModMessageHoldV2EventAutomod(msgspec.Struct, kw_only=True):
    category: str
    level: int
    boundaries: list[AutoModMessageHoldV2EventAutomodBoundaries]


class AutoModMessageHoldV2EventBlockedTermTermsFoundBoundary(msgspec.Struct, kw_only=True):
    start_pos: int
    end_pos: int


class AutoModMessageHoldV2EventBlockedTermTermsFound(msgspec.Struct, kw_only=True):
    term_id: str
    boundary: AutoModMessageHoldV2EventBlockedTermTermsFoundBoundary
    owner_broadcaster_user_id: str
    owner_broadcaster_user_login: str
    owner_broadcaster_user_name: str


class AutoModMessageHoldV2EventBlockedTerm(msgspec.Struct, kw_only=True):
    terms_found: list[AutoModMessageHoldV2EventBlockedTermTermsFound]


class AutoModMessageHoldV2Event(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    message_id: str
    message: AutoModMessageHoldV2EventMessage
    held_at: str
    reason: str
    automod: AutoModMessageHoldV2EventAutomod | None
    blocked_term: AutoModMessageHoldV2EventBlockedTerm | None


class AutoModMessageUpdateEventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str


class AutoModMessageUpdateEventMessageFragmentsCheermote(msgspec.Struct, kw_only=True):
    prefix: str
    bits: int
    tier: int


class AutoModMessageUpdateEventMessageFragments(msgspec.Struct, kw_only=True):
    type: str
    text: str
    emote: AutoModMessageUpdateEventMessageFragmentsEmote | None
    cheermote: AutoModMessageUpdateEventMessageFragmentsCheermote | None


class AutoModMessageUpdateEventMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[AutoModMessageUpdateEventMessageFragments]


class AutoModMessageUpdateEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    moderator_user_id: str
    moderator_user_name: str
    moderator_user_login: str
    message_id: str
    message: AutoModMessageUpdateEventMessage
    category: str
    level: int
    status: str
    held_at: str


class AutoModMessageUpdateV2EventMessageFragmentsEmote(msgspec.Struct, kw_only=True):
    id: str
    emote_set_id: str


class AutoModMessageUpdateV2EventMessageFragmentsCheermote(msgspec.Struct, kw_only=True):
    prefix: str
    bits: int
    tier: int


class AutoModMessageUpdateV2EventMessageFragments(msgspec.Struct, kw_only=True):
    text: str
    type: str
    emote: AutoModMessageUpdateV2EventMessageFragmentsEmote | None
    cheermote: AutoModMessageUpdateV2EventMessageFragmentsCheermote | None


class AutoModMessageUpdateV2EventMessage(msgspec.Struct, kw_only=True):
    text: str
    fragments: list[AutoModMessageUpdateV2EventMessageFragments]


class AutoModMessageUpdateV2EventAutomodBoundaries(msgspec.Struct, kw_only=True):
    start_pos: int
    end_pos: int


class AutoModMessageUpdateV2EventAutomod(msgspec.Struct, kw_only=True):
    category: str
    level: int
    boundaries: list[AutoModMessageUpdateV2EventAutomodBoundaries]


class AutoModMessageUpdateV2EventBlockedTermTermsFoundBoundary(msgspec.Struct, kw_only=True):
    start_pos: int
    end_pos: int


class AutoModMessageUpdateV2EventBlockedTermTermsFound(msgspec.Struct, kw_only=True):
    term_id: str
    boundary: AutoModMessageUpdateV2EventBlockedTermTermsFoundBoundary
    owner_broadcaster_user_id: str
    owner_broadcaster_user_login: str
    owner_broadcaster_user_name: str


class AutoModMessageUpdateV2EventBlockedTerm(msgspec.Struct, kw_only=True):
    terms_found: list[AutoModMessageUpdateV2EventBlockedTermTermsFound]


class AutoModMessageUpdateV2Event(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    user_id: str
    user_login: str
    user_name: str
    moderator_user_id: str
    moderator_user_name: str
    moderator_user_login: str
    message_id: str
    message: AutoModMessageUpdateV2EventMessage
    status: str
    held_at: str
    reason: str
    automod: AutoModMessageUpdateV2EventAutomod | None
    blocked_term: AutoModMessageUpdateV2EventBlockedTerm | None


class AutoModSettingsUpdateEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    bullying: int
    overall_level: int | None
    disability: int
    race_ethnicity_or_religion: int
    misogyny: int
    sexuality_sex_or_gender: int
    aggression: int
    sex_based_terms: int
    swearing: int


class AutoModTermsUpdateEvent(msgspec.Struct, kw_only=True):
    broadcaster_user_id: str
    broadcaster_user_login: str
    broadcaster_user_name: str
    moderator_user_id: str
    moderator_user_login: str
    moderator_user_name: str
    action: str
    from_automod: bool
    terms: list[str]
