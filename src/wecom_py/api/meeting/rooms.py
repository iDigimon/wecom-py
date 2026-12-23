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
            **fields: BookBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、meeting_room_id_list。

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

        https://developer.work.weixin.qq.com/document/path/98804

        Args:
            **fields: CallBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

        Returns:
            CallResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/call",
            json=self._checked_body(CallBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(CallResponse),
        )

    def cancel_call(self, **fields: Unpack[CancelCallBody]) -> StatusResponse:
        """接口英文名：cancel_call.

        该接口用于取消呼叫Rooms会议室。

        https://developer.work.weixin.qq.com/document/path/98805

        Args:
            **fields: CancelCallBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、invite_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/cancel_call",
            json=self._checked_body(CancelCallBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_config(self, **fields: Unpack[GetConfigBody]) -> GetConfigResponse:
        """接口英文名：get_config.

        该接口用于获取Rooms会议室配置项。

        https://developer.work.weixin.qq.com/document/path/98802

        Args:
            **fields: GetConfigBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_room_id。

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
            **fields: GetInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_room_id。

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
            **fields: 按协议拼写传入的额外 JSON 业务字段。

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

        https://developer.work.weixin.qq.com/document/path/98806

        Args:
            **fields: GetResponseStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id。

        Returns:
            GetResponseStatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/get_response_status",
            json=self._checked_body(GetResponseStatusBody, fields),
            result_processor=response_parser(GetResponseStatusResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取Rooms会议室列表。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98795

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
            **fields: ListControllersBody 中的业务字段，嵌套对象使用协议字段名。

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
            **fields: ListDevicesBody 中的业务字段，嵌套对象使用协议字段名。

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

        https://developer.work.weixin.qq.com/document/path/98796

        Args:
            **fields: ListMeetingsBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            ListMeetingsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/rooms/list_meetings",
            json=wire_body(ListMeetingsBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListMeetingsResponse),
        )

    def release(self, **fields: Unpack[ReleaseBody]) -> StatusResponse:
        """接口英文名：release.

        该接口用于释放Rooms会议室。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98792

        Args:
            **fields: ReleaseBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 meeting_id、meeting_room_id_list。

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
