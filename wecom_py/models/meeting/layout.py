"""企业微信 meeting.layout 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields, UInt32
from ...core.models import StatusResponse as StatusResponse
from .seating import LayoutPage, ScreenLayout


class LayoutImage(RequestFields, total=False):
    """会议布局背景图.

    Attributes:
        image_md5: 背景文件的 MD5 摘要。
        image_url: 背景图地址。
    """

    image_md5: str
    image_url: str


class AddBackgroundBody(TypedDict, total=False):
    """添加会议背景的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        image_list: 图片对象列表，必填。
        default_image_order: 图片列表中会议需要使用的背景图片序号，从1开始计数。不填默认为1。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    image_list: Required[list[LayoutImage]]
    default_image_order: UInt32


class AddBackgroundResponse(StatusResponse):
    """添加会议背景的返回字段.

    Attributes:
        selected_background_id: 会议应用的背景 ID。
        background_list: 背景对象列表，详见Background。
    """

    selected_background_id: Optional[str] = Field(None, description="会议应用的背景 ID")
    background_list: Optional[list[JSONObject]] = Field(
        None, description="背景对象列表，详见Background"
    )


class AddBody(TypedDict, total=False):
    """添加会议基础布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        layout_list: 布局对象列表，必填。
        default_layout_order: 布局列表中会议需要应用的布局序号，从1开始计数（首次添加时若该参数不送，则默认选中第一个布局作为会议应用的布局）。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_list: Required[list[ScreenLayout]]
    default_layout_order: UInt32


class AddResponse(StatusResponse):
    """添加会议基础布局的返回字段.

    Attributes:
        selected_layout_id: 会议应用的布局 ID。
        layout_list: 布局对象列表，详见**LayoutResponse。
    """

    selected_layout_id: Optional[str] = Field(None, description="会议应用的布局 ID")
    layout_list: Optional[list[JSONObject]] = Field(
        None, description="布局对象列表，详见**LayoutResponse"
    )


class BatchDeleteBackgroundBody(TypedDict, total=False):
    """批量删除会议背景的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        background_id_list: 背景 ID 列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    background_id_list: Required[list[str]]


class DeleteBackgroundBody(TypedDict, total=False):
    """删除会议背景的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        background_id: 背景 ID，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    background_id: Required[str]


class ListBackgroundBody(TypedDict, total=False):
    """获取会议背景列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class ListBackgroundResponse(StatusResponse):
    """获取会议背景列表的返回字段.

    Attributes:
        selected_background_id: 会议应用的背景 ID。
        background_list: 背景对象列表，详见Background。
    """

    selected_background_id: Optional[str] = Field(None, description="会议应用的背景 ID")
    background_list: Optional[list[JSONObject]] = Field(
        None, description="背景对象列表，详见Background"
    )


class ListTemplateResponse(StatusResponse):
    """获取布局模板列表的返回字段.

    Attributes:
        layout_template_list: 布局模板对象列表。
    """

    layout_template_list: Optional[list[JSONObject]] = Field(
        None, description="布局模板对象列表"
    )


class SetDefaultBackgroundBody(TypedDict, total=False):
    """设置会议默认背景的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        selected_background_id: 会议应用的背景 ID（若送空""，则表示恢复成会议默认的黑色背景），必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    selected_background_id: Required[str]


class SetDefaultBody(TypedDict, total=False):
    """设置会议默认布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        selected_layout_id: 会议应用的布局 ID（若送空""，表示恢复成会议自带的默认原始布局），必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    selected_layout_id: Required[str]


class UpdateBody(TypedDict, total=False):
    """修改会议基础布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        layout_id: 布局 ID，必填。
        page_list: 布局对象列表，必填。
        enable_set_default: 是否设置为会议应用的布局，默认不设置。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    layout_id: Required[str]
    page_list: Required[list[LayoutPage]]
    enable_set_default: bool
