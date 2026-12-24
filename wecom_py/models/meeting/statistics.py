"""企业微信 meeting.statistics 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, StatusResponse


class GetStartListBody(TypedDict, total=False):
    """获取会议发起记录的 JSON 业务字段.

    Attributes:
        type: 查询会议记录，1 表示成功发起，2 表示因企业并发会议数达到上限而发起失败，必填。
        begin_time: 查询范围起始时间戳，单位为秒，必填。
        end_time: 查询范围结束时间戳，单位为秒，必填。
        limit: 每次拉取的数据量，默认值200，最大值1000。
        cursor: 用于分页查询的游标，由上一次调用返回，首次调用可不填。
    """

    type: Required[IntOption[Literal[1, 2]]]
    begin_time: Required[int]
    end_time: Required[int]
    limit: Annotated[int, Field(le=1000)]
    cursor: str


class GetStartListResponse(StatusResponse):
    """获取会议发起记录的返回字段.

    Attributes:
        next_cursor: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取。
        meeting_list: 发起会议成功或失败的记录信息，取决于请求中的type参数。
        has_more: 是否还有下一页。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取",
    )
    meeting_list: Optional[list[JSONObject]] = Field(
        None, description="发起会议成功或失败的记录信息，取决于请求中的type参数"
    )
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
