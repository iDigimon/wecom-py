"""企业微信域名与服务器 IP 地址的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import JSONObject, StatusResponse


class GetApiDomainIpResponse(StatusResponse):
    """获取企业微信接口IP段的返回字段.

    Attributes:
        ip_list: 企业微信服务器IP段。
    """

    ip_list: Optional[list[str]] = Field(None, description="企业微信服务器IP段")


class GetCallbackIpResponse(StatusResponse):
    """获取企业微信回调服务器的 IP 段的返回字段.

    Attributes:
        ip_list: 企业微信服务器IP段。
    """

    ip_list: Optional[list[str]] = Field(None, description="企业微信服务器IP段")


class GetServerDomainIpResponse(StatusResponse):
    """获取企业微信域名IP信息的返回字段.

    Attributes:
        domain_list: 服务端域名列表。
        ip_list: 服务端 IP 地址列表。
    """

    domain_list: Optional[list[JSONObject]] = Field(None, description="domain_list")
    ip_list: Optional[list[JSONObject]] = Field(None, description="ip_list")
