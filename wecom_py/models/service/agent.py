"""第三方应用管理的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, StatusResponse


class GetAdminListBody(TypedDict, total=False):
    """获取应用的管理员列表的 JSON 业务字段.

    Attributes:
        auth_corp_id: 授权方corpid，协议字段 auth_corpid，必填。
        agent_id: 企业应用标识，协议字段 agentid，必填。
    """

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    agent_id: Required[Annotated[int, Field(alias="agentid")]]


class GetAdminListResponse(StatusResponse):
    """获取应用的管理员列表的返回字段.

    Attributes:
        admin: 应用的管理员列表（不包括外部管理员），成员授权模式下，不返回管理员。
    """

    admin: Optional[list[JSONObject]] = Field(
        None,
        description="应用的管理员列表（不包括外部管理员），成员授权模式下，不返回管理员",
    )


class GetAppQrCodeOptions(TypedDict, total=False):
    """请求二维码图片或地址时的可选参数.

    Attributes:
        app_id: 第三方应用id，单应用不需要该参数，多应用旧套件才需要传该参数。若不传默认为1，协议字段 appid。
        state: state值，用于区分不同的安装渠道，可以填写a-zA-Z0-9，长度不可超过32个字节，默认为空。扫应用带参二维码授权安装后，接口会返回该state值。
        style: 应用二维码样式。
    """

    app_id: Annotated[int, Field(alias="appid")]
    state: str
    style: int


class GetAppQrCodeBody(GetAppQrCodeOptions, total=False):
    """获取应用二维码的 JSON 业务字段.

    Attributes:
        result_type: 结果返回方式，默认为返回二维码图片buffer。1：二维码图片buffer，2：二维码图片url。
    """

    result_type: IntOption[Literal[1, 2]]


class GetAppQrCodeRequestBody(GetAppQrCodeBody):
    """Get App Qr Code Request Body 字段.

    Attributes:
        suite_id: 第三方应用id（即ww或wx开头的suiteid）。
    """

    suite_id: str


class GetAppQrCodeResponse(StatusResponse):
    """请求二维码图片地址时的返回结果.

    Attributes:
        qr_code: 通过下载域名校验的二维码图片地址，协议字段 qrcode。
    """

    qr_code: str = Field(alias="qrcode", min_length=1)
