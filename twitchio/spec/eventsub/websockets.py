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

from typing import Literal

import msgspec


__all__ = (
    "KeepaliveMessage",
    "KeepaliveMessageMetadata",
    "MessageMetaData",
    "NotificationMessage",
    "NotificationMessageMetadata",
    "NotificationMessagePayload",
    "NotificationMessagePayloadSubscription",
    "NotificationMessagePayloadSubscriptionTransport",
    "ReconnectMessage",
    "ReconnectMessageMetadata",
    "ReconnectMessagePayload",
    "ReconnectMessagePayloadSession",
    "RevocationMessage",
    "RevocationMessageMetadata",
    "RevocationMessagePayload",
    "RevocationMessagePayloadSubscription",
    "RevocationMessagePayloadSubscriptionTransport",
    "WelcomeMessage",
    "WelcomeMessageMetadata",
    "WelcomeMessagePayload",
    "WelcomeMessagePayloadSession",
)


class WelcomeMessageMetadata(msgspec.Struct, kw_only=True):
    message_id: str
    message_type: Literal["session_welcome"]
    message_timestamp: str


class WelcomeMessagePayloadSession(msgspec.Struct, kw_only=True):
    id: str
    status: str
    keepalive_timeout_seconds: int
    reconnect_url: str | None
    connected_at: str


class WelcomeMessagePayload(msgspec.Struct, kw_only=True):
    session: WelcomeMessagePayloadSession


class WelcomeMessage(msgspec.Struct, kw_only=True):
    metadata: WelcomeMessageMetadata
    payload: WelcomeMessagePayload


class KeepaliveMessageMetadata(msgspec.Struct, kw_only=True):
    message_id: str
    message_type: Literal["session_keepalive"]
    message_timestamp: str


class KeepaliveMessage(msgspec.Struct, kw_only=True):
    metadata: KeepaliveMessageMetadata
    payload: msgspec.Raw


class NotificationMessageMetadata(msgspec.Struct, kw_only=True):
    message_id: str
    message_type: Literal["notification"]
    message_timestamp: str
    subscription_type: str
    subscription_version: str


class NotificationMessagePayloadSubscriptionTransport(msgspec.Struct, kw_only=True):
    method: str
    session_id: str | None = None
    conduit_id: str | None = None


class NotificationMessagePayloadSubscription(msgspec.Struct, kw_only=True):
    id: str
    status: str
    type: str
    version: str
    cost: int
    condition: msgspec.Raw
    transport: NotificationMessagePayloadSubscriptionTransport
    created_at: str


class NotificationMessagePayload(msgspec.Struct, kw_only=True):
    subscription: NotificationMessagePayloadSubscription
    event: msgspec.Raw


class NotificationMessage(msgspec.Struct, kw_only=True):
    metadata: NotificationMessageMetadata
    payload: NotificationMessagePayload


class ReconnectMessageMetadata(msgspec.Struct, kw_only=True):
    message_id: str
    message_type: Literal["session_reconnect"]
    message_timestamp: str


class ReconnectMessagePayloadSession(msgspec.Struct, kw_only=True):
    id: str
    status: str
    keepalive_timeout_seconds: int | None
    reconnect_url: str
    connected_at: str


class ReconnectMessagePayload(msgspec.Struct, kw_only=True):
    session: ReconnectMessagePayloadSession


class ReconnectMessage(msgspec.Struct, kw_only=True):
    metadata: ReconnectMessageMetadata
    payload: ReconnectMessagePayload


class RevocationMessageMetadata(msgspec.Struct, kw_only=True):
    message_id: str
    message_type: Literal["revocation"]
    message_timestamp: str
    subscription_type: str
    subscription_version: str


class RevocationMessagePayloadSubscriptionTransport(msgspec.Struct, kw_only=True):
    method: str
    session_id: str | None = None
    conduit_id: str | None = None


class RevocationMessagePayloadSubscription(msgspec.Struct, kw_only=True):
    id: str
    status: str
    type: str
    version: str
    cost: int
    condition: msgspec.Raw
    transport: RevocationMessagePayloadSubscriptionTransport
    created_at: str


class RevocationMessagePayload(msgspec.Struct, kw_only=True):
    subscription: RevocationMessagePayloadSubscription


class RevocationMessage(msgspec.Struct, kw_only=True):
    metadata: RevocationMessageMetadata
    payload: RevocationMessagePayload


type MessageMetaData = (
    WelcomeMessageMetadata
    | ReconnectMessageMetadata
    | RevocationMessageMetadata
    | NotificationMessageMetadata
    | KeepaliveMessageMetadata
)
