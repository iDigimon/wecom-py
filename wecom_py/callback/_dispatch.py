"""按端点和协议类型选择回调模型，校验后才分发."""

import inspect
import secrets
import time
from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable, Literal, Optional, TypeVar, Union, cast

from pydantic import ValidationError

from wecom_py.core.transport import run_sync
from wecom_py.exceptions import (
    CallbackConfigError,
    CallbackFormatError,
    CallbackIdentityError,
)

from ._base import AppMessage, Incoming, ModelTicket, UnknownEvent
from ._codec import Body, Fields, as_bytes, parse, xml_bytes
from ._crypto import CipherBox
from .models import _ALIASES, _FIELD_ALIASES, _ROUTES, SuiteTicket
from .replies import Reply, render_reply
from .tickets import TicketRecord, TicketStore, Update, save_ticket

CorpRole = Literal["self-built", "customized", "third-party"]
SuiteRole = Literal["third-party", "customized"]
Result = Optional[Reply]
T = TypeVar("T", bound=Incoming)
Handler = Callable[[T], Union[Result, Awaitable[Result]]]
_GROUPS = {
    name.rsplit(".", 1)[0] for name in (*_ROUTES, *_ALIASES) if name.count(".") == 2
}


@dataclass(frozen=True)
class CallbackResponse:
    """交给 Web 框架写回的回调结果.

    Attributes:
        body: HTTP 响应正文，已按需加密。
        content_type: 响应媒体类型。
        status_code: 成功响应的 HTTP 状态码。
        ticket_update: 票据更新结果，其余回调为 None。
    """

    body: bytes = field(default=b"", repr=False)
    content_type: str = "text/plain; charset=utf-8"
    status_code: int = 200
    ticket_update: Optional[Update] = None


def _identifier(value: Any) -> str:
    """校验可信配置中的接收方标识.

    Args:
        value: 配置的标识。

    Returns:
        非空标识。
    """
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise CallbackConfigError("Missing callback recipient")
    return value


def _tag(fields: Fields, name: str) -> str:
    """读取一个非空的分发标识，拒绝重复或混淆字段.

    Args:
        fields: 原始协议数据。
        name: 字段名。

    Returns:
        区分大小写的协议标识。
    """
    value = fields.get(name)
    if not isinstance(value, str) or not value.strip() or "." in value:
        raise CallbackFormatError("Invalid callback discriminator")
    fields[name] = value.strip()
    return fields[name]


def _route(fields: Fields, endpoint: str, receiver: str) -> str:
    """检查内层身份并定位唯一的回调分支.

    Args:
        fields: 原始协议数据。
        endpoint: 消息、指令或型号票据端点。
        receiver: 由可信配置绑定的接收方。

    Returns:
        清单中的分支标识，未知分支保留原协议名。
    """
    if endpoint == "model":
        info = fields.get("base_info")
        if not isinstance(info, dict) or info.get("model_id") != receiver:
            raise CallbackIdentityError("Unexpected model ID")
        return "model.model_ticket"
    suite = endpoint == "suite"
    if fields.get("SuiteId" if suite else "ToUserName") != receiver:
        raise CallbackIdentityError("Unexpected inner callback recipient")
    if suite:
        if "MsgType" in fields or "Event" in fields:
            raise CallbackFormatError("Ambiguous suite event")
        key = "suite." + _tag(fields, "InfoType")
        if key != "suite.suite_ticket" and "SuiteTicket" in fields:
            raise CallbackFormatError("Unexpected ticket payload")
    else:
        if "InfoType" in fields or "SuiteTicket" in fields or "SuiteId" in fields:
            raise CallbackFormatError("Unexpected suite fields")
        kind = _tag(fields, "MsgType")
        if kind == "event":
            key = "event." + _tag(fields, "Event")
        else:
            if "Event" in fields or not fields.get("FromUserName"):
                raise CallbackFormatError("Invalid application message")
            key = "message." + kind
    if key.startswith("message.") and key in _ROUTES and "AgentID" not in fields:
        raise CallbackFormatError("Missing application ID")
    if key in _GROUPS:
        key += "." + _tag(fields, "ChangeType")
    if key == "event.meeting_change.meeting_room_response" and not (
        fields.get("MeetingRoomId") or fields.get("MraAddress")
    ):
        raise CallbackFormatError("Missing meeting room identity")
    if key == "suite.change_external_contact.add_external_contact" and not (
        fields.get("LinkId") or (fields.get("UserID") and fields.get("ExternalUserID"))
    ):
        raise CallbackFormatError("Missing external contact identity")
    if (
        key.startswith("suite.change_contact.")
        and key.endswith("_user")
        and not (fields.get("UserID") or fields.get("OpenUserID"))
    ):
        raise CallbackFormatError("Missing member identity")
    return _ALIASES.get(key, key)


class Callback:
    """接收单一可信身份的企业微信回调，按需注册处理函数."""

    def __init__(
        self,
        *,
        endpoint: Literal["corp", "suite", "model"],
        receiver: str,
        token: str,
        encoding_aes_key: str,
        role: str,
        verify_id: Optional[str] = None,
        personal: bool = False,
        ticket_store: Optional[TicketStore] = None,
        model_ack: bytes = b"",
    ):
        """绑定回调配置，不获取访问令牌.

        Args:
            endpoint: 接收应用消息、套件指令或型号票据。
            receiver: 实际推送的接收方标识。
            token: 回调 Token。
            encoding_aes_key: 回调加密密钥。
            role: 接收身份。
            verify_id: GET 验证使用的标识，默认与推送相同。
            personal: 仅个人主体的第三方应用设为 True，协议 ReceiveId 为空。
            ticket_store: 票据推送与取证共享的存储。
            model_ack: 型号票据保存后的响应正文。

        Raises:
            CallbackConfigError: 身份或回调凭据无效。
        """
        roles = {
            "corp": ("self-built", "customized", "third-party"),
            "suite": ("third-party", "customized"),
            "model": ("hardware",),
        }
        if role not in roles.get(endpoint, ()) or not isinstance(model_ack, bytes):
            raise CallbackConfigError("Invalid callback endpoint configuration")
        if not isinstance(personal, bool) or (
            personal and (role != "third-party" or verify_id is not None)
        ):
            raise CallbackConfigError("Invalid personal application configuration")
        self._receiver = _identifier(receiver)
        self._receive_id = "" if personal else self._receiver
        self._verify_id = (
            self._receive_id if verify_id is None else _identifier(verify_id)
        )
        self._endpoint = endpoint
        self._role = role
        self._box = CipherBox(token, encoding_aes_key)
        self._store = ticket_store
        self._model_ack = model_ack
        self._handlers: dict[type[Incoming], Handler[Any]] = {}

    @classmethod
    def for_corp(
        cls,
        *,
        corp_id: str,
        token: str,
        encoding_aes_key: str,
        role: CorpRole = "self-built",
        verify_id: Optional[str] = None,
        personal: bool = False,
    ) -> "Callback":
        """创建企业应用的数据回调入口.

        Args:
            corp_id: 可信配置中的企业 ID，第三方应用传授权企业 ID。
            token: 回调 Token。
            encoding_aes_key: 回调加密密钥。
            role: 自建、代开发或第三方应用身份。
            verify_id: URL 验证时的企业 ID，必要时传入服务商企业 ID。
            personal: 仅个人主体的第三方应用设为 True，协议 ReceiveId 为空。

        Returns:
            仅接收该企业数据的组件。

        Raises:
            CallbackConfigError: 回调身份或密钥配置无效。
        """
        return cls(
            endpoint="corp",
            receiver=corp_id,
            token=token,
            encoding_aes_key=encoding_aes_key,
            role=role,
            verify_id=verify_id,
            personal=personal,
        )

    @classmethod
    def for_suite(
        cls,
        *,
        suite_id: str,
        token: str,
        encoding_aes_key: str,
        ticket_store: Optional[TicketStore] = None,
        role: SuiteRole = "third-party",
        verify_id: Optional[str] = None,
        personal: bool = False,
    ) -> "Callback":
        """创建套件或代开发模板的指令回调入口.

        Args:
            suite_id: 套件或模板 ID。
            token: 回调 Token。
            encoding_aes_key: 回调加密密钥。
            ticket_store: 保存套件票据的后端，分发票据时必须提供。
            role: 第三方或代开发身份。
            verify_id: URL 验证标识，默认同套件或模板。
            personal: 仅个人主体的第三方应用设为 True，协议 ReceiveId 为空。

        Returns:
            仅接收该套件指令的组件。

        Raises:
            CallbackConfigError: 回调身份或密钥配置无效。
        """
        return cls(
            endpoint="suite",
            receiver=suite_id,
            role=role,
            token=token,
            encoding_aes_key=encoding_aes_key,
            verify_id=verify_id,
            personal=personal,
            ticket_store=ticket_store,
        )

    @classmethod
    def for_model(
        cls,
        *,
        model_id: str,
        token: str,
        encoding_aes_key: str,
        ticket_store: Optional[TicketStore] = None,
        model_ack: bytes = b"",
    ) -> "Callback":
        """创建仅接收型号票据的 JSON 回调入口.

        Args:
            model_id: 设备型号 ID。
            token: 回调 Token。
            encoding_aes_key: 回调加密密钥。
            ticket_store: 保存型号票据的后端，分发时必须提供。
            model_ack: 写入成功时的 HTTP 正文，默认空字节。

        Returns:
            仅接收型号票据的组件。

        Raises:
            CallbackConfigError: 回调身份或密钥配置无效。
        """
        return cls(
            endpoint="model",
            receiver=model_id,
            role="hardware",
            token=token,
            encoding_aes_key=encoding_aes_key,
            ticket_store=ticket_store,
            model_ack=model_ack,
        )

    def verify_url(
        self, *, msg_signature: str, timestamp: str, nonce: str, echostr: str
    ) -> bytes:
        """校验 GET 请求并解密 URL 验证串.

        Args:
            msg_signature: 查询参数中的签名。
            timestamp: 原始时间戳文本。
            nonce: 查询参数中的随机串。
            echostr: 由框架完成一次 URL 解码的验证串。

        Returns:
            应直接写回的明文字节，不附加换行。

        Raises:
            CallbackError: 参数、签名、密文或验证身份不合法。
        """
        return self._box.open(echostr, msg_signature, timestamp, nonce, self._verify_id)

    def decrypt(
        self, body: Body, *, msg_signature: str, timestamp: str, nonce: str
    ) -> bytes:
        """校验 POST 外层报文、签名和密文中的接收方.

        Args:
            body: XML 或型号端点的 JSON 请求体。
            msg_signature: 查询参数中的签名。
            timestamp: 原始时间戳文本。
            nonce: 查询参数中的随机串。

        Returns:
            原始明文字节，未执行模型解析、分发或存储。

        Raises:
            CallbackError: 输入、签名、解密或接收身份校验失败。
        """
        model = self._endpoint == "model"
        envelope = parse(body, json_body=model)
        key = "encrypt" if model else "Encrypt"
        recipient = "tousername" if model else "ToUserName"
        if recipient in envelope and envelope[recipient] != self._receiver:
            raise CallbackIdentityError("Unexpected callback recipient")
        encrypted = envelope.get(key)
        if not isinstance(encrypted, str):
            raise CallbackFormatError("Expected one encrypted message")
        plain = self._box.open(
            encrypted, msg_signature, timestamp, nonce, self._receive_id
        )
        if not self._receive_id:
            # A personal app has no identity suffix. Bind even low-level reads
            # to the authenticated inner recipient before returning any bytes.
            recipient = "SuiteId" if self._endpoint == "suite" else "ToUserName"
            if parse(plain).get(recipient) != self._receiver:
                raise CallbackIdentityError("Unexpected inner callback recipient")
        return plain

    def encrypt(
        self,
        body: Body,
        *,
        timestamp: Optional[str] = None,
        nonce: Optional[str] = None,
    ) -> bytes:
        """加密应用被动回复并计算签名.

        Args:
            body: 已组装的回复明文。
            timestamp: 指定时间戳文本，省略时使用当前 Unix 秒。
            nonce: 指定随机串，省略时生成新的随机串。

        Returns:
            可直接写回的 XML 密文响应体。

        Raises:
            CallbackFormatError: 端点不允许被动回复或明文无效。
        """
        if self._endpoint != "corp":
            raise CallbackFormatError("This endpoint does not accept passive replies")
        stamp = str(int(time.time())) if timestamp is None else timestamp
        salt = secrets.token_hex(16) if nonce is None else nonce
        encrypted = self._box.seal(as_bytes(body), self._receive_id)
        signature = self._box.sign(stamp, salt, encrypted)
        return xml_bytes(
            {
                "Encrypt": encrypted,
                "MsgSignature": signature,
                "TimeStamp": stamp,
                "Nonce": salt,
            }
        )

    def on(self, model: type[T]) -> Callable[[Handler[T]], Handler[T]]:
        """注册指定类型的唯一处理函数，应用启动时使用.

        Args:
            model: 消息类、事件类或接收基类，票据由组件内部处理。

        Returns:
            注册同步或异步处理函数的装饰器。

        Raises:
            CallbackConfigError: 类型无效、属于内置票据或重复注册。
        """

        def register(handler: Handler[T]) -> Handler[T]:
            """将函数绑定到类型.

            Args:
                handler: 接受一个模型并返回回复或 None 的函数。

            Returns:
                传入的函数。
            """
            if (
                not isinstance(model, type)
                or not issubclass(model, Incoming)
                or model in (SuiteTicket, ModelTicket)
                or model in self._handlers
                or not callable(handler)
            ):
                raise CallbackConfigError("Invalid or duplicate callback handler")
            self._handlers[model] = handler
            return handler

        return register

    def _decode(self, raw: bytes) -> tuple[Incoming, str]:
        """从已验签的明文解析模型.

        Args:
            raw: 解密后的消息体。

        Returns:
            类型化消息以及该分支的回复权限。
        """
        fields = parse(raw, json_body=self._endpoint == "model")
        key = _route(fields, self._endpoint, self._receiver)
        for alternate, canonical in _FIELD_ALIASES.get(key, {}).items():
            if alternate in fields:
                if canonical in fields and fields[canonical] != fields[alternate]:
                    raise CallbackFormatError("Conflicting callback fields")
                fields[canonical] = fields.pop(alternate)
        route = _ROUTES.get(key)
        if route is None:
            model, permission = UnknownEvent, "none"
            stamp = fields.get(
                "CreateTime" if self._endpoint == "corp" else "TimeStamp"
            )
            if (
                not isinstance(stamp, str)
                or not stamp.isascii()
                or not stamp.isdecimal()
            ):
                raise CallbackFormatError("Missing callback event time")
        else:
            model, roles, permission, auth_corp = route
            if self._role not in roles:
                raise CallbackIdentityError("Callback unavailable for this identity")
            if auth_corp and not fields.get("AuthCorpId"):
                raise CallbackFormatError("Missing authorized corporation")
        try:
            event = model.model_validate(fields, context=raw)
        except ValidationError:
            raise CallbackFormatError("Invalid callback fields") from None
        return event, permission

    def _ticket(self, event: Union[SuiteTicket, ModelTicket]) -> CallbackResponse:
        """保存已核对身份的推送，写入失败时不确认.

        Args:
            event: 套件或型号票据。

        Returns:
            对应端点的成功应答和更新结果。
        """
        if self._store is None:
            raise CallbackConfigError("Ticket dispatch requires a ticket store")
        if isinstance(event, SuiteTicket):
            record = TicketRecord(event.suite_ticket, event.timestamp)
            result = save_ticket(self._store, "suite_ticket", self._receiver, record)
        else:
            record = TicketRecord(event.event.model_ticket, event.base_info.create_time)
            result = save_ticket(self._store, "model_ticket", self._receiver, record)
        return CallbackResponse(
            b"success" if self._endpoint == "suite" else self._model_ack,
            ticket_update=result,
        )

    def _match(self, event: Incoming) -> Optional[Handler[Any]]:
        """按模型的继承顺序查找最具体的处理函数.

        Args:
            event: 已验证的回调模型。

        Returns:
            首个匹配函数，未注册时返回 None。
        """
        return next(
            (
                self._handlers[cls]
                for cls in type(event).__mro__
                if cls in self._handlers
            ),
            None,
        )

    def _respond(
        self, event: Incoming, reply: Result, permission: str
    ) -> CallbackResponse:
        """验证回复权限并封装响应.

        Args:
            event: 原始回调模型。
            reply: 业务回复或 None。
            permission: 当前分支允许的回复类别。

        Returns:
            业务响应或协议默认应答。
        """
        if reply is None:
            return CallbackResponse(b"success" if self._endpoint == "suite" else b"")
        if not isinstance(event, AppMessage):
            raise CallbackFormatError("Reply not allowed for this callback")
        plain = render_reply(event, reply, permission, int(time.time()))
        return CallbackResponse(self.encrypt(plain), "application/xml; charset=utf-8")

    def dispatch(
        self, body: Body, *, msg_signature: str, timestamp: str, nonce: str
    ) -> CallbackResponse:
        """验签、解密并分发一次推送，不重试业务操作.

        Args:
            body: 原始请求体。
            msg_signature: 查询参数中的签名。
            timestamp: 原始时间戳文本。
            nonce: 查询参数中的随机串。

        Returns:
            HTTP 响应信息，未回复时按端点确认接收。

        Raises:
            CallbackError: 校验、票据更新或回复失败。
            TypeError: 同步入口不能执行异步处理函数。
        """
        event, permission = self._decode(
            self.decrypt(
                body, msg_signature=msg_signature, timestamp=timestamp, nonce=nonce
            )
        )
        if isinstance(event, (SuiteTicket, ModelTicket)):
            return self._ticket(event)
        handler = self._match(event)
        if inspect.iscoroutinefunction(handler):
            raise TypeError("Use adispatch with async handlers")
        reply = handler(event) if handler else None
        if inspect.isawaitable(reply):
            if inspect.iscoroutine(reply):
                reply.close()
            raise TypeError("Use adispatch with async handlers")
        return self._respond(event, cast(Result, reply), permission)

    async def adispatch(
        self, body: Body, *, msg_signature: str, timestamp: str, nonce: str
    ) -> CallbackResponse:
        """异步分发一次推送，在线程中调用同步处理函数和存储.

        Args:
            body: 原始请求体。
            msg_signature: 查询参数中的签名。
            timestamp: 原始时间戳文本。
            nonce: 查询参数中的随机串。

        Returns:
            HTTP 响应信息，未回复时按端点确认接收。

        Raises:
            CallbackError: 校验、票据更新或回复失败。
        """
        event, permission = self._decode(
            self.decrypt(
                body, msg_signature=msg_signature, timestamp=timestamp, nonce=nonce
            )
        )
        if isinstance(event, (SuiteTicket, ModelTicket)):
            return await run_sync(self._ticket, event)
        handler = self._match(event)
        if handler is None:
            return self._respond(event, None, permission)
        reply = (
            handler(event)
            if inspect.iscoroutinefunction(handler)
            else await run_sync(handler, event)
        )
        if inspect.isawaitable(reply):
            reply = await reply
        return self._respond(event, cast(Result, reply), permission)
