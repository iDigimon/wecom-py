"""企业微信 meeting.rooms 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import JSONValue, StatusResponse, validate_json_object
from ...core.responses import response_parser
from ...models.meeting.rooms import (
    BookBody,
    BookResponse,
    CallBody,
    CallResponse,
    CancelCallBody,
    GetConfigBody,
    GetConfigResponse,
    GetInfoBody,
    GetInfoResponse,
    GetInventoryResponse,
    GetResponseStatusBody,
    GetResponseStatusResponse,
    ListBody,
    ListControllersBody,
    ListControllersResponse,
    ListDevicesBody,
    ListDevicesResponse,
    ListMeetingsBody,
    ListMeetingsResponse,
    ListResponse,
    ReleaseBody,
)
from .. import WorkAPI


class RoomsAPI(WorkAPI):
    """企业微信 meeting.rooms 资源."""

    def book(self, **fields: Unpack[BookBody]) -> BookResponse:
        """接口英文名：book.

        该接口用于预定Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98791

        Args:
            **fields: BookBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                meeting_room_id_list: 必填。Rooms会议室 ID 列表。
                subject_visible: 是否显示会议主题。

        Returns:
            BookResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/book",
            json=self._checked_body(BookBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BookResponse),
        )

    def call(self, **fields: Unpack[CallBody]) -> CallResponse:
        """接口英文名：call.

        该接口用于呼叫Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        meeting_room_id 和 mra_address 必须且只能提供一项。

        https://developer.work.weixin.qq.com/document/path/98804

        Args:
            **fields: CallBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                meeting_room_id: Rooms会议室 ID，与 mra_address 二选一。
                mra_address: 硬件会议终端地址，与 meeting_room_id 二选一。须含 protocol、dial_string。

        Returns:
            CallResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/call",
            json=self._checked_body(
                CallBody, fields, one_of=("meeting_room_id", "mra_address")
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CallResponse),
        )

    def cancel_call(self, **fields: Unpack[CancelCallBody]) -> StatusResponse:
        """接口英文名：cancel_call.

        该接口用于取消呼叫Rooms会议室。

        meeting_room_id 和 mra_address 必须且只能提供一项。

        https://developer.work.weixin.qq.com/document/path/98805

        Args:
            **fields: CancelCallBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                invite_id: 必填。呼叫 ID。
                meeting_room_id: Rooms会议室 ID，与 mra_address 二选一。
                mra_address: 硬件会议终端地址，与 meeting_room_id 二选一。须含 protocol、dial_string。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/cancel_call",
            json=self._checked_body(
                CancelCallBody, fields, one_of=("meeting_room_id", "mra_address")
            ),
            result_processor=response_parser(StatusResponse),
        )

    def get_config(self, **fields: Unpack[GetConfigBody]) -> GetConfigResponse:
        """接口英文名：get_config.

        该接口用于获取Rooms会议室配置项。

        https://developer.work.weixin.qq.com/document/path/98802

        Args:
            **fields: GetConfigBody 定义的关键字参数。
                meeting_room_id: 必填。Rooms会议室 ID。

        Returns:
            GetConfigResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/get_config",
            json=self._checked_body(GetConfigBody, fields),
            result_processor=response_parser(GetConfigResponse),
        )

    def get_info(self, **fields: Unpack[GetInfoBody]) -> GetInfoResponse:
        """接口英文名：get_info.

        该接口用于获取Rooms会议室详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98793

        Args:
            **fields: GetInfoBody 定义的关键字参数。
                meeting_room_id: 必填。Rooms会议室 ID。

        Returns:
            GetInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/get_info",
            json=self._checked_body(GetInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetInfoResponse),
        )

    def get_inventory(self, **fields: JSONValue) -> GetInventoryResponse:
        """接口英文名：get_inventory.

        该接口用于获取Rooms会议室资源。

        https://developer.work.weixin.qq.com/document/path/98809

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            GetInventoryResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/get_inventory",
            json=validate_json_object(fields),
            result_processor=response_parser(GetInventoryResponse),
        )

    def get_response_status(
        self, **fields: Unpack[GetResponseStatusBody]
    ) -> GetResponseStatusResponse:
        """接口英文名：get_response_status.

        该接口用于获取Rooms会议室应答状态。

        meeting_room_id 和 mra_address 必须且只能提供一项。

        https://developer.work.weixin.qq.com/document/path/98806

        Args:
            **fields: GetResponseStatusBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议 ID，协议字段 meetingid。
                meeting_room_id: Rooms会议室 ID，与 mra_address 二选一。
                mra_address: 硬件会议终端地址，与 meeting_room_id 二选一。须含 protocol、dial_string。

        Returns:
            GetResponseStatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/get_response_status",
            json=self._checked_body(
                GetResponseStatusBody, fields, one_of=("meeting_room_id", "mra_address")
            ),
            result_processor=response_parser(GetResponseStatusResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取Rooms会议室列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98795

        Args:
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_name: Rooms会议室名称（支持模糊匹配查找）。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，从1开始，最大50，默认20。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/list",
            json=wire_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    def list_controllers(
        self, **fields: Unpack[ListControllersBody]
    ) -> ListControllersResponse:
        """接口英文名：list_controllers.

        该接口用于获取控制器列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98799

        Args:
            **fields: ListControllersBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                controller_name: 需要获取的控制器名称（支持模糊匹配查找）。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，从1开始，最大50，默认20。

        Returns:
            ListControllersResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/list_controllers",
            json=wire_body(ListControllersBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListControllersResponse),
        )

    def list_devices(self, **fields: Unpack[ListDevicesBody]) -> ListDevicesResponse:
        """接口英文名：list_devices.

        该接口用于获取设备列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98798

        Args:
            **fields: ListDevicesBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_name: Rooms会议室名称（支持模糊匹配查找）。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，从1开始，最大50，默认20。

        Returns:
            ListDevicesResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/list_devices",
            json=wire_body(ListDevicesBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListDevicesResponse),
        )

    def list_meetings(self, **fields: Unpack[ListMeetingsBody]) -> ListMeetingsResponse:
        """接口英文名：list_meetings.

        该接口用于获取Rooms会议室下的会议列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        meeting_room_id 和 rooms_id 必须且只能提供一项。

        https://developer.work.weixin.qq.com/document/path/98796

        Args:
            **fields: ListMeetingsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_room_id: Rooms会议室 ID，与rooms_id二者填其一。
                rooms_id: rooms 设备 rooms_id。与meeting_room_id二者填其一。
                start_time: Unix 时间戳。查询起始时间，时间区间不超过90天。
                end_time: Unix 时间戳。查询结束时间，时间区间不超过90天。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，默认20条，最大20条。

        Returns:
            ListMeetingsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/list_meetings",
            json=wire_body(
                ListMeetingsBody, fields, one_of=("meeting_room_id", "rooms_id")
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListMeetingsResponse),
        )

    def release(self, **fields: Unpack[ReleaseBody]) -> StatusResponse:
        """接口英文名：release.

        该接口用于释放Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98792

        Args:
            **fields: ReleaseBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                meeting_room_id_list: 必填。Rooms会议室 ID 列表。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/release",
            json=self._checked_body(ReleaseBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
