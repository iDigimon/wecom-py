"""企业微信 oa.schedule 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class AddAttendeesBody(TypedDict, total=False):
    """新增日程参与者的 JSON 业务字段.

    Attributes:
        schedule_id: 日程ID。创建日程时返回的ID，必填。
        attendees: 日程参与者列表。累计最多支持1000人。
    """

    schedule_id: Required[str]
    attendees: list[JSONObject]


class AddBody(TypedDict, total=False):
    """创建日程的 JSON 业务字段.

    Attributes:
        schedule: 日程信息，必填。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    schedule: Required[JSONObject]
    agent_id: Annotated[int, Field(alias="agentid")]


class AddResponse(StatusResponse):
    """创建日程的返回字段.

    Attributes:
        schedule_id: 日程ID。
    """

    schedule_id: JSONValue = Field(None, description="日程ID")


class DelAttendeesBody(TypedDict, total=False):
    """删除日程参与者的 JSON 业务字段.

    Attributes:
        schedule_id: 日程ID。创建日程时返回的ID，必填。
        attendees: 日程参与者列表，最多可添加1000人。
    """

    schedule_id: Required[str]
    attendees: list[JSONObject]


class DelBody(TypedDict, total=False):
    """取消日程的 JSON 业务字段.

    Attributes:
        schedule_id: 日程ID，必填。
        op_mode: 周期日程的操作范围。
        op_start_time: 本次操作开始生效的日程时间。
    """

    schedule_id: Required[str]
    op_mode: int
    op_start_time: int


class GetBody(TypedDict, total=False):
    """获取日程的 JSON 业务字段.

    Attributes:
        schedule_id_list: 日程ID列表。一次最多拉取1000条，必填。
    """

    schedule_id_list: Required[list[str]]


class GetByCalendarBody(TypedDict, total=False):
    """获取日历下的日程列表的 JSON 业务字段.

    Attributes:
        cal_id: 日历ID，必填。
        offset: 分页，偏移量, 默认为0。
        limit: 分页，预期请求的数据量，默认为500，取值范围 1 ~ 1000。
    """

    cal_id: Required[str]
    offset: int
    limit: int


class GetByCalendarResponse(StatusResponse):
    """获取日历下的日程列表的返回字段.

    Attributes:
        schedule_list: 日程列表。
    """

    schedule_list: JSONValue = Field(None, description="日程列表")


class GetResponse(StatusResponse):
    """获取日程的返回字段.

    Attributes:
        schedule_list: 日程列表。
    """

    schedule_list: JSONValue = Field(None, description="日程列表")


class UpdateBody(TypedDict, total=False):
    """更新日程的 JSON 业务字段.

    Attributes:
        schedule: 日程信息，必填。
        op_mode: 周期日程的操作范围。
        op_start_time: 本次操作开始生效的日程时间。
        skip_attendees: 是否保留现有参与人。
    """

    schedule: Required[JSONObject]
    op_mode: int
    op_start_time: int
    skip_attendees: int


class UpdateResponse(StatusResponse):
    """更新日程后返回的日程信息.

    Attributes:
        schedule_id: 部分更新重复日程时生成的新日程 ID。
    """

    schedule_id: Optional[str] = Field(
        None, description="部分更新重复日程时生成的新日程 ID"
    )
