"""企业微信 check_in 接口."""

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.models import JSONValue, StatusResponse, validate_json_object
from ..core.responses import response_parser
from ..models.check_in import (
    AddCheckInOptionBody,
    AddCheckInRecordBody,
    AddCheckInUserFaceBody,
    ClearCheckInOptionArrayFieldBody,
    DelCheckInOptionBody,
    GetCheckInDataBody,
    GetCheckInDataResponse,
    GetCheckInDayDataBody,
    GetCheckInDayDataResponse,
    GetCheckInMonthDataBody,
    GetCheckInMonthDataResponse,
    GetCheckInOptionBody,
    GetCheckInOptionResponse,
    GetCheckInScheduleListBody,
    GetCheckInScheduleListResponse,
    GetCorpCheckInOptionResponse,
    PunchCorrectionBody,
    SetCheckInScheduleListBody,
    UpdateCheckInOptionBody,
)
from . import WorkAPI


class CheckInAPI(WorkAPI):
    """企业微信 check_in 资源."""

    def add_check_in_option(
        self, **fields: Unpack[AddCheckInOptionBody]
    ) -> StatusResponse:
        """接口英文名：add_checkin_option.

        该接口用于创建打卡规则。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98041

        Args:
            **fields: AddCheckInOptionBody 中的业务字段，嵌套对象使用协议字段名。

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

    def add_check_in_record(
        self, **fields: Unpack[AddCheckInRecordBody]
    ) -> StatusResponse:
        """接口英文名：add_checkin_record.

        该接口用于添加打卡记录。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99647

        Args:
            **fields: AddCheckInRecordBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 records。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/add_checkin_record",
            json=self._checked_body(AddCheckInRecordBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def add_check_in_user_face(
        self, **fields: Unpack[AddCheckInUserFaceBody]
    ) -> StatusResponse:
        """接口英文名：addcheckinuserface.

        该接口用于录入打卡人员人脸信息。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93378

        Args:
            **fields: AddCheckInUserFaceBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/addcheckinuserface",
            json=wire_body(AddCheckInUserFaceBody, fields),
            unsupported=("customized", "third-party"),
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
            **fields: ClearCheckInOptionArrayFieldBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 group_id、clear_field。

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
            **fields: DelCheckInOptionBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 group_id。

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

    def get_check_in_day_data(
        self, **fields: Unpack[GetCheckInDayDataBody]
    ) -> GetCheckInDayDataResponse:
        """接口英文名：getcheckin_daydata.

        该接口用于获取打卡日报数据。

        https://developer.work.weixin.qq.com/document/path/93374

        Args:
            **fields: GetCheckInDayDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time、user_id_list。

        Returns:
            GetCheckInDayDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckin_daydata",
            json=self._checked_body(GetCheckInDayDataBody, fields),
            result_processor=response_parser(GetCheckInDayDataResponse),
        )

    def get_check_in_month_data(
        self, **fields: Unpack[GetCheckInMonthDataBody]
    ) -> GetCheckInMonthDataResponse:
        """接口英文名：getcheckin_monthdata.

        该接口用于获取打卡月报数据。

        https://developer.work.weixin.qq.com/document/path/93387

        Args:
            **fields: GetCheckInMonthDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time、user_id_list。

        Returns:
            GetCheckInMonthDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckin_monthdata",
            json=self._checked_body(GetCheckInMonthDataBody, fields),
            result_processor=response_parser(GetCheckInMonthDataResponse),
        )

    def get_check_in_data(
        self, **fields: Unpack[GetCheckInDataBody]
    ) -> GetCheckInDataResponse:
        """接口英文名：getcheckindata.

        该接口用于获取打卡记录数据。

        https://developer.work.weixin.qq.com/document/path/90262

        Args:
            **fields: GetCheckInDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_check_in_data_type、start_time、end_time、user_id_list。

        Returns:
            GetCheckInDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckindata",
            json=self._checked_body(GetCheckInDataBody, fields),
            result_processor=response_parser(GetCheckInDataResponse),
        )

    def get_check_in_option(
        self, **fields: Unpack[GetCheckInOptionBody]
    ) -> GetCheckInOptionResponse:
        """接口英文名：getcheckinoption.

        该接口用于获取员工打卡规则。

        https://developer.work.weixin.qq.com/document/path/90263

        Args:
            **fields: GetCheckInOptionBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 datetime、user_id_list。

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

    def get_check_in_schedule_list(
        self, **fields: Unpack[GetCheckInScheduleListBody]
    ) -> GetCheckInScheduleListResponse:
        """接口英文名：getcheckinschedulist.

        该接口用于获取打卡人员排班信息。

        https://developer.work.weixin.qq.com/document/path/93380

        Args:
            **fields: GetCheckInScheduleListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time、user_id_list。

        Returns:
            GetCheckInScheduleListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckinschedulist",
            json=self._checked_body(GetCheckInScheduleListBody, fields),
            result_processor=response_parser(GetCheckInScheduleListResponse),
        )

    def get_corp_check_in_option(
        self, **fields: JSONValue
    ) -> GetCorpCheckInOptionResponse:
        """接口英文名：getcorpcheckinoption.

        该接口用于获取企业所有打卡规则。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93384

        Args:
            **fields: 按协议拼写传入的额外 JSON 业务字段。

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

    def punch_correction(self, **fields: Unpack[PunchCorrectionBody]) -> StatusResponse:
        """接口英文名：punch_correction.

        该接口用于为打卡人员补卡。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/95803

        Args:
            **fields: PunchCorrectionBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id、schedule_date_time、check_in_time。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/punch_correction",
            json=self._checked_body(PunchCorrectionBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def set_check_in_schedule_list(
        self, **fields: Unpack[SetCheckInScheduleListBody]
    ) -> StatusResponse:
        """接口英文名：setcheckinschedulist.

        该接口用于为打卡人员排班。

        https://developer.work.weixin.qq.com/document/path/93385

        Args:
            **fields: SetCheckInScheduleListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 group_id、items、year_month。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/setcheckinschedulist",
            json=self._checked_body(SetCheckInScheduleListBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update_check_in_option(
        self, **fields: Unpack[UpdateCheckInOptionBody]
    ) -> StatusResponse:
        """接口英文名：update_checkin_option.

        该接口用于修改打卡规则。

        第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/98041

        Args:
            **fields: UpdateCheckInOptionBody 中的业务字段，嵌套对象使用协议字段名。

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
