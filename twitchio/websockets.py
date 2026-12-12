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

from __future__ import annotations

import asyncio
import dataclasses
import logging
import time
from collections import defaultdict
from collections.abc import Callable, Coroutine, Mapping
from types import MappingProxyType
from typing import TYPE_CHECKING, Any, Self, cast, override

import msgspec
from picows import (
    WSCloseCode,
    WSFrame,
    WSListener,
    WSMsgType,
    WSTransport,
    ws_connect,
)

from ._spec import load_spec
from .backoff import Backoff
from .enums import SubscriptionType, TwitchWSCloseCode
from .exceptions import WebsocketConnectionError, WebsocketException
from .spec import eventsub
from .utils import DEFERRED, INCOMPLETE, MISSING


if TYPE_CHECKING:
    from twitchio.spec.eventsub import (
        NotificationMessage,
        ReconnectMessage,
        RevocationMessage,
        WelcomeMessage,
    )
    from twitchio.types_.eventsub import MessageTypes
    from twitchio.types_.requests import UpdateConduitShardsRequestBodyShardsT

    from .clients import Client


__all__ = ("WebsocketManager",)


type HandlersT = dict[MessageTypes, Callable[..., None] | Callable[..., Coroutine[Any, Any, None]]]

LOGGER: logging.Logger = logging.getLogger(__name__)
logging.getLogger("picows").setLevel(logging.WARNING)
logging.getLogger("aiofastnet").setLevel(logging.WARNING)

WSS_URL: str = "wss://eventsub.wss.twitch.tv/ws"

# fmt: off
MIN_KEEP_ALIVE  : int = 10
MAX_KEEP_ALIVE  : int = 600
KEEP_ALIVE_GRACE: int = 2
CLEANUP_TIMEOUT : int = 5
SOFT_RETRIES    : int = 3
YIELD_INTERVAL  : int = 25
# fmt: on

FAIL_CODES: tuple[TwitchWSCloseCode | WSCloseCode, ...] = (
    WSCloseCode.PROTOCOL_ERROR,
    WSCloseCode.POLICY_VIOLATION,
    TwitchWSCloseCode.SENT_INBOUND_TRAFFIC,
    TwitchWSCloseCode.PING_PONG_FAILED,
    TwitchWSCloseCode.CONNECTION_UNUSED,
)
SOFT_FAIL_CODES: tuple[WSCloseCode, ...] = (
    WSCloseCode.NO_INFO,
    WSCloseCode.MESSAGE_TOO_BIG,
    WSCloseCode.INTERNAL_ERROR,
    WSCloseCode.SERVICE_RESTART,
    WSCloseCode.TRY_AGAIN_LATER,
)

MESSAGE_TYPES: dict[str, type[Any]] = {
    "notification": eventsub.NotificationMessage,
    "session_reconnect": eventsub.ReconnectMessage,
    "session_welcome": eventsub.WelcomeMessage,
    "revocation": eventsub.RevocationMessage,
}
EVENT_TYPES: dict[str, type[Any]] = {
    SubscriptionType.AutomodMessageHold: eventsub.AutoModMessageHoldEvent,
    SubscriptionType.AutomodMessageUpdate: eventsub.AutoModMessageUpdateEvent,
    SubscriptionType.AutomodSettingsUpdate: eventsub.AutoModSettingsUpdateEvent,
    SubscriptionType.AutomodTermsUpdate: eventsub.AutoModTermsUpdateEvent,
    SubscriptionType.ChannelBitsUse: eventsub.ChannelBitsUseEvent,
    SubscriptionType.ChannelUpdate: eventsub.ChannelUpdateEvent,
    SubscriptionType.ChannelFollow: eventsub.ChannelFollowEvent,
    SubscriptionType.ChannelAdBreakBegin: eventsub.ChannelAdBreakBeginEvent,
    SubscriptionType.ChannelChatClear: eventsub.ChannelChatClearEvent,
    SubscriptionType.ChannelChatClearUserMessages: eventsub.ChannelChatClearUserMessagesEvent,
    SubscriptionType.ChannelChatMessage: eventsub.ChannelChatMessageEvent,
    SubscriptionType.ChannelChatMessageDelete: eventsub.ChannelChatMessageDeleteEvent,
    SubscriptionType.ChannelChatNotification: eventsub.ChannelChatNotificationEvent,
    SubscriptionType.ChannelChatSettingsUpdate: eventsub.ChannelChatSettingsUpdateEvent,
    SubscriptionType.ChannelChatUserMessageHold: eventsub.ChannelChatUserMessageHoldEvent,
    SubscriptionType.ChannelChatUserMessageUpdate: eventsub.ChannelChatUserMessageUpdateEvent,
    SubscriptionType.ChannelSharedChatBegin: eventsub.ChannelSharedChatSessionBeginEvent,
    SubscriptionType.ChannelSharedChatUpdate: eventsub.ChannelSharedChatSessionUpdateEvent,
    SubscriptionType.ChannelSharedChatEnd: eventsub.ChannelSharedChatSessionEndEvent,
    SubscriptionType.ChannelSubscribe: eventsub.ChannelSubscribeEvent,
    SubscriptionType.ChannelSubscriptionEnd: eventsub.ChannelSubscriptionEndEvent,
    SubscriptionType.ChannelSubscriptionGift: eventsub.ChannelSubscriptionGiftEvent,
    SubscriptionType.ChannelSubscriptionMessage: eventsub.ChannelSubscriptionMessageEvent,
    SubscriptionType.ChannelCheer: eventsub.ChannelCheerEvent,
    SubscriptionType.ChannelRaid: eventsub.ChannelRaidEvent,
    SubscriptionType.ChannelBan: eventsub.ChannelBanEvent,
    SubscriptionType.ChannelUnban: eventsub.ChannelUnbanEvent,
    SubscriptionType.ChannelUnbanRequestCreate: eventsub.ChannelUnbanRequestCreateEvent,
    SubscriptionType.ChannelUnbanRequestResolve: eventsub.ChannelUnbanRequestResolveEvent,
    SubscriptionType.ChannelModerate: eventsub.ChannelModerateEvent,
    SubscriptionType.ChannelModeratorAdd: eventsub.ChannelModeratorAddEvent,
    SubscriptionType.ChannelModeratorRemove: eventsub.ChannelModeratorRemoveEvent,
    SubscriptionType.ChannelGuestStarSessionBegin: eventsub.ChannelGuestStarSessionBeginEvent,
    SubscriptionType.ChannelGuestStarSessionEnd: eventsub.ChannelGuestStarSessionEndEvent,
    SubscriptionType.ChannelGuestStarGuestUpdate: eventsub.ChannelGuestStarGuestUpdateEvent,
    SubscriptionType.ChannelGuestStarSettingsUpdate: eventsub.ChannelGuestStarSettingsUpdateEvent,
    SubscriptionType.ChannelChannelPointsAutomaticRewardRedemptionAdd: eventsub.ChannelPointsAutomaticRewardRedemptionAddEvent,
    SubscriptionType.ChannelChannelPointsCustomRewardAdd: eventsub.ChannelPointsCustomRewardAddEvent,
    SubscriptionType.ChannelChannelPointsCustomRewardUpdate: eventsub.ChannelPointsCustomRewardUpdateEvent,
    SubscriptionType.ChannelChannelPointsCustomRewardRemove: eventsub.ChannelPointsCustomRewardRemoveEvent,
    SubscriptionType.ChannelChannelPointsCustomRewardRedemptionAdd: eventsub.ChannelPointsCustomRewardRedemptionAddEvent,
    SubscriptionType.ChannelChannelPointsCustomRewardRedemptionUpdate: eventsub.ChannelPointsCustomRewardRedemptionUpdateEvent,
    SubscriptionType.ChannelCustomPowerupRedemptionAdd: eventsub.ChannelCustomPowerUpsRedemptionAddEvent,
    SubscriptionType.ChannelPollBegin: eventsub.ChannelPollBeginEvent,
    SubscriptionType.ChannelPollProgress: eventsub.ChannelPollProgressEvent,
    SubscriptionType.ChannelPollEnd: eventsub.ChannelPollEndEvent,
    SubscriptionType.ChannelPredictionBegin: eventsub.ChannelPredictionBeginEvent,
    SubscriptionType.ChannelPredictionProgress: eventsub.ChannelPredictionProgressEvent,
    SubscriptionType.ChannelPredictionLock: eventsub.ChannelPredictionLockEvent,
    SubscriptionType.ChannelPredictionEnd: eventsub.ChannelPredictionEndEvent,
    SubscriptionType.ChannelSuspiciousUserMessage: eventsub.ChannelSuspiciousUserMessageEvent,
    SubscriptionType.ChannelSuspiciousUserUpdate: eventsub.ChannelSuspiciousUserUpdateEvent,
    SubscriptionType.ChannelVipAdd: eventsub.ChannelVIPAddEvent,
    SubscriptionType.ChannelVipRemove: eventsub.ChannelVIPRemoveEvent,
    SubscriptionType.ChannelWarningAcknowledgement: eventsub.ChannelWarningAcknowledgementEvent,
    SubscriptionType.ChannelWarningSend: eventsub.ChannelWarningSendEvent,
    SubscriptionType.ChannelCharityCampaignDonate: eventsub.CharityDonationEvent,
    SubscriptionType.ChannelCharityCampaignStart: eventsub.CharityCampaignStartEvent,
    SubscriptionType.ChannelCharityCampaignProgress: eventsub.CharityCampaignProgressEvent,
    SubscriptionType.ChannelCharityCampaignStop: eventsub.CharityCampaignStopEvent,
    SubscriptionType.ConduitShardDisabled: eventsub.ConduitShardDisabledEvent,
    SubscriptionType.ExtensionBitsTransactionCreate: eventsub.ExtensionBitsTransactionCreateEvent,
    SubscriptionType.ChannelGoalBegin: eventsub.GoalBeginEvent,
    SubscriptionType.ChannelGoalProgress: eventsub.GoalProgressEvent,
    SubscriptionType.ChannelGoalEnd: eventsub.GoalEndEvent,
    SubscriptionType.ChannelHypeTrainBegin: eventsub.HypeTrainBeginEvent,
    SubscriptionType.ChannelHypeTrainProgress: eventsub.HypeTrainProgressEvent,
    SubscriptionType.ChannelHypeTrainEnd: eventsub.HypeTrainEndEvent,
    SubscriptionType.ChannelShieldModeBegin: eventsub.ShieldModeBeginEvent,
    SubscriptionType.ChannelShieldModeEnd: eventsub.ShieldModeEndEvent,
    SubscriptionType.ChannelShoutoutCreate: eventsub.ShoutoutCreateEvent,
    SubscriptionType.ChannelShoutoutReceive: eventsub.ShoutoutReceivedEvent,
    SubscriptionType.StreamOnline: eventsub.StreamOnlineEvent,
    SubscriptionType.StreamOffline: eventsub.StreamOfflineEvent,
    SubscriptionType.UserAuthorizationGrant: eventsub.UserAuthorizationGrantEvent,
    SubscriptionType.UserAuthorizationRevoke: eventsub.UserAuthorizationRevokeEvent,
    SubscriptionType.UserUpdate: eventsub.UserUpdateEvent,
    SubscriptionType.UserWhisperMessage: eventsub.WhisperReceivedEvent,
}
EVENT_V2_TYPES: dict[str, type[Any]] = {
    SubscriptionType.AutomodMessageHold: eventsub.AutoModMessageHoldV2Event,
    SubscriptionType.AutomodMessageUpdate: eventsub.AutoModMessageUpdateV2Event,
    SubscriptionType.ChannelModerate: eventsub.ChannelModerateV2Event,
    SubscriptionType.ChannelChannelPointsAutomaticRewardRedemptionAdd: eventsub.ChannelPointsAutomaticRewardRedemptionAddV2Event,
}


def _decode_message(message_type: str, message: bytes) -> Any:
    decoded = msgspec.json.decode(message, type=MESSAGE_TYPES[message_type])

    if message_type == "notification":
        sub_type = decoded.metadata.subscription_type
        event_cls = EVENT_TYPES.get(sub_type)

        if decoded.metadata.subscription_version == "2":
            event_cls = EVENT_V2_TYPES.get(sub_type, event_cls)

        if event_cls is not None:
            decoded.payload.event = msgspec.json.decode(decoded.payload.event, type=event_cls)

    return decoded


class WSMessageMetadata(msgspec.Struct, kw_only=True):
    message_type: str


class WSMessage(msgspec.Struct, kw_only=True):
    metadata: WSMessageMetadata


@dataclasses.dataclass(slots=True)
class WSContainer:
    transport: WSTransport | None
    listener: WebsocketFrame | None
    manager: WebsocketManager


class WebsocketManager:
    def __init__(self, client: Client, /, *, keepalive_timeout: float = MIN_KEEP_ALIVE) -> None:
        self._client = client
        self._sockets: dict[str, Websocket] = {}
        self._disconnected: set[Websocket] = set()
        self._tasks: set[asyncio.Task[None]] = set()
        self._keepalive = int(min(max(keepalive_timeout, MIN_KEEP_ALIVE), MAX_KEEP_ALIVE))
        self._shutdown: bool = False
        self._handlers: HandlersT = {
            "notification": self._dispatch_notification,
            "session_reconnect": self._dispatch_session_reconnect,
            "session_welcome": self._dispatch_session_welcome,
            "revocation": self._dispatch_revocation,
        }
        self._conduit_handler_task: asyncio.Task[None] | None = None
        self._has_setup: bool = False

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *args: Any, **kwargs: Any) -> None:
        await self.shutdown()

    async def setup(self) -> None:
        self._conduit_handler_task = asyncio.create_task(self._conduit_loss_handler())
        self._has_setup = True

    @property
    def sockets(self) -> MappingProxyType[str, Websocket]:
        return MappingProxyType(self._sockets)

    def get_socket(self, session_id: str, /) -> Websocket | None:
        return self._sockets.get(session_id)

    async def _conduit_loss_handler(self) -> INCOMPLETE:
        wait = min(MIN_KEEP_ALIVE // 5, 5)

        while True:
            await asyncio.sleep(wait)
            if not self._disconnected:
                continue

            sockets = self._disconnected.copy()
            to_batch: dict[str, list[Websocket]] = defaultdict(list)

            for socket in sockets:
                if socket._shard_id is None or socket._conduit_id is None:
                    self._disconnected.discard(socket)
                    continue

                # We have to allow the socket to re-establish it's connection and receive a session...
                if not socket.is_open or not socket.is_ready:
                    continue

                to_batch[socket._conduit_id].append(socket)
                self._disconnected.discard(socket)

            if not to_batch:
                continue

            task = asyncio.create_task(self._reassociate_shards(to_batch))
            self._tasks.add(task)
            task.add_done_callback(self._tasks.discard)

    async def _reassociate_shards(self, batched: Mapping[str, list[Websocket]]) -> INCOMPLETE:
        http = self._client.http

        for conduit_id, sockets in batched.items():
            to_send: list[UpdateConduitShardsRequestBodyShardsT] = [
                {"id": str(s._shard_id), "transport": {"session_id": str(s.session_id), "method": "websocket"}}
                for s in sockets
            ]

            # TODO: Error handling...
            await http._update_conduit_shards(conduit_id=conduit_id, shards=to_send)

    async def _handle_reconnect(self, socket: Websocket, listener: WebsocketFrame, *, error: Exception | None) -> None:
        """Attempts to reconnect a Websocket after it's underlying transport was disconnected.

        Certain close codes (fails) are not able to be reconnected and will immediately close and remove the websocket.
        Other codes (soft fails) will attempt to reconnect for a limited time before hard closing.

        All remaining codes will attempt to reconnect up until the provided reconnect attempts or indefinitely.
        """
        if socket._closing or listener._close_expected or listener is not socket.listener:
            return

        code = listener._close_code
        reason = listener._close_reason

        if code is None:
            LOGGER.warning("%r received an unknown close code (%s: %s). Attempting to reconnect...", socket, error, code)
            await self.reconnect_socket(socket)
            return

        if code in FAIL_CODES:
            LOGGER.error("%r was disconnected forcefully by Twitch. Cannot reconnect: %s (%s).", socket, reason, code)
            await self.close_socket(socket)
            return

        LOGGER.info("%r was disconnected (%s). Attempting to reconnect...", socket, code)
        await self.reconnect_socket(socket=socket, soft=code in SOFT_FAIL_CODES)

    async def resume_socket(self, socket: Websocket, *, url: str) -> None:
        """A resume is a reconnection that occurs due to a Twitch provided notice.

        The old websocket is kept alive while the new one is connecting so incoming messages can continue to be processed.

        If the new websocket fails to eventually connect, it will be scheduled for reconnection. In this case the original
        websocket will be forced closed until a new connection is established.
        """
        LOGGER.debug("%r is attempting to resume connection.", socket)

        try:
            new = await self.open_socket(shard_id=socket.shard_id, url=url)
        except BaseException:
            LOGGER.debug("%r failed to resume with the provided Twitch URL and will be forced reconnected.", socket)
            return await self.reconnect_socket(socket)

        if new.session_id != socket.session_id:
            self._sockets.pop(str(socket.session_id), None)

        await socket.close()
        LOGGER.debug("%r has successfully resumed.", socket)

    async def reconnect_socket(self, socket: Websocket, *, soft: bool = False) -> None:
        if socket.session_id is None:
            return

        retries = SOFT_RETRIES if soft else float("inf")
        self._sockets.pop(socket.session_id, None)
        await socket.close()

        if socket._shard_id is not None and socket._conduit_id is not None:
            self._disconnected.add(socket)

        while True:
            error: BaseException | None = None

            try:
                new = await self.open_socket(shard_id=socket.shard_id)
            except WebsocketException as e:
                LOGGER.error("Unable to reconnect %r: %s", socket, e)
            except BaseException as e:
                error = e
            else:
                break

            retries -= 1
            if retries <= 0:
                LOGGER.warning("Unable to reconnect %r. Maximum retries exceeded.", socket)
                self._disconnected.discard(socket)
                return

            retry = socket._backoff.calculate()
            LOGGER.warning("Reconnection for %r failed: %s. Retrying connection in %s seconds.", socket, error, retry)
            await asyncio.sleep(retry)

        LOGGER.info("%r has successfully re-connected as %r.", socket, new)

    async def open_socket(
        self,
        *,
        shard_id: int | None = None,
        url: str | MISSING = MISSING,
        conduit_id: str | None = None,
    ) -> Websocket:
        if self._shutdown:
            raise WebsocketException("WebsocketManager is closed or closing. Cannot open a new socket connection.")

        ws = Websocket(self, shard_id=shard_id, conduit_id=conduit_id)
        await ws.open(keepalive=self._keepalive, uri=url)

        try:
            await ws.wait_for_ready()
        except TimeoutError as e:
            await ws.close()
            raise WebsocketConnectionError("Websocket timed out waiting for Twitch welcome payload.") from e

        assert ws.session_id is not None
        self._sockets[ws.session_id] = ws

        return ws

    async def batch_open(self) -> INCOMPLETE: ...

    async def close_socket(self, socket: Websocket) -> INCOMPLETE:
        """Close a specific websocket and remove it from the manager."""
        await socket.close()
        self._sockets.pop(str(socket.session_id), None)

    async def batch_close(self) -> INCOMPLETE: ...

    async def shutdown(self) -> None:
        """Shutdown the Manager and any connected Websocket.

        This method also cancels all currently processing tasks.
        """
        LOGGER.debug("Gracefully closing WebsocketManager.")

        if self._shutdown:
            return

        self._shutdown = True

        for sock in self._sockets.values():
            await sock.close()

        for task in self._tasks:
            task.cancel()

        if self._conduit_handler_task:
            self._conduit_handler_task.cancel()

    def _dispatch_notification(self, socket: Websocket, *, data: NotificationMessage, received_at: float) -> None:
        LOGGER.debug("Received 'notification' on %r: %s", socket, data)
        model = self._client.dispatcher.find_model(data)

        if model is None:
            LOGGER.warning("No model found for notification on %r: %s", socket, data)
            return

        assert model.__event_name__ is not DEFERRED
        self._client.dispatcher.publish(model.__event_name__, payload=model)

    async def _dispatch_session_reconnect(self, socket: Websocket, *, data: ReconnectMessage, received_at: float) -> None:
        url = data.payload.session.reconnect_url
        await self.resume_socket(socket, url=url)

    def _dispatch_session_welcome(self, socket: Websocket, *, data: WelcomeMessage, received_at: float) -> None:
        LOGGER.debug("Received 'session_welcome' on %r: %s", socket, data)

        original = socket._session_id
        socket._session_id = data.payload.session.id
        socket.set_ready()

        if socket._conduit_id is not None:
            # TODO: Note usecase here... || Consider renaming attrs/handlers...
            self._disconnected.add(socket)

        if original is None:
            return

        if socket._shard_id is not None and socket._conduit_id is not None:
            ...
        else:
            # TODO: ... Re-subscribe to ES Subscriptions
            ...

    def _dispatch_revocation(self, socket: Websocket, *, data: RevocationMessage, received_at: float) -> None: ...

    async def _process_message(self, socket: Websocket, *, data: tuple[float, bytes]) -> None:
        try:
            received, message = data
            message_type = msgspec.json.decode(message, type=WSMessage).metadata.message_type
        except Exception as e:
            LOGGER.error("Unknown exception processing message in %r: %s. Data: %s", socket, e, data, exc_info=e)
            return

        if self._client._raw_events:
            self._client.dispatcher.publish("raw_socket", payload=load_spec(message))

        if message_type == "session_keepalive":
            LOGGER.debug("Received 'session_keepalive' on %r: %s", socket, data)
            return

        func = self._handlers.get(message_type, None)
        if not func:
            LOGGER.warning("Unknown message type received for %r: %s", socket, data)
            return

        try:
            decoded = _decode_message(message_type, message)
        except Exception as e:
            LOGGER.error("Unable to decode %r message in %r: %s. Data: %s", message_type, socket, e, message, exc_info=e)
            return

        res = func(socket, data=decoded, received_at=received)
        if message_type == "session_reconnect" and res:
            await res

    async def _socket_channel(self, socket: Websocket, listener: WebsocketFrame) -> None:
        """Retrieves messages from the Listener queue and processes them accordingly.

        Because of drain/join semantics, once a message has been processed it must be marked as done.
        """
        messages = listener._messages
        processed = 0

        while True:
            try:
                data: tuple[float, bytes] = await messages.get()
            except asyncio.QueueShutDown:
                break

            try:
                await self._process_message(socket, data=data)
            except asyncio.CancelledError:
                raise
            except BaseException as e:
                LOGGER.debug("%r unable to process message: %s", socket, e, exc_info=e)
                # TODO: Handling...?
            finally:
                messages.task_done()

            # .get only yields when the queue is empty; on high traffic this prevents sync backlog
            processed += 1
            if processed % YIELD_INTERVAL == 0:
                await asyncio.sleep(0)

        LOGGER.debug("%r message consumer has gracefully terminated.", socket)


class WebsocketFrame(WSListener):
    """Websocket Listener which processes incoming raw messages and stores them in a queue.

    All further message processing is handled outside of the Listener.
    """

    __slots__ = ("_close_code", "_close_expected", "_close_reason", "_messages", "_socket", "_stop_reading")

    def __init__(self, socket: Websocket) -> None:
        super().__init__()

        self._socket: Websocket = socket
        self._close_code: WSCloseCode | None = None
        self._close_reason: str | None = None
        self._close_expected: bool = False
        self._stop_reading: bool = False
        self._messages: asyncio.Queue[tuple[float, bytes]] = asyncio.Queue()

    @override
    def on_ws_frame(self, transport: WSTransport, frame: WSFrame) -> None:
        if self._stop_reading:
            return

        if frame.msg_type not in (WSMsgType.TEXT, WSMsgType.CLOSE):
            return

        self._socket.ack()

        if frame.msg_type is WSMsgType.TEXT:
            try:
                self._messages.put_nowait((time.monotonic(), frame.get_payload_as_bytes()))
            except asyncio.QueueShutDown:
                return

            return

        self._close_code = frame.get_close_code()
        self._close_reason = frame.get_close_reason()
        self._stop_reading = True
        LOGGER.debug("%r received CLOSE %s: %s", self._socket, self._close_code, self._close_reason)


class Websocket:
    __slots__ = (
        "_backoff",
        "_channel_task",
        "_closing",
        "_conduit_id",
        "_keepalive",
        "_keepalive_task",
        "_last_ack",
        "_opened",
        "_opening",
        "_ready_event",
        "_session_id",
        "_shard_id",
        "_watcher_task",
        "container",
    )

    def __init__(self, manager: WebsocketManager, *, shard_id: int | None = None, conduit_id: str | None = None) -> None:
        self.container: WSContainer = WSContainer(manager=manager, listener=None, transport=None)
        self._backoff = Backoff()

        self._session_id: str | None = None
        self._shard_id = shard_id
        self._conduit_id = conduit_id
        self._ready_event = asyncio.Event()
        self._last_ack: float = time.monotonic()
        self._keepalive: int = manager._keepalive
        self._channel_task: asyncio.Task[None] | None = None
        self._watcher_task: asyncio.Task[None] | None = None
        self._keepalive_task: asyncio.Task[None] | None = None

        self._opening: bool = False
        self._closing: bool = False
        self._opened = asyncio.Event()
        self._opened.set()

    @override
    def __repr__(self) -> str:
        name = "ConduitSocket" if self._shard_id is not None else "Websocket"
        return f"{name}(session_id={self._session_id}, shard_id={self._shard_id})"

    @property
    def manager(self) -> WebsocketManager:
        return self.container.manager

    @property
    def listener(self) -> WebsocketFrame | None:
        return self.container.listener

    @property
    def transport(self) -> WSTransport | None:
        return self.container.transport

    @property
    def session_id(self) -> str | None:
        return self._session_id

    @property
    def shard_id(self) -> int | None:
        return self._shard_id

    @property
    def is_ready(self) -> bool:
        return self._ready_event.is_set()

    @property
    def is_open(self) -> bool:
        return bool(self.transport and not self.transport.is_disconnected)

    @property
    def is_conduit(self) -> bool:
        return self._shard_id is not None

    @property
    def last_ack(self) -> float:
        return self._last_ack

    @property
    def keepalive(self) -> int:
        return self._keepalive

    def listener_factory(self) -> WebsocketFrame:
        return WebsocketFrame(self)

    async def open(self, *, uri: str | MISSING = MISSING, keepalive: int = MIN_KEEP_ALIVE) -> None:
        """Attempts to connect to Twitch or the provided URI (in case of CLI or Debugging).

        Note this does not do any Welcome Session logic and assumes control of the connection only;
        this is managed on the WebsocketManager.
        """
        if self._closing or self._opening:
            # TODO: Error?
            return

        self._opening = True
        self._opened.clear()
        self._ready_event.clear()
        self._keepalive = keepalive

        if uri is MISSING:
            uri = f"{WSS_URL}?keepalive_timeout_seconds={keepalive}"

        try:
            transport, listener = await ws_connect(url=uri, ws_listener_factory=self.listener_factory)
        except BaseException:
            self.cleanup()
            raise
        finally:
            self._opening = False
            self._opened.set()

        if self._closing:  # type: ignore
            LOGGER.debug("%r was closed while connecting. Discarding websocket.", self)
            return

        self._last_ack = time.monotonic()
        self.container.transport = transport
        self.container.listener = cast("WebsocketFrame", listener)
        self._start_background_tasks()

    async def close(self, *, code: WSCloseCode = WSCloseCode.OK, force: bool = False) -> None:
        """Attempts to gracefully close and cleanup the websocket.

        All websockets, including ones scheduled to resume are one-shot. They cannot be, and should not be attempted to be
        re-used after a successful closure.

        When force is True, don't allow the current websocket to process any remaining messages stored.
        """
        if self._closing:
            return

        LOGGER.debug("Attempting to gracefully close %r.", self)

        self._closing = True
        if self._opening:
            try:
                async with asyncio.timeout(CLEANUP_TIMEOUT):
                    await self._opened.wait()
            except TimeoutError:
                LOGGER.warning("%r is still connecting after %ds. Leaving teardown to open().", self, CLEANUP_TIMEOUT)

            return

        if self.listener:
            self.listener._close_expected = True

        if self.transport and not self.transport.is_disconnected:
            await self._cleanup_transport(code)

        if self.listener:
            try:
                await self.drain(self.listener, immediate=force)
            except TimeoutError:
                LOGGER.debug("%r message consumer could not drain gracefully. Disregarding any remaining messages.", self)
            finally:
                self.listener._stop_reading = True

        self.cleanup()
        LOGGER.debug("%r has successfully closed and disconnected.", self)

    async def _cleanup_transport(self, code: WSCloseCode) -> None:
        """Close and wait for the underlying transport to be disconnected with the set timeout."""
        assert self.transport
        self.transport.send_close(code)
        self.transport.disconnect()

        try:
            async with asyncio.timeout(CLEANUP_TIMEOUT):
                await self.transport.wait_disconnected()
        except TimeoutError:
            pass

    def cleanup(self) -> None:
        """Cleanup the websocket by removing most state and cancelling currently running background tasks."""
        current = asyncio.current_task()

        for task in (self._channel_task, self._watcher_task, self._keepalive_task):
            if task is not None and task is not current:
                task.cancel()

        self._ready_event.clear()
        self.container.listener = None
        self.container.transport = None
        self._channel_task = None
        self._watcher_task = None
        self._keepalive_task = None

        self._closing = False

    async def drain(self, listener: WebsocketFrame, *, immediate: bool = False) -> None:
        """Prevents the websocket from storing anymore messages and allows any current messages to be processed
        before closure.

        If immediate=True, any current message stored will be removed and won't be processed.
        """
        listener._messages.shutdown(immediate=immediate)

        async with asyncio.timeout(CLEANUP_TIMEOUT):
            await listener._messages.join()

    def _start_background_tasks(self) -> None:
        if self._channel_task or self._watcher_task or self._keepalive_task:
            raise WebsocketException("Cannot duplicate websocket background tasks. A channel is already running.")

        LOGGER.debug("Starting background tasks on websocket %r", self)

        assert self.listener
        self._channel_task = asyncio.create_task(self.manager._socket_channel(self, self.listener))
        self._watcher_task = asyncio.create_task(self._watcher(self.listener))
        self._keepalive_task = asyncio.create_task(self._keepalive_watcher())

    async def _watcher(self, listener: WebsocketFrame) -> None:
        """Watches for transport disconnect and triggers a reconnection flow when the disconnection
        was not expected E.g. .close() was not called."""
        assert self.transport and self.listener
        error: Exception | None = None

        try:
            await self.transport.wait_disconnected()
        except Exception as e:
            error = e

        if listener._close_expected:
            LOGGER.debug("Ignoring expected closure in %r.", self)
            return

        if listener is not self.listener:
            LOGGER.debug("Ignoring closure from a superseded listener in %r. Twitch has likely resumed this socket.", self)
            return

        task = asyncio.create_task(self.manager._handle_reconnect(self, listener=listener, error=error))
        self.manager._tasks.add(task)
        task.add_done_callback(self.manager._tasks.discard)

    async def _keepalive_watcher(self) -> None:
        """Keeps track of the last time a websocket received a message and closes the underlying transport
        when the keepalive is exceeded.

        A reconnect flow will be triggered after the transport has disconnected, unless the websocket was closed during
        that time.
        """
        timeout = self._keepalive + KEEP_ALIVE_GRACE

        while True:
            delta = time.monotonic() - self._last_ack

            if delta < timeout:
                await asyncio.sleep(timeout - delta)
                continue

            msg = "%r has received no data for %.1fs (keepalive: %ds). Assuming connection is stale."
            LOGGER.debug(msg, self, delta, self._keepalive)

            transport = self.transport
            if transport and not transport.is_disconnected:
                transport.disconnect()

            return

    def ack(self) -> None:
        """Methods that updates the last time the websocket received a message."""
        self._last_ack = time.monotonic()

    def set_ready(self) -> None:
        """Method which sets the ready status of the Websocket. This wakes any consumers of wait_for_ready.'"""
        self._ready_event.set()

    async def wait_for_ready(self) -> None:
        """Coroutine method which waits up to the provided keepalive duration for the websocket
        to receive a Welcome Session from Twitch.

        Raises
        ------
        TimeoutError
            Did not receive a Welcome Session within the provided timeframe.
        """
        async with asyncio.timeout(self._keepalive):
            await self._ready_event.wait()
