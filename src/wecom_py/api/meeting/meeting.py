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
            **fields: CancelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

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
            **fields: CheckDeviceInMeetingBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id、meeting_id_list。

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
            **fields: CreateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 admin_user_id、title。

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
            **fields: CreateCustomerShortUrlBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、customer_data。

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

        https://developer.work.weixin.qq.com/document/path/98156

        Args:
            **fields: GetAttendeeListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

        Returns:
            GetAttendeeListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/get_attendee_list",
            json=self._checked_body(GetAttendeeListBody, fields),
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
            **fields: GetCustomerShortUrlBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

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
            **fields: GetGuestsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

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
            **fields: GetInfoBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: GetInviteesBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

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
            **fields: GetQualityBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、start_time。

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
            **fields: GetRealTimeAttendeeListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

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
            **fields: GetUserMeetingIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id。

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
            **fields: SetGuestsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、guests。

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
            **fields: SetInviteesBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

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

        https://developer.work.weixin.qq.com/document/path/99047

        Args:
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

        Returns:
            UpdateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(UpdateResponse),
        )
