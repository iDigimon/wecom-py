"""企业微信 security.admin_oper_log 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse, UInt32, UInt64


class ListBody(TypedDict, total=False):
    """获取管理端操作日志的 JSON 业务字段.

    Attributes:
        start_time: 开始时间取值范围：不早于180天前，必填。
        end_time: 结束时间取值范围：大于start_time，小于当前时间。开始时间和结束时间之间的跨度不能超过7天，必填。
        oper_type: 要查询的操作类型。
        user_id: 成员标识，协议字段 userid。
        cursor: 分页游标，协议字段 cusor。
        limit: 最大记录数。不填默认最多获取400个记录取值范围：1 ~ 400`注意：不保证每次返回的数据刚好为指定limit` ，必须用返回的 `has_more` 判断是否继续请求。
    """

    start_time: Required[UInt64]
    end_time: Required[UInt64]
    oper_type: UInt32
    user_id: Annotated[str, Field(alias="userid")]
    cursor: Annotated[str, Field(alias="cusor")]
    limit: Annotated[int, Field(ge=0, le=400)]


class ListResponse(StatusResponse):
    """获取管理端操作日志的返回字段.

    Attributes:
        has_more: 是否还有下一页。
        next_cursor: 下一页的分页游标。
        record_list: 记录列表。
    """

    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    next_cursor: Optional[str] = Field(None, description="下一页的分页游标")
    record_list: Optional[list[JSONObject]] = Field(None, description="记录列表")
