"""企业微信 cgi_bin 接口."""

from typing_extensions import Unpack

from ..core.models import AccessTokenResponse
from ..core.responses import response_parser
from ..models.cgi_bin import (
    GetApiDomainIpResponse,
    GetCallbackIpResponse,
    GetJsApiTicketResponse,
    GetLaunchCodeBody,
    GetLaunchCodeResponse,
)
from ..models.query import CorpTokenParams
from . import WorkAPI


class CgiBinAPI(WorkAPI):
    """企业微信 cgi_bin 资源."""

    def get_api_domain_ip(self) -> GetApiDomainIpResponse:
        """接口英文名：get_api_domain_ip.

        该接口用于获取企业微信接口IP段。

        https://developer.work.weixin.qq.com/document/path/92520

        Returns:
            GetApiDomainIpResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/get_api_domain_ip",
            result_processor=response_parser(GetApiDomainIpResponse),
        )

    def get_js_api_ticket(self) -> GetJsApiTicketResponse:
        """接口英文名：get_jsapi_ticket.

        该接口用于获取企业的 JS-SDK 签名票据。

        https://developer.work.weixin.qq.com/document/path/90506

        Returns:
            GetJsApiTicketResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/get_jsapi_ticket",
            result_processor=response_parser(GetJsApiTicketResponse),
        )

    def get_launch_code(
        self, **fields: Unpack[GetLaunchCodeBody]
    ) -> GetLaunchCodeResponse:
        """接口英文名：get_launch_code.

        该接口用于打开个人聊天窗口schema。

        https://developer.work.weixin.qq.com/document/path/94345

        Args:
            **fields: GetLaunchCodeBody 定义的关键字参数。
                operator_user_id: 必填。当前操作者的userid，协议字段 operator_userid。
                single_chat: 必填。参数数据结构体。须含 userid。

        Returns:
            GetLaunchCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/get_launch_code",
            json=self._checked_body(GetLaunchCodeBody, fields),
            result_processor=response_parser(GetLaunchCodeResponse),
        )

    def get_callback_ip(self) -> GetCallbackIpResponse:
        """接口英文名：getcallbackip.

        该接口用于获取企业微信回调服务器的 IP 段。

        https://developer.work.weixin.qq.com/document/path/92521

        Returns:
            GetCallbackIpResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/getcallbackip",
            result_processor=response_parser(GetCallbackIpResponse),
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
            params=CorpTokenParams(
                corp_id=self.client._require_credential("app_id"),
                corp_secret=self.client._require_credential("secret_id"),
            ).to_payload(),
            credential=None,
            allow_retry=False,
            result_processor=response_parser(AccessTokenResponse),
        )
