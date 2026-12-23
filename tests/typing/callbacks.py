"""检查两种回调入口、处理函数和 Ticket 后端的静态类型."""

from typing_extensions import assert_type

from wecom_py import Client, ThirdPartyClient
from wecom_py.callback import Callback, CallbackResponse, MemoryTicketStore, TicketStore
from wecom_py.callback.models import TextMessage
from wecom_py.callback.replies import TextReply


async def accept(
    client: Client, token: str, key: str, request: bytes, signature: str
) -> None:
    """校验应用回调的同步、异步用法.

    Args:
        client: 已绑定企业 ID 的客户端。
        token: 回调令牌。
        key: 回调密钥。
        request: 请求体。
        signature: 请求签名。
    """
    app = client.callback(token=token, encoding_aes_key=key)
    assert_type(app, Callback)

    @app.on(TextMessage)
    async def reply(message: TextMessage) -> TextReply:
        """生成被动回复.

        Args:
            message: 已解密的消息。

        Returns:
            文本回复。
        """
        assert_type(message.content, str)
        return TextReply(content=message.content)

    result = await app.adispatch(
        request, msg_signature=signature, timestamp="1", nonce="a"
    )
    assert_type(result, CallbackResponse)


def suite(token: str, key: str, suite_id: str, suite_secret: str) -> Callback:
    """在收到第一张推送之前启动指令回调.

    Args:
        token: 回调令牌。
        key: 回调密钥。
        suite_id: 套件标识。
        suite_secret: 套件密钥。

    Returns:
        绑定共享后端的指令回调。
    """
    backend: TicketStore = MemoryTicketStore()
    client = ThirdPartyClient(
        suite_id=suite_id, suite_secret=suite_secret, ticket_store=backend
    )
    return client.suite_callback(token=token, encoding_aes_key=key)
