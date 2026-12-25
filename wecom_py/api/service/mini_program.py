"""企业微信 service.mini_program 接口."""

from ...core.responses import response_parser
from ...models.query import JsCodeToSessionParams
from ...models.service.mini_program import JsCodeToSessionResponse
from .. import WorkAPI


class MiniProgramAPI(WorkAPI):
    """企业微信 service.mini_program 资源."""

    def js_code_to_session(self, *, js_code: str) -> JsCodeToSessionResponse:
        """接口英文名：code2Session.

        该接口用于通过小程序临时登录码换取用户身份和会话密钥。

        https://developer.work.weixin.qq.com/document/path/92423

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
            "/cgi-bin/service/miniprogram/jscode2session",
            allow_retry=False,
            params=JsCodeToSessionParams(js_code=js_code).to_payload(),
            credential="suite",
            result_processor=response_parser(JsCodeToSessionResponse),
        )
