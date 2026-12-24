"""企业微信 service.auth 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.query import BoundedCodeParams
from ...models.service.auth import (
    GetUserDetail3rdBody,
    GetUserDetail3rdResponse,
    GetUserInfo3rdResponse,
)
from .. import WorkAPI


class AuthAPI(WorkAPI):
    """企业微信 service.auth 资源."""

    def get_user_detail_3rd(
        self, **fields: Unpack[GetUserDetail3rdBody]
    ) -> GetUserDetail3rdResponse:
        """接口英文名：getuserdetail3rd.

        该接口用于获取访问用户敏感信息。

        https://developer.work.weixin.qq.com/document/path/91122

        Args:
            **fields: GetUserDetail3rdBody 定义的关键字参数。
                user_ticket: 必填。成员票据。

        Returns:
            GetUserDetail3rdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/auth/getuserdetail3rd",
            json=self._checked_body(GetUserDetail3rdBody, fields),
            credential="suite",
            result_processor=response_parser(GetUserDetail3rdResponse),
        )

    def get_user_info_3rd(self, *, code: str) -> GetUserInfo3rdResponse:
        """接口英文名：getuserinfo3rd.

        该接口用于获取访问用户身份。

        https://developer.work.weixin.qq.com/document/path/91121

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
            "/cgi-bin/service/auth/getuserinfo3rd",
            params=BoundedCodeParams(code=code).to_payload(),
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetUserInfo3rdResponse),
        )
