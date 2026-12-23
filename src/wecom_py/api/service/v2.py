"""企业微信 service.v2 接口."""

from ...core.models import JSONValue
from ...core.responses import response_parser
from ...models.service.service import GetPermanentCodeRequestBody
from ...models.service.v2 import (
    GetAuthInfoResponse,
    GetPermanentCodeResponse,
)
from .. import WorkAPI


class V2API(WorkAPI):
    """企业微信 service.v2 资源."""

    def get_auth_info(self) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info.

        该接口用于查询授权企业的应用授权信息。

        https://developer.work.weixin.qq.com/document/path/100779

        Returns:
            GetAuthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        client = self.client._require_role("third-party")
        return self._request(
            "POST",
            "/cgi-bin/service/v2/get_auth_info",
            json=client._corp_authorization(),
            credential="suite",
            result_processor=response_parser(GetAuthInfoResponse),
        )

    def get_permanent_code(
        self, *, auth_code: str, **fields: JSONValue
    ) -> GetPermanentCodeResponse:
        """接口英文名：get_permanent_code.

        该接口用于通过临时授权码换取企业永久授权码及授权信息。

        https://developer.work.weixin.qq.com/document/path/100776

        Args:
            auth_code: 企业完成授权后供服务商换取永久授权码的临时授权码。
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            GetPermanentCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/v2/get_permanent_code",
            json=self._checked_body(
                GetPermanentCodeRequestBody, {"auth_code": auth_code, **fields}
            ),
            credential="suite",
            result_processor=response_parser(GetPermanentCodeResponse),
        )
