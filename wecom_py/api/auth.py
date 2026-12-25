"""企业应用凭据与访问用户身份接口."""

from typing_extensions import Unpack

from ..core.models import AccessTokenResponse
from ..core.responses import response_parser
from ..models.auth import (
    GetTfaInfoBody,
    GetTfaInfoResponse,
    GetUserDetailBody,
    GetUserDetailResponse,
    GetUserInfoResponse,
)
from ..models.query import BoundedCodeParams, CorpTokenParams
from . import WorkAPI


class AuthAPI(WorkAPI):
    """获取企业应用凭据并查询访问用户身份."""

    def get_tfa_info(self, **fields: Unpack[GetTfaInfoBody]) -> GetTfaInfoResponse:
        """接口英文名：get_tfa_info.

        该接口用于获取用户二次验证信息。

        仅通讯录同步或自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/99499

        Args:
            **fields: GetTfaInfoBody 定义的关键字参数。
                code: 必填。用户进入二次验证页面时，企业微信颁发的code`每次成员授权带上的code将不一样，code只能使用一次，
                    5分钟未被使用自动过期`。

        Returns:
            GetTfaInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/auth/get_tfa_info",
            identities=("self-built", "contacts"),
            json=self._checked_body(GetTfaInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetTfaInfoResponse),
        )

    def get_token(self) -> AccessTokenResponse:
        """接口英文名：gettoken.

        该接口用于获取当前企业应用的接口调用凭据。

        https://developer.work.weixin.qq.com/document/path/91039

        Returns:
            AccessTokenResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        self.client._require_role("self-built", "customized")
        return self._request(
            "GET",
            "/cgi-bin/gettoken",
            identities=("self-built", "customized", "contacts"),
            params=CorpTokenParams(
                corp_id=self.client._require_credential("corp_id"),
                corp_secret=self.client._require_credential("secret"),
            ).to_payload(),
            credential=None,
            allow_retry=False,
            result_processor=response_parser(AccessTokenResponse),
        )

    def get_user_detail(
        self, **fields: Unpack[GetUserDetailBody]
    ) -> GetUserDetailResponse:
        """接口英文名：getuserdetail.

        该接口用于获取访问用户敏感信息。

        https://developer.work.weixin.qq.com/document/path/95833

        Args:
            **fields: GetUserDetailBody 定义的关键字参数。
                user_ticket: 必填。成员票据。

        Returns:
            GetUserDetailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/auth/getuserdetail",
            json=self._checked_body(GetUserDetailBody, fields),
            result_processor=response_parser(GetUserDetailResponse),
        )

    def get_user_info(self, *, code: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo.

        该接口用于获取访问用户身份。

        https://developer.work.weixin.qq.com/document/path/91023

        Args:
            code: 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/auth/getuserinfo",
            params=BoundedCodeParams(code=code).to_payload(),
            allow_retry=False,
            result_processor=response_parser(GetUserInfoResponse),
        )
