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

from typing import TYPE_CHECKING

from ..enums import SubscriptionType
from .base import IdentifiableBaseModel, model_transform
from .user import BroadcasterChatter, Chatter, PartialUser


if TYPE_CHECKING:
    from twitchio.spec.eventsub import ChannelChatMessageEvent, ChannelChatMessageEventMessage


__all__ = ("Message", "PartialMessage")


def clean_message(text: str, /, *, mentioned: str | None = None) -> str:
    """Strips /me and mention-replies.

    Keep in mind this only strips the first mention (E.g. a reply) when there is a reply payload.
    """
    text = text.removeprefix("\u0001ACTION").lstrip(" ")
    text = text.rstrip(" ").removesuffix("\u0001")

    if mentioned:  # ty: ignore[truthiness-test-of-none-union]
        text = text.removeprefix(f"@{mentioned} ")

    return text


@model_transform()
class PartialMessage[BroadcasterT: PartialUser = PartialUser](IdentifiableBaseModel):
    __id_kind__ = "Message"
    __slots__ = ("broadcaster", "clean_text", "id", "text")

    def __init__(self, *, id: str, broadcaster: BroadcasterT | str, text: str) -> None:
        self.broadcaster: BroadcasterT = broadcaster if isinstance(broadcaster, PartialUser) else PartialUser(id=broadcaster)  # type: ignore
        self.id = id
        self.text = text
        self.clean_text = clean_message(text)


@model_transform(frozen=True)
class Message(PartialMessage[BroadcasterChatter]):
    __subscription_type__ = SubscriptionType.ChannelChatMessage
    __event_name__ = "message"
    __id_kind__ = "Message"
    __slots__ = ("_data", "channel", "chatter", "type")

    def __init__(self, data: ChannelChatMessageEvent) -> None:
        # attribute order is fairly important in this class (hence the weird middle super call)...
        # _data has to come before any *Chatter...
        # broadcaster/channel need to come before Chatter...
        self._data = data

        message: ChannelChatMessageEventMessage = data.message
        broadcaster: BroadcasterChatter = BroadcasterChatter(payload=self)
        super().__init__(id=data.message_id, broadcaster=broadcaster, text=message.text)

        self.channel = broadcaster
        self.type = data.message_type
        self.chatter: Chatter = broadcaster if data.chatter_user_id == broadcaster.id else Chatter(payload=self)
