"""企业微信 service.customer_acquisition 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class GetBillListBody(TypedDict, total=False):
    """获取代支付流水的 JSON 业务字段.

    Attributes:
        begin_time: 流水记录开始时间，必填。
        end_time: 流水记录结束时间，必填。
        auth_corp_id: 授权企业corpid，协议字段 auth_corpid，必填。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，默认值100，最大不超过1000。
    """

    begin_time: Required[int]
    end_time: Required[int]
    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    cursor: str
    limit: Annotated[int, Field(le=1000)]


class GetBillListResponse(StatusResponse):
    """获取代支付流水的返回字段.

    Attributes:
        next_cursor: 分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段。
        bill_list: 代支付流水记录列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，在下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则不返回该字段",
    )
    bill_list: Optional[list[JSONObject]] = Field(
        None, description="代支付流水记录列表"
    )
