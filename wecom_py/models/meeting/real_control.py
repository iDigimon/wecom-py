"""企业微信 meeting.real_control 数据模型."""

from typing import Annotated, Literal

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, IntOption, RequestFields
from ...core.models import StatusResponse as StatusResponse


class OperatedUser(RequestFields, total=False):
    """会中控制的目标参会终端.

    Attributes:
        tmp_openid: 必填。参会成员的临时标识。
        instance_id: 必填。成员使用的终端设备类型。
        nickname: 修改昵称时使用的新名称。
    """

    tmp_openid: Required[str]
    instance_id: Required[int]
    nickname: str


class CloseScreenShareBody(TypedDict, total=False):
    """关闭成员屏幕共享的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        operated_user: 被操作对象列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    operated_user: Required[Annotated[list[OperatedUser], Field(min_length=1)]]


class DismissBody(TypedDict, total=False):
    """结束会议的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        force_dismiss: 传 1 强制结束会议（默认），传 0 时若仍有参会者则无法结束。
        retrieve_code: 是否回收会议号，0 保留，1 回收。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    force_dismiss: BinaryFlag
    retrieve_code: BinaryFlag


class KickOutUsersBody(TypedDict, total=False):
    """移出成员的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        allow_rejoin: 传 True 允许被移出的成员再次入会，传 False 禁止再次入会，必填。
        operated_users: 被操作对象列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    allow_rejoin: Required[bool]
    operated_users: Required[list[OperatedUser]]


class ManageWaitingRoomUsersBody(TypedDict, total=False):
    """管理等候室成员的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        operate_type: 1 将等候成员移入会议，2 将参会者移至等候室，3 将成员移出等候室，必填。
        allow_rejoin: 仅 operate_type 为 3 时可设置。传 True 允许再次入会，对 MRA 设备无效。
        operated_users: 被操作成员列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    operate_type: Required[IntOption[Literal[1, 2, 3]]]
    allow_rejoin: bool
    operated_users: Required[list[OperatedUser]]


class MuteUserBody(TypedDict, total=False):
    """静音成员的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        option: 传 True 静音，传 False 解除静音，必填。
        operated_user: 被操作对象列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    option: Required[Literal["true", "false"]]
    operated_user: Required[Annotated[list[OperatedUser], Field(min_length=1)]]


class SetBody(TypedDict, total=False):
    """管理会中设置的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        mute_all: 是否开启全体静音，传 False 关闭。
        allow_unmute_self: 是否允许成员自行解除静音。须同时提供 mute_all，且仅在其为 True 时生效。
        enable_enter_mute: 入会静音，0 关闭，1 开启，2 参会人数超过 6 人后开启。
        meeting_locked: 是否锁定会议，传 False 解除锁定。
        hide_meeting_code_password: 是否隐藏会议号和密码。
        allow_chat: 参会者聊天权限，0 自由聊天，1 仅公开聊天，2 仅可私聊主持人。
        allow_share_screen: 是否允许参会者发起屏幕共享。
        allow_external_user: 传 True 仅允许企业内部成员入会，传 False 不限制。
        play_ivr_on_join: 成员入会时是否播放提示音。
        enable_waiting_room: 是否启用等候室。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    mute_all: bool
    allow_unmute_self: bool
    enable_enter_mute: int
    meeting_locked: bool
    hide_meeting_code_password: bool
    allow_chat: IntOption[Literal[0, 1, 2]]
    allow_share_screen: bool
    allow_external_user: bool
    play_ivr_on_join: bool
    enable_waiting_room: bool


class SetCoHostBody(TypedDict, total=False):
    """管理联席主持人的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        action: 传 True 将成员设为联席主持人，传 False 撤销设置，必填。
        operated_user: 本次会中操作的目标成员。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    action: Required[bool]
    operated_user: OperatedUser


class SetNicknamesBody(TypedDict, total=False):
    """修改成员在会中显示的昵称的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        operated_users: 批量修改昵称的目标成员列表，协议字段 opereated_users，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    operated_users: Required[
        Annotated[list[OperatedUser], Field(alias="opereated_users", min_length=1)]
    ]


class SwitchUserVideoBody(TypedDict, total=False):
    """关闭或开启成员视频的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        video: 默认 False，关闭视频。仅 MRA 设备支持传 True 开启视频。
        operated_user: 被操作者，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    video: bool
    operated_user: Required[OperatedUser]
