"""服务商登录与用户身份接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.query import BoundedCodeParams
from ...models.service.user import (
    GetLoginInfoBody,
    GetLoginInfoResponse,
    GetUserInfo3rdResponse,
)
from .. import WorkAPI


class UserAPI(WorkAPI):
    """查询服务商网站登录信息和访问用户身份."""

    def get_login_info(
        self, **fields: Unpack[GetLoginInfoBody]
    ) -> GetLoginInfoResponse:
        """接口英文名：get_login_info.

        该接口用于获取登录服务商网站的用户信息。

        使用服务商凭据，查询字段为 access_token。

        https://developer.work.weixin.qq.com/document/path/91125

        Args:
            **fields: GetLoginInfoBody 定义的关键字参数。
                auth_code: 必填。oauth2.0授权企业微信管理员登录产生的code，最长为512字节。只能使用一次，5分钟未被使用自动过期。

        Returns:
            GetLoginInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_login_info",
            json=self._checked_body(GetLoginInfoBody, fields),
            credential="provider",
            token_param="access_token",
            result_processor=response_parser(GetLoginInfoResponse),
        )

    def get_user_info_3rd(self, *, code: str) -> GetUserInfo3rdResponse:
        """接口英文名：getuserinfo3rd.

        该接口用于获取访问用户身份。

        https://developer.work.weixin.qq.com/document/path/91711

        Args:
            code: 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfo3rdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/service/getuserinfo3rd",
            params=BoundedCodeParams(code=code).to_payload(),
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetUserInfo3rdResponse),
        )
