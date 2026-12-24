"""企业微信 school.school 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.query import BoundedCodeParams
from ...models.school.school import (
    GetChatCreateModeResponse,
    GetPaymentResultBody,
    GetPaymentResultResponse,
    GetTeacherViewModeResponse,
    GetTradeBody,
    GetTradeResponse,
    GetUserInfoResponse,
    SetArchSyncModeBody,
    SetChatCreateModeBody,
    SetParentVisibleAgentBody,
    SetParentVisibleAgentResponse,
    SetTeacherViewModeBody,
    SetUpgradeInfoBody,
    SetUpgradeInfoResponse,
)
from .. import WorkAPI


class SchoolAPI(WorkAPI):
    """企业微信 school.school 资源."""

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
            result_processor=response_parser(GetChatCreateModeResponse),
        )

    def get_payment_result(
        self, **fields: Unpack[GetPaymentResultBody]
    ) -> GetPaymentResultResponse:
        """接口英文名：get_payment_result.

        该接口用于获取学生付款结果。

        https://developer.work.weixin.qq.com/document/path/94470

        Args:
            **fields: GetPaymentResultBody 定义的关键字参数。
                payment_id: 必填。收款项目id，由jssdk的 或者小程序的返回。

        Returns:
            GetPaymentResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/get_payment_result",
            json=self._checked_body(GetPaymentResultBody, fields),
            result_processor=response_parser(GetPaymentResultResponse),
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
            result_processor=response_parser(GetTeacherViewModeResponse),
        )

    def get_trade(self, **fields: Unpack[GetTradeBody]) -> GetTradeResponse:
        """接口英文名：get_trade.

        该接口用于获取订单详情。

        https://developer.work.weixin.qq.com/document/path/94471

        Args:
            **fields: GetTradeBody 定义的关键字参数。
                payment_id: 必填。发起班级收款时返回的收款项目 ID。
                trade_no: 必填。查询学生付款结果时返回的订单号。

        Returns:
            GetTradeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/get_trade",
            json=self._checked_body(GetTradeBody, fields),
            result_processor=response_parser(GetTradeResponse),
        )

    def get_user_info(self, *, code: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo.

        该接口用于获取家校访问用户身份。

        https://developer.work.weixin.qq.com/document/path/95791

        Args:
            code: 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/school/getuserinfo",
            params=BoundedCodeParams(code=code).to_payload(),
            allow_retry=False,
            result_processor=response_parser(GetUserInfoResponse),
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

    def set_parent_visible_agent(
        self, **fields: Unpack[SetParentVisibleAgentBody]
    ) -> SetParentVisibleAgentResponse:
        """接口英文名：set_parent_visible_agent.

        该接口用于设置家长可使用的应用。

        https://developer.work.weixin.qq.com/document/path/92822

        Args:
            **fields: SetParentVisibleAgentBody 定义的关键字参数。
                agent_ids: 必填。应用id列表，目前仅支持设置有家校沟通权限的第三方应用。
                    包括小程序应用以及有设置主页的网页应用，协议字段 agentids。
                parent_visible: 必填。true为设置为家长可见，false为取消设置可见。只将agentids列表中的应用加入或者移除可见范围。
                    不在agentids列表中的应用保持原设置。

        Returns:
            SetParentVisibleAgentResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/school/set_parent_visible_agent",
            json=self._checked_body(SetParentVisibleAgentBody, fields),
            result_processor=response_parser(SetParentVisibleAgentResponse),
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
