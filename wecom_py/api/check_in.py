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

    def add_check_in_record(
        self, **fields: Unpack[AddCheckInRecordBody]
    ) -> StatusResponse:
        """接口英文名：add_checkin_record.

        该接口用于添加打卡记录。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/99647

        Args:
            **fields: AddCheckInRecordBody 定义的关键字参数。
                records: 必填。打卡记录，一批最多200个。每项须含 userid、checkin_time。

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
            **fields: AddCheckInUserFaceBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 成员标识，协议字段 userid。
                user_face: 需要录入的人脸图片数据，需要将图片数据base64处理后填入，对已录入的人脸会进行更新处理，协议字段 userface。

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

    def get_check_in_day_data(
        self, **fields: Unpack[GetCheckInDayDataBody]
    ) -> GetCheckInDayDataResponse:
        """接口英文名：getcheckin_daydata.

        该接口用于获取打卡日报数据。

        https://developer.work.weixin.qq.com/document/path/93374

        Args:
            **fields: GetCheckInDayDataBody 定义的关键字参数。
                start_time: 必填。获取日报的开始时间。0点Unix时间戳，协议字段 starttime。
                end_time: 必填。获取日报的结束时间。0点Unix时间戳，协议字段 endtime。
                user_id_list: 必填。获取日报的userid列表。
                    单个userid不少于1字节，不多于64字节可填充个数：1 ~ 100，协议字段 useridlist。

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
            **fields: GetCheckInMonthDataBody 定义的关键字参数。
                start_time: 必填。获取月报的开始时间。0点Unix时间戳，协议字段 starttime。
                end_time: 必填。获取月报的结束时间。0点Unix时间戳，协议字段 endtime。
                user_id_list: 必填。-不少于1字节不多于64字节可填充个数：1 ~ 100，协议字段 useridlist。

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

        查询跨度不能超过30天。

        https://developer.work.weixin.qq.com/document/path/90262

        Args:
            **fields: GetCheckInDataBody 定义的关键字参数。
                open_check_in_data_type: 必填。打卡类型。
                    1：上下班打卡；2：外出打卡；3：全部打卡，协议字段 opencheckindatatype。
                start_time: 必填。获取打卡记录的开始时间。Unix时间戳，协议字段 starttime。
                end_time: 必填。获取打卡记录的结束时间。Unix时间戳，协议字段 endtime。
                user_id_list: 必填。需要获取打卡记录的用户列表，协议字段 useridlist。

        Returns:
            GetCheckInDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckindata",
            json=self._checked_body(
                GetCheckInDataBody,
                fields,
                max_days=30,
            ),
            result_processor=response_parser(GetCheckInDataResponse),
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

    def get_check_in_schedule_list(
        self, **fields: Unpack[GetCheckInScheduleListBody]
    ) -> GetCheckInScheduleListResponse:
        """接口英文名：getcheckinschedulist.

        该接口用于获取打卡人员排班信息。

        查询跨度不能超过一个月（按 31 天上限校验）。

        https://developer.work.weixin.qq.com/document/path/93380

        Args:
            **fields: GetCheckInScheduleListBody 定义的关键字参数。
                start_time: 必填。获取排班信息的开始时间。Unix时间戳，协议字段 starttime。
                end_time: 必填。获取排班信息的结束时间。Unix时间戳（与starttime跨度不超过一个月），协议字段 endtime。
                user_id_list: 必填。需要获取排班信息的用户列表（不超过100个），协议字段 useridlist。

        Returns:
            GetCheckInScheduleListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/getcheckinschedulist",
            json=self._checked_body(
                GetCheckInScheduleListBody,
                fields,
                max_days=31,
            ),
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

    def punch_correction(self, **fields: Unpack[PunchCorrectionBody]) -> StatusResponse:
        """接口英文名：punch_correction.

        该接口用于为打卡人员补卡。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/95803

        Args:
            **fields: PunchCorrectionBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                schedule_date_time: 必填。应打卡日期，为当天0点的Unix时间戳。
                check_in_time: 必填。实际打卡时间，Unix时间戳。
                    相对于schedule_checkin_time的实际打卡时间，具体可以表现为正常/迟到/早退，协议字段 checkin_time。
                schedule_check_in_time: 排班规定的打卡时间，协议字段 schedule_checkin_time。
                remark: 备注信息不超过512字节。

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
            **fields: SetCheckInScheduleListBody 定义的关键字参数。
                group_id: 必填。打卡规则的规则id，可通过“获取打卡规则”、“获取打卡数据”、“获取打卡人员排班信息”等相关接口获取，
                    协议字段 groupid。
                items: 必填。排班表信息。每项须含 userid、day、schedule_id。
                year_month: 必填。排班表月份，格式为年月，如202011，协议字段 yearmonth。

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
