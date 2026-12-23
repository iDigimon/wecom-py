"""企业微信 oa.calendar 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """创建日历的 JSON 业务字段.

    Attributes:
        calendar: 日历信息，必填。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    calendar: Required[JSONObject]
    agent_id: Annotated[int, Field(alias="agentid")]


class AddResponse(StatusResponse):
    """创建日历的返回字段.

    Attributes:
        cal_id: 日历ID。
    """

    cal_id: JSONValue = Field(None, description="日历ID")


class DelBody(TypedDict, total=False):
    """删除日历的 JSON 业务字段.

    Attributes:
        cal_id: 日历ID，必填。
    """

    cal_id: Required[str]


class GetBody(TypedDict, total=False):
    """获取日历的 JSON 业务字段.

    Attributes:
        cal_id_list: 日历ID列表，调用创建日历接口后获得。一次最多可获取1000条，必填。
    """

    cal_id_list: Required[list[str]]


class GetResponse(StatusResponse):
    """获取日历的返回字段.

    Attributes:
        calendar_list: 日历列表。
    """

    calendar_list: JSONValue = Field(None, description="日历列表")


class UpdateBody(TypedDict, total=False):
    """更新日历的 JSON 业务字段.

    Attributes:
        calendar: 日历信息，必填。
        skip_public_range: 是否保留现有日历公开范围。
    """

    calendar: Required[JSONObject]
    skip_public_range: int
