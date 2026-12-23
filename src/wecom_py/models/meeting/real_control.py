"""企业微信 meeting.real_control 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject
from ...core.models import StatusResponse as StatusResponse


class CloseScreenShareBody(TypedDict, total=False):
    """关闭成员屏幕共享的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        operated_user: 被操作对象，详见User，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    operated_user: Required[JSONObject]


class DismissBody(TypedDict, total=False):
    """结束会议的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        force_dismiss: 是否强制结束会议，默认值为1：0：不强制结束会议，会议中有参会者，则无法强制结束会议1 ：强制结束会议，会议中有参会者，也会强制结束会议。
        retrieve_code: 是否回收会议号，0 保留，1 回收。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    force_dismiss: int
    retrieve_code: int


class KickOutUsersBody(TypedDict, total=False):
    """移出成员的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        allow_rejoin: 是否允许再次入会：true:允许再次入会false：不允许，必填。
        operated_users: 被操作对象列表，详见User，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    allow_rejoin: Required[bool]
    operated_users: Required[list[JSONObject]]


class ManageWaitingRoomUsersBody(TypedDict, total=False):
    """管理等候室成员的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        operate_type: 操作类型。1：主持人将等候室成员移入会议2：主持人将会中成员移入等候室3：主持人将等候室成员移出等候室，必填。
        allow_rejoin: 移出成员后是否允许其再次加入会议（该字段对 MRA 设备不生效）：true：允许false：不允许**说明：**operate_type=3时才允许设置。
        operated_users: 被操作成员列表，详见User，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    operate_type: Required[int]
    allow_rejoin: bool
    operated_users: Required[list[JSONObject]]


class MuteUserBody(TypedDict, total=False):
    """静音成员的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        option: true：静音；false：解除静音，必填。
        operated_user: 被操作对象列表，详见User，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    option: Required[str]
    operated_user: Required[JSONObject]


class SetBody(TypedDict, total=False):
    """管理会中设置的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        mute_all: 是否全体静音：true：全体静音false：关闭全体静音。
        allow_unmute_self: 是否允许成员自己取消静音，请求参数 mute_all 必传，且 mute_all = true 时设置才生效。true：允许false：不允许。
        enable_enter_mute: 成员入会静音：0：关闭静音1：开启静音2：超过6人自动开启静音。
        meeting_locked: 是否锁定会议：true：锁定false：关闭锁定。
        hide_meeting_code_password: 隐藏会议号和密码：true：隐藏false：不隐藏。
        allow_chat: 允许参会者聊天设置：0：允许参会者自由聊天1：仅允许参会者公开聊天2：仅允许私聊主持人。
        allow_share_screen: 是否允许参会者发起屏幕共享：true：允许false：不允许。
        allow_external_user: 是否仅企业成员可入会：true：仅企业成员可入会false：不限制。
        play_ivr_on_join: 成员入会是否播放提示音：true：成员入会播放提示音：false：不播放。
        enable_waiting_room: 是否开启等候室：true：开启false：关闭。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    mute_all: bool
    allow_unmute_self: bool
    enable_enter_mute: int
    meeting_locked: bool
    hide_meeting_code_password: bool
    allow_chat: int
    allow_share_screen: bool
    allow_external_user: bool
    play_ivr_on_join: bool
    enable_waiting_room: bool


class SetCoHostBody(TypedDict, total=False):
    """管理联席主持人的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        action: 具体设置动作。true：设置联席主持人false：撤销联席主持人，必填。
        operated_user: 本次会中操作的目标成员。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    action: Required[bool]
    operated_user: JSONObject


class SetNicknamesBody(TypedDict, total=False):
    """修改成员在会中显示的昵称的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        operated_users: 批量修改昵称的目标成员列表。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    operated_users: list[JSONObject]


class SwitchUserVideoBody(TypedDict, total=False):
    """关闭或开启成员视频的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        video: 操作类型。false：关闭视频（默认值）。true：开启视频，仅支持MRA设备。
        operated_user: 被操作者，详见User，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    video: bool
    operated_user: Required[JSONObject]
