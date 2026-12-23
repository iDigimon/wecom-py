"""企业微信 corp 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import JSONValue
from ..core.models import StatusResponse as StatusResponse


class GetJoinQrCodeResponse(StatusResponse):
    """获取加入企业二维码的返回字段.

    Attributes:
        join_qr_code: 二维码链接，有效期7天，协议字段 join_qrcode。
    """

    join_qr_code: JSONValue = Field(
        None, alias="join_qrcode", description="二维码链接，有效期7天"
    )


class GetOpenIdMigrationResponse(StatusResponse):
    """代开发应用查询迁移状态的返回字段.

    Attributes:
        migration_info: 标识迁移信息。
    """

    migration_info: JSONValue = Field(None, description="migration_info")


class GetApprovalDataBody(TypedDict, total=False):
    """获取审批数据（旧）的 JSON 业务字段.

    Attributes:
        start_time: 获取审批记录的开始时间。Unix时间戳，协议字段 starttime，必填。
        end_time: 获取审批记录的结束时间。Unix时间戳，协议字段 endtime，必填。
        next_sp_num: 第一个拉取的审批单号，不填从该时间段的第一个审批单拉取，协议字段 next_spnum。
    """

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    next_sp_num: Annotated[int, Field(alias="next_spnum")]


class GetApprovalDataResponse(StatusResponse):
    """获取审批数据（旧）的返回字段.

    Attributes:
        count: 拉取的审批单个数，最大值为100，当total参数大于100时，可运用next_spnum参数进行多次拉取。
        total: 时间段内的总审批单个数。
        next_sp_num: 拉取列表的最后一个审批单号，协议字段 next_spnum。
        data: 符合查询条件的审批数据。
    """

    count: JSONValue = Field(
        None,
        description="拉取的审批单个数，最大值为100，当total参数大于100时，可运用next_spnum参数进行多次拉取",
    )
    total: JSONValue = Field(None, description="时间段内的总审批单个数")
    next_sp_num: JSONValue = Field(
        None, alias="next_spnum", description="拉取列表的最后一个审批单号"
    )
    data: JSONValue = Field(None, description="data")


class GetOpenApprovalDataBody(TypedDict, total=False):
    """查询应用审批单的当前状态的 JSON 业务字段.

    Attributes:
        third_no: 审批单号，由开发者自行定义，不可重复，协议字段 thirdNo，必填。
    """

    third_no: Required[Annotated[str, Field(alias="thirdNo")]]


class GetOpenApprovalDataResponse(StatusResponse):
    """查询应用审批单的当前状态的返回字段.

    Attributes:
        data: 符合查询条件的审批数据。
    """

    data: JSONValue = Field(None, description="data")


class ApplyMassCallTicketResponse(StatusResponse):
    """大批量调用凭据.

    Attributes:
        mass_call_ticket: 大批量调用凭据。
    """

    mass_call_ticket: Optional[str] = Field(None, description="大批量调用凭据")
