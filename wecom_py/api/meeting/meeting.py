"""企业微信 meeting.meeting 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.meeting.meeting import (
    CancelBody,
    CheckDeviceInMeetingBody,
    CheckDeviceInMeetingResponse,
    CreateBody,
    CreateCustomerShortUrlBody,
    CreateCustomerShortUrlResponse,
    CreateResponse,
    GetAttendeeListBody,
    GetAttendeeListResponse,
    GetCustomerShortUrlBody,
    GetCustomerShortUrlResponse,
    GetGuestsBody,
    GetGuestsResponse,
    GetInfoBody,
    GetInfoResponse,
    GetInviteesBody,
    GetInviteesResponse,
    GetQualityBody,
    GetQualityResponse,
    GetRealTimeAttendeeListBody,
    GetRealTimeAttendeeListResponse,
    GetUserMeetingIdBody,
    GetUserMeetingIdResponse,
    SetGuestsBody,
    SetInviteesBody,
    UpdateBody,
    UpdateResponse,
)
from .. import WorkAPI


class MeetingAPI(WorkAPI):
    """企业微信 meeting.meeting 资源."""

    def cancel(self, **fields: Unpack[CancelBody]) -> StatusResponse:
        """接口英文名：cancel.

        该接口用于取消预约会议。

        https://developer.work.weixin.qq.com/document/path/99048

        Args:
            **fields: CancelBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议id，仅允许取消预约状态下的会议，协议字段 meetingid。
                sub_meeting_id: 周期会议中的单次会议标识，协议字段 sub_meetingid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/cancel",
            json=self._checked_body(CancelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def check_device_in_meeting(
        self, **fields: Unpack[CheckDeviceInMeetingBody]
    ) -> CheckDeviceInMeetingResponse:
        """接口英文名：check_device_in_meeting.

        该接口用于获取成员设备是否入会。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98165

        Args:
            **fields: CheckDeviceInMeetingBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                meeting_id_list: 必填。会议 ID 列表。须为本企业创建的会议，协议字段 meetingid_list。
                instance_id_list: 需要查询的设备实例标识列表。

        Returns:
            CheckDeviceInMeetingResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/check_device_in_meeting",
            json=self._checked_body(CheckDeviceInMeetingBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CheckDeviceInMeetingResponse),
        )

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建预约会议。

        第三方应用须额外提供 cal_id。

        https://developer.work.weixin.qq.com/document/path/99104

        Args:
            **fields: CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                admin_user_id: 必填。会议管理员userid，协议字段 admin_userid。
                title: 必填。会议的标题，最多支持40个字节或者20个utf8字符。
                meeting_start: 会议开始时间的unix时间戳。需大于当前时间。
                meeting_duration: 会议持续时间（单位秒），最小300秒，最大86399秒。
                description: 会议的描述，最多支持500个字节或者utf8字符。
                location: 会议地点,最多128个字符。
                agent_id: 企业应用标识，协议字段 agentid。
                invitees: 被邀请参会的人员。可传 userid。
                settings: 会议配置。
                    可传 password、enable_waiting_room、allow_enter_before_host 等。
                cal_id: 关联日历的标识，第三方应用必填。
                reminders: 重复会议相关配置。可传 is_repeat、repeat_type、is_custom_repeat 等。
                guests: 会议嘉宾列表。每项须含 area、phone_number。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/create",
            json=self._checked_body(
                CreateBody,
                fields,
                required=("cal_id",) if self.client.role == "third-party" else (),
            ),
            result_processor=response_parser(CreateResponse),
        )

    def create_customer_short_url(
        self, **fields: Unpack[CreateCustomerShortUrlBody]
    ) -> CreateCustomerShortUrlResponse:
        """接口英文名：create_customer_short_url.

        该接口用于创建用户专属参会链接。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98818

        Args:
            **fields: CreateCustomerShortUrlBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                customer_data: 必填。用户专属字段。

        Returns:
            CreateCustomerShortUrlResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/create_customer_short_url",
            json=self._checked_body(CreateCustomerShortUrlBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CreateCustomerShortUrlResponse),
        )

    def get_attendee_list(
        self, **fields: Unpack[GetAttendeeListBody]
    ) -> GetAttendeeListResponse:
        """接口英文名：get_attendee_list.

        该接口用于获取已参会成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        查询跨度不能超过31天。

        https://developer.work.weixin.qq.com/document/path/98156

        Args:
            **fields: GetAttendeeListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议id，协议字段 meetingid。
                sub_meeting_id: 周期性会议子会议 ID。
                    说明：可通过查询成员的会议列表、查询会议接口获取返回的子会议 ID，即 current_sub_meeting_id。
                    如果是周期性会议，此参数必传，协议字段 sub_meetingid。
                start_time: 查询起始时间。
                end_time: 截止时间。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 拉取参会成员条数，目前每页支持最大100条。

        Returns:
            GetAttendeeListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/get_attendee_list",
            json=self._checked_body(
                GetAttendeeListBody,
                fields,
                max_days=31,
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetAttendeeListResponse),
        )

    def get_customer_short_url(
        self, **fields: Unpack[GetCustomerShortUrlBody]
    ) -> GetCustomerShortUrlResponse:
        """接口英文名：get_customer_short_url.

        该接口用于获取用户专属参会链接。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98819

        Args:
            **fields: GetCustomerShortUrlBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。

        Returns:
            GetCustomerShortUrlResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/get_customer_short_url",
            json=self._checked_body(GetCustomerShortUrlBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetCustomerShortUrlResponse),
        )

    def get_guests(self, **fields: Unpack[GetGuestsBody]) -> GetGuestsResponse:
        """接口英文名：get_guests.

        该接口用于获取会议嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/99039

        Args:
            **fields: GetGuestsBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。

        Returns:
            GetGuestsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/get_guests",
            json=self._checked_body(GetGuestsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetGuestsResponse),
        )

    def get_info(self, **fields: Unpack[GetInfoBody]) -> GetInfoResponse:
        """接口英文名：get_info.

        该接口用于获取会议详情。

        meeting_id 和 meeting_code 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/99049

        Args:
            **fields: GetInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 会议 ID，与 meeting_code 至少提供一项，协议字段 meetingid。
                meeting_code: 会议号，与 meeting_id 至少提供一项。
                sub_meeting_id: 周期会议中的单次会议标识，协议字段 sub_meetingid。

        Returns:
            GetInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/get_info",
            json=self._checked_body(
                GetInfoBody, fields, any_of=("meeting_id", "meeting_code")
            ),
            result_processor=response_parser(GetInfoResponse),
        )

    def get_invitees(self, **fields: Unpack[GetInviteesBody]) -> GetInviteesResponse:
        """接口英文名：get_invitees.

        该接口用于获取会议受邀成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98160

        Args:
            **fields: GetInviteesBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议id，协议字段 meetingid。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。

        Returns:
            GetInviteesResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/get_invitees",
            json=self._checked_body(GetInviteesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetInviteesResponse),
        )

    def get_quality(self, **fields: Unpack[GetQualityBody]) -> GetQualityResponse:
        """接口英文名：get_quality.

        该接口用于获取会议健康度。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98821

        Args:
            **fields: GetQualityBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                start_time: 必填。查询起始时间。
                sub_meeting_id: 周期性子会议ID说明：可通过查询成员的会议列表、查询会议接口获取返回的子会议 ID，
                    即 current_sub_meetingid；如果是周期性会议，此参数必传，协议字段 sub_meetingid。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，默认50，最大50。

        Returns:
            GetQualityResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/get_quality",
            json=self._checked_body(GetQualityBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetQualityResponse),
        )

    def get_real_time_attendee_list(
        self,
        **fields: Unpack[GetRealTimeAttendeeListBody],
    ) -> GetRealTimeAttendeeListResponse:
        """接口英文名：get_realtime_attendee_list.

        该接口用于获取实时会中成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        分页使用 cursor，填入上次响应的 next_cursor。

        https://developer.work.weixin.qq.com/document/path/98157

        Args:
            **fields: GetRealTimeAttendeeListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议id，协议字段 meetingid。
                sub_meeting_id: 周期性会议子会议 ID。
                    说明：可通过查询成员的会议列表、查询会议接口获取返回的子会议 ID，即 current_sub_meetingid。
                    如果是周期性会议，此参数必传，协议字段 sub_meetingid。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 单次查询返回的数量，最大50条。

        Returns:
            GetRealTimeAttendeeListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        if "cursort" in fields:
            raise ValueError("Use cursor for this operation")
        return self._request(
            "POST",
            "/cgi-bin/meeting/get_realtime_attendee_list",
            json=self._checked_body(GetRealTimeAttendeeListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetRealTimeAttendeeListResponse),
        )

    def get_user_meeting_id(
        self, **fields: Unpack[GetUserMeetingIdBody]
    ) -> GetUserMeetingIdResponse:
        """接口英文名：get_user_meetingid.

        该接口用于获取成员会议ID列表。

        https://developer.work.weixin.qq.com/document/path/99050

        Args:
            **fields: GetUserMeetingIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                cursor: 上一次调用时返回的cursor，初次调用可以填"0"。
                begin_time: 开始时间。
                end_time: 结束时间，时间跨度不超过180天。如果begin_time和end_time都没填的话，默认end_time为当前时间。
                limit: 每次拉取的数据量，默认值和最大值都为100。

        Returns:
            GetUserMeetingIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/get_user_meetingid",
            json=self._checked_body(GetUserMeetingIdBody, fields),
            result_processor=response_parser(GetUserMeetingIdResponse),
        )

    def set_guests(self, **fields: Unpack[SetGuestsBody]) -> StatusResponse:
        """接口英文名：set_guests.

        该接口用于更新会议嘉宾列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/99040

        Args:
            **fields: SetGuestsBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                guests: 必填。会议嘉宾列表。每项须含 area、phone_number。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/set_guests",
            json=self._checked_body(SetGuestsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def set_invitees(self, **fields: Unpack[SetInviteesBody]) -> StatusResponse:
        """接口英文名：set_invitees.

        该接口用于更新会议受邀成员列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98162

        Args:
            **fields: SetInviteesBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                invitees: 受邀成员列表。最大支持2000人。与企业所购在线会议室最大方数相关。每项须含 userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/set_invitees",
            json=self._checked_body(SetInviteesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update.

        该接口用于修改预约会议。

        meeting_start 和 meeting_duration 须同时提供或同时省略。

        https://developer.work.weixin.qq.com/document/path/99047

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议id，仅允许修改预约状态下的会议，协议字段 meetingid。
                title: 会议的标题，最多支持40个字节或者20个utf8字符。
                meeting_start: 会议开始时间的 Unix 时间戳。
                meeting_duration: 会议持续时长，单位为秒。
                description: 会议的描述，最多支持500个字节或者utf8字符。
                location: 会议地点,最多128个字符。
                invitees: 被邀请参会的人员。可传 userid。
                settings: 会议配置。
                    可传 password、enable_waiting_room、allow_enter_before_host 等。
                cal_id: 关联的日历标识。
                reminders: 重复会议相关配置。可传 is_repeat、repeat_type、is_custom_repeat 等。
                remind_time: 相对于会议开始时间的提醒提前量，单位为秒。
                agent_id: 旧第三方多应用套件的应用 ID，协议字段 agentid。

        Returns:
            UpdateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/update",
            json=self._checked_body(
                UpdateBody,
                fields,
                together=("meeting_start", "meeting_duration"),
            ),
            result_processor=response_parser(UpdateResponse),
        )
