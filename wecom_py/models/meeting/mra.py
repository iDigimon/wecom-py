"""企业微信 meeting.mra 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, RequestFields
from ...core.models import StatusResponse as StatusResponse


class MraParticipant(RequestFields, total=False):
    """会议中的硬件终端.

    Attributes:
        tmp_openid: 必填。终端参会时的临时标识。
    """

    tmp_openid: Required[str]


class HangUpBody(TypedDict, total=False):
    """挂断 MRA 呼叫的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        mra: 会议终端的接入信息。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    mra: MraParticipant


class QueryStatusBody(TypedDict, total=False):
    """获取 MRA 状态信息的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        tmp_open_id: 被查询成员临时身份 ID，协议字段 tmp_openid，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    tmp_open_id: Required[Annotated[str, Field(alias="tmp_openid")]]


class QueryStatusResponse(StatusResponse):
    """获取 MRA 状态信息的返回字段.

    Attributes:
        tmp_open_id: 被查询成员当场会议的成员临时 ID，协议字段 tmp_openid。
        instance_id: 被查询成员的终端设备类型：。
        user_role: 成员角色：。
        webinar_member_role: 网络研讨会成员角色：。
        ip: 成员的 IP 地址。
        name: 成员当前显示名称。
        audio_state: 麦克风状态：。
        video_state: 摄像头状态：。
        screen_shared_state: 屏幕共享状态：。
        default_layout: 当前成员的默认分屏设置：。
        raise_hands_state: 举手状态：。
    """

    tmp_open_id: Optional[str] = Field(
        None, alias="tmp_openid", description="被查询成员当场会议的成员临时 ID"
    )
    instance_id: Optional[int] = Field(None, description="被查询成员的终端设备类型：")
    user_role: Optional[int] = Field(None, description="成员角色：")
    webinar_member_role: Optional[int] = Field(None, description="网络研讨会成员角色：")
    ip: Optional[str] = Field(None, description="成员的 IP 地址")
    name: Optional[str] = Field(None, description="成员当前显示名称")
    audio_state: Optional[bool] = Field(None, description="麦克风状态：")
    video_state: Optional[bool] = Field(None, description="摄像头状态：")
    screen_shared_state: Optional[bool] = Field(None, description="屏幕共享状态：")
    default_layout: Optional[int] = Field(None, description="当前成员的默认分屏设置：")
    raise_hands_state: Optional[bool] = Field(None, description="举手状态：")


class SetDefaultLayoutBody(TypedDict, total=False):
    """切换 MRA 默认布局的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        default_layout: 成员默认分屏布局，1 等分，2 全屏，3 为 1+N，必填。
        default_no_video_user: 非视频参会者的显示方式，1 显示，2 隐藏，协议字段 default_novideo_user，必填。
        mra: 会议终端的接入信息。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    default_layout: Required[IntOption[Literal[1, 2, 3]]]
    default_no_video_user: Required[
        Annotated[IntOption[Literal[1, 2]], Field(alias="default_novideo_user")]
    ]
    mra: MraParticipant


class SetRaiseHandBody(TypedDict, total=False):
    """设置 MRA 举手或手放下的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        raise_hand: 传 True 让 MRA 设备举手，传 False 放下手，必填。
        mra: 会议终端的接入信息。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    raise_hand: Required[bool]
    mra: MraParticipant
