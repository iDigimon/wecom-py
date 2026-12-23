"""企业微信 service.v2 数据模型."""

from pydantic import Field

from ...core.models import JSONValue, StatusResponse


class GetAuthInfoResponse(StatusResponse):
    """查询授权企业的应用授权信息的返回字段.

    Attributes:
        dealer_corp_info: 代理服务商企业信息。
        auth_corp_info: 授权方企业信息。
        auth_info: 授权信息。
    """

    dealer_corp_info: JSONValue = Field(None, description="代理服务商企业信息")
    auth_corp_info: JSONValue = Field(None, description="授权方企业信息")
    auth_info: JSONValue = Field(None, description="授权信息")


class GetPermanentCodeResponse(StatusResponse):
    """用临时授权码换取企业永久授权码及授权信息的返回字段.

    Attributes:
        permanent_code: 企业微信永久授权码,最长为512字节。
        auth_corp_info: 授权方企业信息。
        auth_user_info: 授权管理员的信息，可能不返回。
        register_code_info: 推广二维码安装相关信息，扫推广二维码安装时返回。
        state: 安装应用时，扫码或者授权链接中带的state值。
    """

    permanent_code: JSONValue = Field(
        None, description="企业微信永久授权码,最长为512字节"
    )
    auth_corp_info: JSONValue = Field(None, description="授权方企业信息")
    auth_user_info: JSONValue = Field(None, description="授权管理员的信息，可能不返回")
    register_code_info: JSONValue = Field(
        None, description="推广二维码安装相关信息，扫推广二维码安装时返回"
    )
    state: JSONValue = Field(
        None, description="安装应用时，扫码或者授权链接中带的state值"
    )
