"""打卡规则接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import JSONValue, StatusResponse, validate_json_object
from ...core.responses import response_parser
from ...models.check_in.rule import (
    AddCheckInOptionBody,
    ClearCheckInOptionArrayFieldBody,
    DelCheckInOptionBody,
    GetCheckInOptionBody,
    GetCheckInOptionResponse,
    GetCorpCheckInOptionResponse,
    UpdateCheckInOptionBody,
)
from .. import WorkAPI


class RuleAPI(WorkAPI):
    """管理打卡规则."""

    def add_check_in_option(
        self, **fields: Unpack[AddCheckInOptionBody]
    ) -> StatusResponse:
        """接口英文名：add_checkin_option.

        该接口用于创建打卡规则。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98041

        Args:
            **fields: AddCheckInOptionBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                effective_now: 是否立即生效, 默认为false。
                group: 打卡规则详细定义。可传 groupid、grouptype、groupname 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/add_checkin_option",
            json=wire_body(AddCheckInOptionBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    def clear_check_in_option_array_field(
        self, **fields: Unpack[ClearCheckInOptionArrayFieldBody]
    ) -> StatusResponse:
        """接口英文名：clear_checkin_option_array_field.

        该接口用于清空打卡规则数组元素。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98041

        Args:
            **fields: ClearCheckInOptionArrayFieldBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                group_id: 必填。打卡规则id，协议字段 groupid。
                clear_field: 必填。要清空的打卡规则字段。
                effective_now: 是否立即生效, 默认为false。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/clear_checkin_option_array_field",
            json=self._checked_body(ClearCheckInOptionArrayFieldBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    def del_check_in_option(
        self, **fields: Unpack[DelCheckInOptionBody]
    ) -> StatusResponse:
        """接口英文名：del_checkin_option.

        该接口用于删除打卡规则。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98041

        Args:
            **fields: DelCheckInOptionBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                group_id: 必填。打卡规则id，协议字段 groupid。
                effective_now: 是否立即生效, 默认为false。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/del_checkin_option",
            json=self._checked_body(DelCheckInOptionBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    def get_check_in_option(
        self, **fields: Unpack[GetCheckInOptionBody]
    ) -> GetCheckInOptionResponse:
        """接口英文名：getcheckinoption.

        该接口用于获取员工打卡规则。

        https://developer.work.weixin.qq.com/document/path/90263

        Args:
            **fields: GetCheckInOptionBody 定义的关键字参数。
                datetime: 必填。需要获取规则的日期当天0点的Unix时间戳。
                user_id_list: 必填。需要获取打卡规则的用户列表，协议字段 useridlist。

        Returns:
            GetCheckInOptionResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckinoption",
            json=self._checked_body(GetCheckInOptionBody, fields),
            result_processor=response_parser(GetCheckInOptionResponse),
        )

    def get_corp_check_in_option(
        self, **fields: JSONValue
    ) -> GetCorpCheckInOptionResponse:
        """接口英文名：getcorpcheckinoption.

        该接口用于获取企业所有打卡规则。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93384

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            GetCorpCheckInOptionResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcorpcheckinoption",
            json=validate_json_object(fields),
            unsupported=("third-party",),
            result_processor=response_parser(GetCorpCheckInOptionResponse),
        )

    def update_check_in_option(
        self, **fields: Unpack[UpdateCheckInOptionBody]
    ) -> StatusResponse:
        """接口英文名：update_checkin_option.

        该接口用于修改打卡规则。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98041

        Args:
            **fields: UpdateCheckInOptionBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                effective_now: 是否立即生效, 默认为false。
                group: 打卡规则详细定义。可传 groupid、grouptype、groupname 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/update_checkin_option",
            json=wire_body(UpdateCheckInOptionBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )
