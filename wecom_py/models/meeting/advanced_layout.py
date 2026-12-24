"""企业微信 meeting.advanced_layout 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields, UInt32
from ...core.models import StatusResponse as StatusResponse
from .seating import LayoutPage, ScreenLayout


class LayoutViewer(RequestFields, total=False):
    """布局的应用对象.

    Attributes:
        tmp_openid: 必填。参会者临时标识。
    """

    tmp_openid: Required[str]


class AddBody(TypedDict, total=False):
    """添加会议高级布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        layout_list: 布局对象列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_list: Required[list[ScreenLayout]]


class AddResponse(StatusResponse):
    """添加会议高级布局的返回字段.

    Attributes:
        layout_list: 布局对象列表，详见**LayoutResponse。
    """

    layout_list: Optional[list[JSONObject]] = Field(
        None, description="布局对象列表，详见**LayoutResponse"
    )


class ApplyBody(TypedDict, total=False):
    """设置高级布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        layout_id: 会议画面布局标识，必填。
        user_list: 用户列表对象数组。如果该字段为空，为会议设置高级自定义布局；如果该字段携带用户，则只为指定用户设置个性布局。单次最多支持20个用户。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_id: Required[str]
    user_list: list[LayoutViewer]


class BatchDeleteBody(TypedDict, total=False):
    """批量删除布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        layout_id_list: 布局 ID 列表，要删除的一个或多个布局 ID（最多支持20个）。当前正在应用的布局不能被删除，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_id_list: Required[Annotated[list[str], Field(max_length=20)]]


class GetUserLayoutBody(TypedDict, total=False):
    """获取用户布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        tmp_open_id: 被操作用户临时身份 ID，协议字段 tmp_openid，必填。
        instance_id: 参会设备实例标识，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    tmp_open_id: Required[Annotated[str, Field(alias="tmp_openid")]]
    instance_id: Required[UInt32]


class GetUserLayoutResponse(StatusResponse):
    """获取用户布局的返回字段.

    Attributes:
        selected_layout_id: 会议应用的布局 ID。
        layout_name: 布局名称。
        layout_type: 布局类型：。
        page_list: 布局单页对象列表，详见**LayoutPage。
    """

    selected_layout_id: Optional[str] = Field(None, description="会议应用的布局 ID")
    layout_name: Optional[str] = Field(None, description="布局名称")
    layout_type: Optional[int] = Field(None, description="布局类型：")
    page_list: Optional[list[JSONObject]] = Field(
        None, description="布局单页对象列表，详见**LayoutPage"
    )


class ListBody(TypedDict, total=False):
    """获取会议布局列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class ListResponse(StatusResponse):
    """获取会议布局列表的返回字段.

    Attributes:
        selected_layout_id: 会议应用的布局 ID。
        layout_list: 布局对象列表，详见**Layout。
    """

    selected_layout_id: Optional[str] = Field(None, description="会议应用的布局 ID")
    layout_list: Optional[list[JSONObject]] = Field(
        None, description="布局对象列表，详见**Layout"
    )


class UpdateBody(TypedDict, total=False):
    """修改会议高级布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        layout_id: 布局 ID，必填。
        layout_name: 布局名称。
        page_list: 布局单页对象列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_id: Required[str]
    layout_name: str
    page_list: Required[list[LayoutPage]]
