"""家校通讯录与班级设置接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.school.school import (
    GetChatCreateModeResponse,
    GetTeacherViewModeResponse,
    SetArchSyncModeBody,
    SetChatCreateModeBody,
    SetTeacherViewModeBody,
    SetUpgradeInfoBody,
    SetUpgradeInfoResponse,
)
from .. import WorkAPI


class SchoolAPI(WorkAPI):
    """管理家校通讯录与班级设置."""

    def get_chat_create_mode(self) -> GetChatCreateModeResponse:
        """接口英文名：get_chat_create_mode.

        该接口用于获取创建方式。

        https://developer.work.weixin.qq.com/document/path/92430

        Returns:
            GetChatCreateModeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/get_chat_create_mode",
            allow_retry=True,
            result_processor=response_parser(GetChatCreateModeResponse),
        )

    def get_teacher_view_mode(self) -> GetTeacherViewModeResponse:
        """接口英文名：get_teacher_view_mode.

        该接口用于获取「老师可查看班级」的模式。

        https://developer.work.weixin.qq.com/document/path/92652

        Returns:
            GetTeacherViewModeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/get_teacher_view_mode",
            allow_retry=True,
            result_processor=response_parser(GetTeacherViewModeResponse),
        )

    def set_arch_sync_mode(
        self, **fields: Unpack[SetArchSyncModeBody]
    ) -> StatusResponse:
        """接口英文名：set_arch_sync_mode.

        该接口用于设置家校通讯录自动同步模式。

        https://developer.work.weixin.qq.com/document/path/92345

        Args:
            **fields: SetArchSyncModeBody 定义的关键字参数。
                arch_sync_mode: 必填。家校通讯录同步模式：1-禁止将标签同步至家校通讯录，2-禁止将家校通讯录同步至标签，
                    3-禁止家校通讯录和标签相互同步。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/set_arch_sync_mode",
            json=self._checked_body(SetArchSyncModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_chat_create_mode(
        self, **fields: Unpack[SetChatCreateModeBody]
    ) -> StatusResponse:
        """接口英文名：set_chat_create_mode.

        该接口用于设置创建方式。

        https://developer.work.weixin.qq.com/document/path/92430

        Args:
            **fields: SetChatCreateModeBody 定义的关键字参数。
                create_mode: 必填。班级群的创建方式。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/set_chat_create_mode",
            json=self._checked_body(SetChatCreateModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_teacher_view_mode(
        self, **fields: Unpack[SetTeacherViewModeBody]
    ) -> StatusResponse:
        """接口英文名：set_teacher_view_mode.

        该接口用于设置「老师可查看班级」的模式。

        https://developer.work.weixin.qq.com/document/path/92652

        Args:
            **fields: SetTeacherViewModeBody 定义的关键字参数。
                view_mode: 必填。查看模式, 1-全部班级, 2-仅负责范围内的班级。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/set_teacher_view_mode",
            json=self._checked_body(SetTeacherViewModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_upgrade_info(
        self, **fields: Unpack[SetUpgradeInfoBody]
    ) -> SetUpgradeInfoResponse:
        """接口英文名：set_upgrade_info.

        该接口用于修改自动升年级的配置。

        https://developer.work.weixin.qq.com/document/path/92949

        Args:
            **fields: SetUpgradeInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                upgrade_time: 自动升年级的时间，该时间戳只有月和日有效，不传则默认为传0，代表的1月1号。
                upgrade_switch: 开启或关闭自动升年级。0：表示关闭，1：表示开启，不传默认关闭，传所有非1的值也视为关闭。

        Returns:
            SetUpgradeInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/set_upgrade_info",
            json=wire_body(SetUpgradeInfoBody, fields),
            result_processor=response_parser(SetUpgradeInfoResponse),
        )
