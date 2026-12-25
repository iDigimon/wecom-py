"""企业微信 todo 数据模型."""

from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import BinaryFlag, JSONObject, RequestFields
from ..core.models import StatusResponse as StatusResponse


class TodoAttendee(RequestFields, total=False):
    """待办参与人.

    Attributes:
        userid: 必填。成员 UserID。
        status: 处理状态。
    """

    userid: Required[str]
    status: int


class GetBody(TypedDict, total=False):
    """获取待办详情的 JSON 业务字段.

    Attributes:
        todo_id: 待办ID，必填。
    """

    todo_id: Required[str]


class GetResponse(StatusResponse):
    """获取待办详情的返回字段.

    Attributes:
        content: 待办内容。
        creator: 待办创建人ID。
        status: 待办状态。
        create_time: 待办创建时间戳。
        attendees: 参与人信息。
        end_time: 待办截止时间戳。
        reminders: 任务提醒设置。
    """

    content: Optional[str] = Field(None, description="待办内容")
    creator: Optional[str] = Field(None, description="待办创建人ID")
    status: Optional[int] = Field(None, description="待办状态")
    create_time: Optional[int] = Field(None, description="待办创建时间戳")
    attendees: Optional[list[JSONObject]] = Field(None, description="attendees")
    end_time: Optional[int] = Field(None, description="待办截止时间戳")
    reminders: Optional[list[JSONObject]] = Field(None, description="reminders")


class UpdateBody(TypedDict, total=False):
    """更新待办状态的 JSON 业务字段.

    Attributes:
        todo_id: 待办ID，必填。
        status: 待办整体状态。0 - 完成1 - 进行中。
        attendees: 待办参与人列表，最多支持20个参与人。可不传或传空数组；不传或为空时不修改参与人列表。
    """

    todo_id: Required[str]
    status: BinaryFlag
    attendees: list[TodoAttendee]
