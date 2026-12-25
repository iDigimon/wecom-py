"""企业微信 meeting.waiting_room 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class GetCurrentUserListBody(TypedDict, total=False):
    """获取实时等候室成员列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        limit: 分页大小，默认10，最大50。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    limit: Annotated[int, Field(le=50)]
    cursor: str


class GetCurrentUserListResponse(StatusResponse):
    """获取实时等候室成员列表的返回字段.

    Attributes:
        has_more: 是否还有未拉取的成员列表。
        next_cursor: 当has_more=true时有值，下次请求将该字段赋值给cursor字段。
        user_list: 等候室人员对象数组。
    """

    has_more: Optional[bool] = Field(None, description="是否还有未拉取的成员列表")
    next_cursor: Optional[str] = Field(
        None, description="当has_more=true时有值，下次请求将该字段赋值给cursor字段"
    )
    user_list: Optional[list[JSONObject]] = Field(
        None, description="等候室人员对象数组"
    )


class GetUserListBody(TypedDict, total=False):
    """获取等候室成员记录的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        limit: 分页大小，默认20，最大50。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    limit: Annotated[int, Field(le=50)]
    cursor: str


class GetUserListResponse(StatusResponse):
    """获取等候室成员记录的返回字段.

    Attributes:
        has_more: 是否还有更多成员列表。
        next_cursor: 当has_more=true时有值，下次请求将该字段赋值给cursor字段。
        user_list: 等候室中的用户列表。
    """

    has_more: Optional[bool] = Field(None, description="是否还有更多成员列表")
    next_cursor: Optional[str] = Field(
        None, description="当has_more=true时有值，下次请求将该字段赋值给cursor字段"
    )
    user_list: Optional[list[JSONObject]] = Field(None, description="user_list")
