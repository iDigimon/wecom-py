"""企业微信 device_data 接口."""

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.models import StatusResponse
from ..core.responses import response_parser
from ..models.device_data import (
    AddAccessControlRuleBody,
    AddAccessControlRuleResponse,
    DelAccessControlRuleBody,
    GetAccessControlDataBody,
    GetAccessControlDataResponse,
    GetAccessControlRuleBody,
    GetAccessControlRuleResponse,
    GetAuthInfoBody,
    GetAuthInfoResponse,
    GetCheckInDataBody,
    GetCheckInDataResponse,
    GetTemperatureDataBody,
    GetTemperatureDataResponse,
    ModAccessControlRuleBody,
    ModAccessControlRuleResponse,
)
from . import WorkAPI


class DeviceDataAPI(WorkAPI):
    """企业微信 device_data 资源."""

    def add_access_control_rule(
        self, **fields: Unpack[AddAccessControlRuleBody]
    ) -> AddAccessControlRuleResponse:
        """接口英文名：add_accesscontrol_rule.

        该接口用于写入门禁通行规则。

        https://developer.work.weixin.qq.com/document/path/96031

        Args:
            **fields: AddAccessControlRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_sn_list、rule_name。

        Returns:
            AddAccessControlRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/add_accesscontrol_rule",
            json=self._checked_body(AddAccessControlRuleBody, fields),
            result_processor=response_parser(AddAccessControlRuleResponse),
        )

    def del_access_control_rule(
        self, **fields: Unpack[DelAccessControlRuleBody]
    ) -> StatusResponse:
        """接口英文名：del_accesscontrol_rule.

        该接口用于删除门禁通行规则。

        https://developer.work.weixin.qq.com/document/path/96227

        Args:
            **fields: DelAccessControlRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 rule_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/del_accesscontrol_rule",
            json=self._checked_body(DelAccessControlRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_access_control_data(
        self, **fields: Unpack[GetAccessControlDataBody]
    ) -> GetAccessControlDataResponse:
        """接口英文名：get_accesscontrol_data.

        该接口用于获取门禁通行原始数据。

        https://developer.work.weixin.qq.com/document/path/96029

        Args:
            **fields: GetAccessControlDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_type、begin_time、end_time、data_filter_type。

        Returns:
            GetAccessControlDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_accesscontrol_data",
            json=self._checked_body(GetAccessControlDataBody, fields),
            result_processor=response_parser(GetAccessControlDataResponse),
        )

    def get_access_control_rule(
        self, **fields: Unpack[GetAccessControlRuleBody]
    ) -> GetAccessControlRuleResponse:
        """接口英文名：get_accesscontrol_rule.

        该接口用于读取门禁通行规则。

        https://developer.work.weixin.qq.com/document/path/96030

        Args:
            **fields: GetAccessControlRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_sn。

        Returns:
            GetAccessControlRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_accesscontrol_rule",
            json=self._checked_body(GetAccessControlRuleBody, fields),
            result_processor=response_parser(GetAccessControlRuleResponse),
        )

    def get_auth_info(self, **fields: Unpack[GetAuthInfoBody]) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info.

        该接口用于获取硬件授权结果。

        https://developer.work.weixin.qq.com/document/path/96097

        Args:
            **fields: GetAuthInfoBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetAuthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_auth_info",
            json=wire_body(GetAuthInfoBody, fields),
            result_processor=response_parser(GetAuthInfoResponse),
        )

    def get_check_in_data(
        self, **fields: Unpack[GetCheckInDataBody]
    ) -> GetCheckInDataResponse:
        """接口英文名：get_checkin_data.

        该接口用于获取考勤打卡原始数据。

        https://developer.work.weixin.qq.com/document/path/96027

        Args:
            **fields: GetCheckInDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_type、begin_time、end_time、data_filter_type。

        Returns:
            GetCheckInDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_checkin_data",
            json=self._checked_body(GetCheckInDataBody, fields),
            result_processor=response_parser(GetCheckInDataResponse),
        )

    def get_temperature_data(
        self, **fields: Unpack[GetTemperatureDataBody]
    ) -> GetTemperatureDataResponse:
        """接口英文名：get_temperature_data.

        该接口用于获取温度检测原始数据。

        https://developer.work.weixin.qq.com/document/path/96028

        Args:
            **fields: GetTemperatureDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_type、begin_time、end_time、data_filter_type。

        Returns:
            GetTemperatureDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_temperature_data",
            json=self._checked_body(GetTemperatureDataBody, fields),
            result_processor=response_parser(GetTemperatureDataResponse),
        )

    def mod_access_control_rule(
        self, **fields: Unpack[ModAccessControlRuleBody]
    ) -> ModAccessControlRuleResponse:
        """接口英文名：mod_accesscontrol_rule.

        该接口用于修改门禁通行规则。

        https://developer.work.weixin.qq.com/document/path/96221

        Args:
            **fields: ModAccessControlRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 rule_id、device_sn_list、rule_name。

        Returns:
            ModAccessControlRuleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/mod_accesscontrol_rule",
            json=self._checked_body(ModAccessControlRuleBody, fields),
            result_processor=response_parser(ModAccessControlRuleResponse),
        )
