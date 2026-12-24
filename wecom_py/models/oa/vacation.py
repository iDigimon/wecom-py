"""企业微信 oa.vacation 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, UInt32
from ...core.models import StatusResponse as StatusResponse


class GetCorpConfResponse(StatusResponse):
    """获取企业假期管理配置的返回字段.

    Attributes:
        lists: 假期列表。
    """

    lists: Optional[list[JSONObject]] = Field(None, description="假期列表")


class GetUserVacationQuotaBody(TypedDict, total=False):
    """获取成员假期余额的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetUserVacationQuotaResponse(StatusResponse):
    """获取成员假期余额的返回字段.

    Attributes:
        lists: 假期列表。
    """

    lists: Optional[list[JSONObject]] = Field(None, description="假期列表")


class SetOneUserQuotaBody(TypedDict, total=False):
    """修改成员假期余额的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        vacation_id: 假期id，必填。
        left_duration: 设置的假期余额,单位为秒不能大于1000天或24000小时，当假期时间刻度为按小时请假时，必须为360整倍数，即0.1小时整倍数，按天请假时，必须为8640整倍数，即0.1天整倍数，协议字段 leftduration，必填。
        time_attr: 假期时间刻度：0-按天请假；1-按小时请假 主要用于校验，必须等于企业假期管理配置中设置的假期时间刻度类型，必填。
        remarks: 修改备注，用于显示在假期余额的修改记录当中，可对修改行为作说明，不超过200字符。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    vacation_id: Required[UInt32]
    left_duration: Required[Annotated[UInt32, Field(alias="leftduration")]]
    time_attr: Required[UInt32]
    remarks: Annotated[str, Field(max_length=200)]
