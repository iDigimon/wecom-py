"""企业微信 meeting.real_control 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.meeting.real_control import (
    CloseScreenShareBody,
    DismissBody,
    KickOutUsersBody,
    ManageWaitingRoomUsersBody,
    MuteUserBody,
    SetBody,
    SetCoHostBody,
    SetNicknamesBody,
    SwitchUserVideoBody,
)
from .. import WorkAPI


class RealControlAPI(WorkAPI):
    """企业微信 meeting.real_control 资源."""

    def close_screen_share(
        self, **fields: Unpack[CloseScreenShareBody]
    ) -> StatusResponse:
        """接口英文名：close_screen_share.

        该接口用于关闭成员屏幕共享。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98185

        Args:
            **fields: CloseScreenShareBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                operated_user: 必填。被操作对象列表。每项须含 tmp_openid、instance_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/realcontrol/close_screen_share",
            json=self._checked_body(CloseScreenShareBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def dismiss(self, **fields: Unpack[DismissBody]) -> StatusResponse:
        """接口英文名：dismiss.

        该接口用于结束会议。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98187

        Args:
            **fields: DismissBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                force_dismiss: 传 1 强制结束会议（默认），传 0 时若仍有参会者则无法结束。
                retrieve_code: 是否回收会议号，0 保留，1 回收。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/realcontrol/dismiss",
            json=self._checked_body(DismissBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def kick_out_users(self, **fields: Unpack[KickOutUsersBody]) -> StatusResponse:
        """接口英文名：kickout_users.

        该接口用于移出成员。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98181

        Args:
            **fields: KickOutUsersBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                allow_rejoin: 必填。传 True 允许被移出的成员再次入会，传 False 禁止再次入会。
                operated_users: 必填。被操作对象列表。每项须含 tmp_openid、instance_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/realcontrol/kickout_users",
            json=self._checked_body(KickOutUsersBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def manage_waiting_room_users(
        self, **fields: Unpack[ManageWaitingRoomUsersBody]
    ) -> StatusResponse:
        """接口英文名：manage_waiting_room_users.

        该接口用于管理等候室成员。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98186

        Args:
            **fields: ManageWaitingRoomUsersBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                operate_type: 必填。1 将等候成员移入会议，2 将参会者移至等候室，3 将成员移出等候室。
                operated_users: 必填。被操作成员列表。每项须含 tmp_openid、instance_id。
                allow_rejoin: 仅 operate_type 为 3 时可设置。传 True 允许再次入会，对 MRA 设备无效。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/realcontrol/manage_waiting_room_users",
            json=self._checked_body(ManageWaitingRoomUsersBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def mute_user(self, **fields: Unpack[MuteUserBody]) -> StatusResponse:
        """接口英文名：mute_user.

        该接口用于静音成员。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98184

        Args:
            **fields: MuteUserBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                option: 必填。传 True 静音，传 False 解除静音。
                operated_user: 必填。被操作对象列表。每项须含 tmp_openid、instance_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/realcontrol/mute_user",
            json=self._checked_body(MuteUserBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def set(self, **fields: Unpack[SetBody]) -> StatusResponse:
        """接口英文名：set.

        该接口用于管理会中设置。

        仅已配置在会议可调用列表中的自建应用可调用。

        指定 allow_unmute_self 时须提供 mute_all。

        https://developer.work.weixin.qq.com/document/path/98175

        Args:
            **fields: SetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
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

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/realcontrol/set",
            json=self._checked_body(
                SetBody,
                fields,
                required=("mute_all",) if "allow_unmute_self" in fields else (),
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def set_co_host(self, **fields: Unpack[SetCoHostBody]) -> StatusResponse:
        """接口英文名：set_cohost.

        该接口用于管理联席主持人。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98180

        Args:
            **fields: SetCoHostBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                action: 必填。传 True 将成员设为联席主持人，传 False 撤销设置。
                operated_user: 本次会中操作的目标成员。须含 tmp_openid、instance_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/realcontrol/set_cohost",
            json=self._checked_body(SetCoHostBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def set_nicknames(self, **fields: Unpack[SetNicknamesBody]) -> StatusResponse:
        """接口英文名：set_nicknames.

        该接口用于修改成员在会中显示的昵称。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98188

        Args:
            **fields: SetNicknamesBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                operated_users: 必填。批量修改昵称的目标成员列表，协议字段 opereated_users。
                    每项须含 tmp_openid、instance_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/realcontrol/set_nicknames",
            json=self._checked_body(SetNicknamesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def switch_user_video(
        self, **fields: Unpack[SwitchUserVideoBody]
    ) -> StatusResponse:
        """接口英文名：switch_user_video.

        该接口用于关闭或开启成员视频。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98189

        Args:
            **fields: SwitchUserVideoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                operated_user: 必填。被操作者。须含 tmp_openid、instance_id。
                video: 默认 False，关闭视频。仅 MRA 设备支持传 True 开启视频。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/realcontrol/switch_user_video",
            json=self._checked_body(SwitchUserVideoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
