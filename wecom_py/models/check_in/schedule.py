"""打卡排班的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields, StatusResponse, UInt32


class ShiftAssignment(RequestFields, total=False):
    """单个成员的排班项.

    Attributes:
        userid: 必填。成员 UserID。
        day: 必填。月份中的日期。
        schedule_id: 必填。班次标识。
    """

    userid: Required[str]
    day: Required[int]
    schedule_id: Required[int]


class GetCheckInScheduleListBody(TypedDict, total=False):
    """获取打卡人员排班信息的 JSON 业务字段.

    Attributes:
        start_time: 获取排班信息的开始时间。Unix时间戳，协议字段 starttime，必填。
        end_time: 获取排班信息的结束时间。Unix时间戳（与starttime跨度不超过一个月），协议字段 endtime，必填。
        user_id_list: 需要获取排班信息的用户列表（不超过100个），协议字段 useridlist，必填。
    """

    start_time: Required[Annotated[UInt32, Field(alias="starttime")]]
    end_time: Required[Annotated[UInt32, Field(alias="endtime")]]
    user_id_list: Required[
        Annotated[list[str], Field(alias="useridlist", max_length=100)]
    ]


class GetCheckInScheduleListResponse(StatusResponse):
    """获取打卡人员排班信息的返回字段.

    Attributes:
        schedule_list: 排班表信息。
    """

    schedule_list: Optional[list[JSONObject]] = Field(None, description="排班表信息")


class SetCheckInScheduleListBody(TypedDict, total=False):
    """为打卡人员排班的 JSON 业务字段.

    Attributes:
        group_id: 打卡规则的规则id，可通过“获取打卡规则”、“获取打卡数据”、“获取打卡人员排班信息”等相关接口获取，协议字段 groupid，必填。
        items: 排班表信息，必填。
        year_month: 排班表月份，格式为年月，如202011，协议字段 yearmonth，必填。
    """

    group_id: Required[Annotated[int, Field(alias="groupid")]]
    items: Required[list[ShiftAssignment]]
    year_month: Required[Annotated[int, Field(alias="yearmonth")]]
