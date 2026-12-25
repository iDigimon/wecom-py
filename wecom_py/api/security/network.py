"""企业微信域名与服务器 IP 地址接口."""

from ...core.responses import response_parser
from ...models.security.network import (
    GetApiDomainIpResponse,
    GetCallbackIpResponse,
    GetServerDomainIpResponse,
)
from .. import WorkAPI


class NetworkAPI(WorkAPI):
    """查询企业微信域名和接口、回调服务器的 IP 地址."""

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
            allow_retry=True,
            result_processor=response_parser(GetApiDomainIpResponse),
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
            allow_retry=True,
            result_processor=response_parser(GetCallbackIpResponse),
        )

    def get_server_domain_ip(self) -> GetServerDomainIpResponse:
        """接口英文名：get_server_domain_ip.

        该接口用于获取企业微信域名IP信息。

        https://developer.work.weixin.qq.com/document/path/100079

        Returns:
            GetServerDomainIpResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/security/get_server_domain_ip",
            allow_retry=True,
            identities=("self-built",),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetServerDomainIpResponse),
        )
