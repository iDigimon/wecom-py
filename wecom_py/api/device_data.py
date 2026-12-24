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
            **fields: AddAccessControlRuleBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                device_sn_list: 必填。设备SN列表。
                rule_name: 必填。门禁规则名称。
                pass_rule: 门禁规则。可传 rule_list、effect_open_userid_list。
                remote_pass_rule: 远程开门规则，远程开门规则列表，object内各字段含义与 pass_rule_list相同。
                    可传 rule_list、effect_open_userid_list。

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
            **fields: DelAccessControlRuleBody 定义的关键字参数。
                rule_id: 必填。企业微信返回的rule_id，门禁规则的标识id。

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

        查询跨度不能超过一个月（按 31 天上限校验）。data_filter_type 为 1 时须提供 device_sn_list，为 2 时须提供 open_user_id_list。

        https://developer.work.weixin.qq.com/document/path/96029

        Args:
            **fields: GetAccessControlDataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_type: 必填。成员类型，0-企业成员，2-学生。
                begin_time: 必填。表示设备上传记录的开始时间戳。
                end_time: 必填。表示设备上传记录的结束时间戳，时间跨度不超过一个月。
                data_filter_type: 必填。门禁通行数据筛选条件，1-按设备sn进行筛选，该条件下device_sn_list必填；
                    2-按成员openuserid进行筛选，该条件下open_userid_list必填。
                device_sn_list: 门禁设备SN列表，最多传入100个。
                open_user_id_list: 成员openuserid列表，最多传入100个，须在应用可见范围，否则忽略，
                    协议字段 open_userid_list。
                cursor: 分页查询游标，上一次调用时返回的next_cursor，初次调用可以不填。调用方需保证cursor的正确性。
                limit: 分页查询限制，最多可返回limit条数据，不填默认200，最多500。
                agent_id: 企业应用标识，协议字段 agentid。

        Returns:
            GetAccessControlDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_accesscontrol_data",
            json=self._checked_body(
                GetAccessControlDataBody,
                fields,
                max_days=31,
                any_of=("device_sn_list",)
                if fields.get("data_filter_type") == 1
                else ("open_user_id_list",),
            ),
            result_processor=response_parser(GetAccessControlDataResponse),
        )

    def get_access_control_rule(
        self, **fields: Unpack[GetAccessControlRuleBody]
    ) -> GetAccessControlRuleResponse:
        """接口英文名：get_accesscontrol_rule.

        该接口用于读取门禁通行规则。

        https://developer.work.weixin.qq.com/document/path/96030

        Args:
            **fields: GetAccessControlRuleBody 定义的关键字参数。
                device_sn: 必填。打卡设备SN。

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
            **fields: GetAuthInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 企业应用标识，协议字段 agentid。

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

        查询跨度不能超过一个月（按 31 天上限校验）。data_filter_type 为 1 时须提供 device_sn_list，为 2 时须提供 open_user_id_list。

        https://developer.work.weixin.qq.com/document/path/96027

        Args:
            **fields: GetCheckInDataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_type: 必填。成员类型，0-企业成员，2-学生。
                begin_time: 必填。表示设备上传记录的开始时间戳。
                end_time: 必填。表示设备上传记录的结束时间戳，时间跨度不超过一个月。
                data_filter_type: 必填。打卡数据筛选方式，1 按设备，2 按成员。
                device_sn_list: 打卡设备SN列表，最多传入100个。
                cursor: 分页查询游标，上一次调用时返回的next_cursor，初次调用可以不填。调用方需保证cursor的正确性。
                limit: 分页查询限制，最多可返回limit条数据，不填默认200，最多500。
                agent_id: 企业应用标识，协议字段 agentid。
                open_user_id_list: 按成员筛选时必填，最多 100 个成员，协议字段 open_userid_list。

        Returns:
            GetCheckInDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_checkin_data",
            json=self._checked_body(
                GetCheckInDataBody,
                fields,
                max_days=31,
                any_of=("device_sn_list",)
                if fields.get("data_filter_type") == 1
                else ("open_user_id_list",),
            ),
            result_processor=response_parser(GetCheckInDataResponse),
        )

    def get_temperature_data(
        self, **fields: Unpack[GetTemperatureDataBody]
    ) -> GetTemperatureDataResponse:
        """接口英文名：get_temperature_data.

        该接口用于获取温度检测原始数据。

        查询跨度不能超过一个月（按 31 天上限校验）。data_filter_type 为 1 时须提供 device_sn_list，为 2 时须提供 open_user_id_list。

        https://developer.work.weixin.qq.com/document/path/96028

        Args:
            **fields: GetTemperatureDataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_type: 必填。成员类型，0-企业成员，2-学生。
                begin_time: 必填。表示设备上传记录的开始时间戳。
                end_time: 必填。表示设备上传记录的结束时间戳，时间跨度不超过一个月。
                data_filter_type: 必填。温度检测数据筛选条件，1-按设备sn进行筛选，该条件下device_sn_list必填；
                    2-按成员openuserid进行筛选，该条件下open_userid_list必填。
                device_sn_list: 温度检测设备SN列表，最多传入100个。
                open_user_id_list: 成员openuserid列表，最多传入100个，须在应用可见范围，否则忽略，
                    协议字段 open_userid_list。
                cursor: 分页查询游标，上一次调用时返回的next_cursor，初次调用可以不填。调用方需保证cursor的正确性。
                limit: 分页查询限制，最多可返回limit条数据，不填默认200，最多500。
                agent_id: 企业应用标识，协议字段 agentid。

        Returns:
            GetTemperatureDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/devicedata/get_temperature_data",
            json=self._checked_body(
                GetTemperatureDataBody,
                fields,
                max_days=31,
                any_of=("device_sn_list",)
                if fields.get("data_filter_type") == 1
                else ("open_user_id_list",),
            ),
            result_processor=response_parser(GetTemperatureDataResponse),
        )

    def mod_access_control_rule(
        self, **fields: Unpack[ModAccessControlRuleBody]
    ) -> ModAccessControlRuleResponse:
        """接口英文名：mod_accesscontrol_rule.

        该接口用于修改门禁通行规则。

        https://developer.work.weixin.qq.com/document/path/96221

        Args:
            **fields: ModAccessControlRuleBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                rule_id: 必填。企业微信返回的rule_id，门禁规则的标识id。
                device_sn_list: 必填。设备SN列表。
                rule_name: 必填。门禁规则名称。
                pass_rule: 门禁规则。可传 rule_list、effect_open_userid_list。
                remote_pass_rule: 远程开门规则，远程开门规则列表，object内各字段含义与 pass_rule_list相同。
                    可传 rule_list、effect_open_userid_list。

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
