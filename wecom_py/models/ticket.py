"""企业及应用签名票据的数据模型."""

from typing import Optional

from pydantic import Field, StrictInt

from ..core.models import StatusResponse


class GetJsApiTicketResponse(StatusResponse):
    """获取企业的 JS-SDK 签名票据的返回字段.

    Attributes:
        ticket: 生成签名所需的 jsapi_ticket，最长为512字节。
        expires_in: 凭证的有效时间（秒）。
    """

    ticket: Optional[str] = Field(
        None, description="生成签名所需的 jsapi_ticket，最长为512字节"
    )
    expires_in: Optional[StrictInt] = Field(None, description="凭证的有效时间（秒）")


class GetResponse(StatusResponse):
    """按类型获取应用 JS-SDK 或微信卡券签名票据的返回字段.

    Attributes:
        ticket: 生成签名所需的 jsapi_ticket，最长为512字节。
        expires_in: 凭证的有效时间（秒）。
    """

    ticket: Optional[str] = Field(
        None, description="生成签名所需的 jsapi_ticket，最长为512字节"
    )
    expires_in: Optional[StrictInt] = Field(None, description="凭证的有效时间（秒）")
