"""企业微信 oa.calendar 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, JSONObject, RequestFields
from ...core.models import StatusResponse as StatusResponse


class CalendarShare(RequestFields, total=False):
    """日历共享对象.

    Attributes:
        userid: 成员 UserID。
        permission: 共享权限。
    """

    userid: str
    permission: int


class CalendarRange(RequestFields, total=False):
    """日历公开范围.

    Attributes:
        userids: 成员 UserID 列表。
        partyids: 部门标识列表。
    """

    userids: list[str]
    partyids: list[int]


class Calendar(RequestFields, total=False):
    """日历信息.

    Attributes:
        cal_id: 更新时传入的日历标识。
        admins: 管理员 UserID 列表。
        set_as_default: 是否设为默认日历。
        summary: 日历名称。
        color: 日历颜色。
        description: 日历说明。
        shares: 共享对象列表。
        is_public: 是否公开。
        public_range: 可见范围。
        is_corp_calendar: 是否为企业日历。
    """

    cal_id: str
    admins: list[str]
    set_as_default: BinaryFlag
    summary: str
    color: str
    description: str
    shares: list[CalendarShare]
    is_public: BinaryFlag
    public_range: CalendarRange
    is_corp_calendar: BinaryFlag


class AddBody(TypedDict, total=False):
    """创建日历的 JSON 业务字段.

    Attributes:
        calendar: 日历信息，必填。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    calendar: Required[Calendar]
    agent_id: Annotated[int, Field(alias="agentid")]


class AddResponse(StatusResponse):
    """创建日历的返回字段.

    Attributes:
        cal_id: 日历ID。
    """

    cal_id: Optional[str] = Field(None, description="日历ID")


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

    cal_id_list: Required[Annotated[list[str], Field(max_length=1000)]]


class GetResponse(StatusResponse):
    """获取日历的返回字段.

    Attributes:
        calendar_list: 日历列表。
    """

    calendar_list: Optional[list[JSONObject]] = Field(None, description="日历列表")


class UpdateBody(TypedDict, total=False):
    """更新日历的 JSON 业务字段.

    Attributes:
        calendar: 日历信息，必填。
        skip_public_range: 是否保留现有日历公开范围。
    """

    calendar: Required[Calendar]
    skip_public_range: int
