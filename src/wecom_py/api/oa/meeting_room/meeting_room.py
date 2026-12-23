"""企业微信 oa.meeting_room.meeting_room 接口."""

from typing_extensions import Unpack

from ...._field_names import wire_body
from ....core.models import StatusResponse
from ....core.responses import response_parser
from ....models.oa.meeting_room.meeting_room import (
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
    GetBookingInfoBody,
    GetBookingInfoResponse,
    ListBody,
    ListResponse,
)
from ... import WorkAPI


class MeetingRoomAPI(WorkAPI):
    """企业微信 oa.meeting_room.meeting_room 资源."""

    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加会议室。

        https://developer.work.weixin.qq.com/document/path/93619

        Args:
            **fields: AddBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 name、capacity。

        Returns:
            AddResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    def book(self, **fields: Unpack[BookBody]) -> BookResponse:
        """接口英文名：book.

        该接口用于预定会议室。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: BookBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_room_id、start_time、end_time、booker。

        Returns:
            BookResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/book",
            json=self._checked_body(BookBody, fields),
            result_processor=response_parser(BookResponse),
        )

    def book_by_meeting(
        self, **fields: Unpack[BookByMeetingBody]
    ) -> BookByMeetingResponse:
        """接口英文名：book_by_meeting.

        该接口用于通过会议预定会议室。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: BookByMeetingBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_room_id、meeting_id、booker。

        Returns:
            BookByMeetingResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/book_by_meeting",
            json=self._checked_body(BookByMeetingBody, fields),
            result_processor=response_parser(BookByMeetingResponse),
        )

    def book_by_schedule(
        self, **fields: Unpack[BookByScheduleBody]
    ) -> BookByScheduleResponse:
        """接口英文名：book_by_schedule.

        该接口用于通过日程预定会议室。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: BookByScheduleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_room_id、schedule_id、booker。

        Returns:
            BookByScheduleResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/book_by_schedule",
            json=self._checked_body(BookByScheduleBody, fields),
            result_processor=response_parser(BookByScheduleResponse),
        )

    def cancel_book(self, **fields: Unpack[CancelBookBody]) -> StatusResponse:
        """接口英文名：cancel_book.

        该接口用于取消预定会议室。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: CancelBookBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 booking_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/cancel_book",
            json=self._checked_body(CancelBookBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于删除会议室。

        https://developer.work.weixin.qq.com/document/path/93619

        Args:
            **fields: DelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_room_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit.

        该接口用于编辑会议室。

        https://developer.work.weixin.qq.com/document/path/93619

        Args:
            **fields: EditBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_room_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/edit",
            json=self._checked_body(EditBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_booking_info(
        self, **fields: Unpack[GetBookingInfoBody]
    ) -> GetBookingInfoResponse:
        """接口英文名：get_booking_info.

        该接口用于查询会议室的预定信息。

        https://developer.work.weixin.qq.com/document/path/93620

        Args:
            **fields: GetBookingInfoBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetBookingInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/get_booking_info",
            json=wire_body(GetBookingInfoBody, fields),
            result_processor=response_parser(GetBookingInfoResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于查询会议室。

        https://developer.work.weixin.qq.com/document/path/93619

        Args:
            **fields: ListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/list",
            json=wire_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )
