"""会议室与预订记录接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.oa.meeting_room import (
    AddBody,
    AddResponse,
    BookBody,
    BookByMeetingBody,
    BookByMeetingResponse,
    BookByScheduleBody,
    BookByScheduleResponse,
    BookResponse,
    CancelBookBody,
    DelBody,
    EditBody,
    GetBody,
    GetBookingInfoBody,
    GetBookingInfoResponse,
    GetResponse,
    ListBody,
    ListResponse,
    _check_location,
)
from .. import WorkAPI


class MeetingRoomAPI(WorkAPI):
    """管理会议室与预订记录."""

    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加会议室。

        city、building 和 floor 须全部提供或全部省略。

        https://developer.work.weixin.qq.com/document/path/93619

        Args:
            **fields: AddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                name: 必填。会议室名称，最多30个字符。
                capacity: 必填。会议室所能容纳的人数。
                city: 会议室所在城市。
                building: 会议室所在楼宇。
                floor: 会议室所在楼层。
                equipment: 会议室设备的类型编号列表。
                coordinate: 会议室地理坐标。可传 latitude、longitude。
                range: 业务规则适用的成员或部门范围。可传 user_list、department_list。

        Returns:
            AddResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/add",
            identities=("self-built",),
            json=self._checked_body(
                AddBody,
                fields,
                together=("city", "building", "floor"),
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(AddResponse),
        )

    def book(self, **fields: Unpack[BookBody]) -> BookResponse:
        """接口英文名：book.

        该接口用于预定会议室。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: BookBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_id: 必填。会议室id，协议字段 meetingroom_id。
                start_time: 必填。会议室预订开始时间，Unix 时间戳（秒）。
                end_time: 必填。会议室预订结束时间，Unix 时间戳（秒）。
                booker: 必填。预订人的 UserID。
                subject: 会议主题。
                attendees: 参与人的userid列表。

        Returns:
            BookResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/book",
            identities=("self-built",),
            json=self._checked_body(BookBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BookResponse),
        )

    def book_by_meeting(
        self, **fields: Unpack[BookByMeetingBody]
    ) -> BookByMeetingResponse:
        """接口英文名：book_by_meeting.

        该接口用于通过会议预定会议室。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: BookByMeetingBody 定义的关键字参数。
                meeting_room_id: 必填。会议室id，协议字段 meetingroom_id。
                meeting_id: 必填。会议id，仅可使用同应用创建的会议，协议字段 meetingid。
                booker: 必填。预定人的userid。

        Returns:
            BookByMeetingResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/book_by_meeting",
            identities=("self-built",),
            json=self._checked_body(BookByMeetingBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BookByMeetingResponse),
        )

    def book_by_schedule(
        self, **fields: Unpack[BookByScheduleBody]
    ) -> BookByScheduleResponse:
        """接口英文名：book_by_schedule.

        该接口用于通过日程预定会议室。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: BookByScheduleBody 定义的关键字参数。
                meeting_room_id: 必填。会议室id，协议字段 meetingroom_id。
                schedule_id: 必填。会议关联日程的id。
                booker: 必填。预定人的userid。

        Returns:
            BookByScheduleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/book_by_schedule",
            identities=("self-built",),
            json=self._checked_body(BookByScheduleBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BookByScheduleResponse),
        )

    def cancel_book(self, **fields: Unpack[CancelBookBody]) -> StatusResponse:
        """接口英文名：cancel_book.

        该接口用于取消预定会议室。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: CancelBookBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                booking_id: 必填。会议室的预定id。
                keep_schedule: 是否保留日程，0-同步删除 1-保留，仅对非重复日程有效。
                cancel_date: 对于重复日程，如果不填写此参数，表示取消所有重复预定；如果填写，则表示取消对应日期当天的会议室预定。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/cancel_book",
            identities=("self-built",),
            json=self._checked_body(CancelBookBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于删除会议室。

        https://developer.work.weixin.qq.com/document/path/93619

        Args:
            **fields: DelBody 定义的关键字参数。
                meeting_room_id: 必填。会议室的id，协议字段 meetingroom_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/del",
            identities=("self-built",),
            json=self._checked_body(DelBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit.

        该接口用于编辑会议室。

        https://developer.work.weixin.qq.com/document/path/93619

        Args:
            **fields: EditBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_id: 必填。会议室的id，协议字段 meetingroom_id。
                name: 会议室名称，最多30个字符。
                capacity: 会议室所能容纳的人数。
                city: 会议室所在城市。
                building: 会议室所在楼宇。
                floor: 会议室所在楼层。
                equipment: 会议室设备的类型编号列表。
                coordinate: 会议室地理坐标。可传 latitude、longitude。
                range: 业务规则适用的成员或部门范围。可传 user_list、department_list。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/edit",
            identities=("self-built",),
            json=self._checked_body(EditBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def get_booking_detail(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于根据会议室预定ID查询预定详情。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: GetBody 定义的关键字参数。
                meeting_room_id: 必填。会议室id，协议字段 meetingroom_id。
                booking_id: 必填。会议室的预定id。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/bookinfo/get",
            identities=("self-built",),
            json=self._checked_body(GetBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetResponse),
        )

    def get_booking_info(
        self, **fields: Unpack[GetBookingInfoBody]
    ) -> GetBookingInfoResponse:
        """接口英文名：get_booking_info.

        该接口用于查询会议室的预定信息。

        按楼层筛选时须提供楼宇，按楼宇筛选时须提供城市。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: GetBookingInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_id: 会议室id，协议字段 meetingroom_id。
                start_time: 查询预定的起始时间，默认为当前时间。
                end_time: 查询预定的结束时间， 默认为明日0时。
                city: 会议室所在城市。
                building: 会议室所在楼宇。
                floor: 会议室所在楼层。

        Returns:
            GetBookingInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/get_booking_info",
            identities=("self-built",),
            json=wire_body(
                GetBookingInfoBody,
                fields,
                check=_check_location,
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetBookingInfoResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于查询会议室。

        按楼层筛选时须提供楼宇，按楼宇筛选时须提供城市。

        https://developer.work.weixin.qq.com/document/path/93619

        Args:
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                city: 会议室所在城市。
                building: 会议室所在楼宇。
                floor: 会议室所在楼层。
                equipment: 会议室设备的类型编号列表。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/list",
            identities=("self-built",),
            json=wire_body(
                ListBody,
                fields,
                check=_check_location,
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )
