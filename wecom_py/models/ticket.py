"""企业微信 ticket 数据模型."""

from pydantic import Field

from ..core.models import JSONValue, StatusResponse


class GetResponse(StatusResponse):
    """按类型获取应用 JS-SDK 或微信卡券签名票据的返回字段.

    Attributes:
        ticket: 生成签名所需的 jsapi_ticket，最长为512字节。
        expires_in: 凭证的有效时间（秒）。
    """

    ticket: JSONValue = Field(
        None, description="生成签名所需的 jsapi_ticket，最长为512字节"
    )
    expires_in: JSONValue = Field(None, description="凭证的有效时间（秒）")
