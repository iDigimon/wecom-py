"""企业信息与迁移的数据模型."""

from typing import Optional

from pydantic import Field

from ..core.models import JSONObject, StatusResponse


class GetJoinQrCodeResponse(StatusResponse):
    """获取加入企业二维码的返回字段.

    Attributes:
        join_qr_code: 二维码链接，有效期7天，协议字段 join_qrcode。
    """

    join_qr_code: Optional[str] = Field(
        None, alias="join_qrcode", description="二维码链接，有效期7天"
    )


class GetOpenIdMigrationResponse(StatusResponse):
    """代开发应用查询迁移状态的返回字段.

    Attributes:
        migration_info: 标识迁移信息。
    """

    migration_info: Optional[list[JSONObject]] = Field(
        None, description="migration_info"
    )


class ApplyMassCallTicketResponse(StatusResponse):
    """大批量调用凭据.

    Attributes:
        mass_call_ticket: 大批量调用凭据。
    """

    mass_call_ticket: Optional[str] = Field(None, description="大批量调用凭据")
