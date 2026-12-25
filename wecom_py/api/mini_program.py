"""企业微信 mini_program 接口."""

from typing_extensions import Unpack

from ..core.responses import response_parser
from ..models.mini_program import (
    JsCodeToSessionResponse,
    TransferSessionBody,
    TransferSessionResponse,
)
from ..models.query import JsCodeToSessionParams
from . import WorkAPI


class MiniProgramAPI(WorkAPI):
    """企业微信 mini_program 资源."""

    def js_code_to_session(self, *, js_code: str) -> JsCodeToSessionResponse:
        """接口英文名：code2Session.

        该接口用于通过小程序临时登录码换取用户身份和会话密钥。

        https://developer.work.weixin.qq.com/document/path/91507

        Args:
            js_code: 小程序登录时取得的临时登录凭证。

        Returns:
            JsCodeToSessionResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/miniprogram/jscode2session",
            allow_retry=False,
            params=JsCodeToSessionParams(js_code=js_code).to_payload(),
            result_processor=response_parser(JsCodeToSessionResponse),
        )

    def transfer_session(
        self, **fields: Unpack[TransferSessionBody]
    ) -> TransferSessionResponse:
        """接口英文名：transfer_session.

        该接口用于将上游小程序会话转换为下级或下游企业的小程序会话。

        通过上游 Client 的 for_downstream(corp_id=..., agent_id=...) 绑定目标应用后调用。

        先绑定目标下游应用，业务参数不能传入 access_token。

        https://developer.work.weixin.qq.com/document/path/93355

        Args:
            **fields: TransferSessionBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。
                session_key: 必填。用 code2Session 获取的上级或上游企业会话密钥，最多 64 字节。

        Returns:
            TransferSessionResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        if "access_token" in fields:
            raise ValueError("Configure the downstream credential on the client")
        return self._request(
            "POST",
            "/cgi-bin/miniprogram/transfer_session",
            credential="downstream",
            json=self._checked_body(TransferSessionBody, fields),
            result_processor=response_parser(TransferSessionResponse),
        )
