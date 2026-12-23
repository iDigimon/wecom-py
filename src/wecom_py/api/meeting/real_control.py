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
            **fields: CloseScreenShareBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、operated_user。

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
            **fields: DismissBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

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
            **fields: KickOutUsersBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、allow_rejoin、operated_users。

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
            **fields: ManageWaitingRoomUsersBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、operate_type、operated_users。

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
            **fields: MuteUserBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、option、operated_user。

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

        https://developer.work.weixin.qq.com/document/path/98175

        Args:
            **fields: SetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/realcontrol/set",
            json=self._checked_body(SetBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def set_co_host(self, **fields: Unpack[SetCoHostBody]) -> StatusResponse:
        """接口英文名：set_cohost.

        该接口用于管理联席主持人。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98180

        Args:
            **fields: SetCoHostBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、action。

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
            **fields: SetNicknamesBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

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
            **fields: SwitchUserVideoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、operated_user。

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
