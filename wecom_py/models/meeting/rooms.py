"""企业微信 meeting.rooms 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, RequestFields, UInt32
from ...core.models import StatusResponse as StatusResponse


class MraAddress(RequestFields, total=False):
    """硬件会议终端地址.

    Attributes:
        protocol: 必填。1 使用 SIP，2 使用 H.323。
        dial_string: 必填。终端拨号地址。
    """

    protocol: Required[IntOption[Literal[1, 2]]]
    dial_string: Required[str]


class BookBody(TypedDict, total=False):
    """预定Rooms会议室的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        meeting_room_id_list: Rooms会议室 ID 列表，必填。
        subject_visible: 是否显示会议主题。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    meeting_room_id_list: Required[list[str]]
    subject_visible: bool


class BookResponse(StatusResponse):
    """预定Rooms会议室的返回字段.

    Attributes:
        meeting_room_list: Rooms会议室对象列表，详见MeetingRoom。
    """

    meeting_room_list: Optional[list[JSONObject]] = Field(
        None, description="Rooms会议室对象列表，详见MeetingRoom"
    )


class CallBody(TypedDict, total=False):
    """呼叫Rooms会议室的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        meeting_room_id: Rooms会议室 ID，与 mra_address 二选一。
        mra_address: 硬件会议终端地址，与 meeting_room_id 二选一。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    meeting_room_id: str
    mra_address: MraAddress


class CallResponse(StatusResponse):
    """呼叫Rooms会议室的返回字段.

    Attributes:
        invite_id: 呼叫 ID。
    """

    invite_id: Optional[str] = Field(None, description="呼叫 ID")


class CancelCallBody(TypedDict, total=False):
    """取消呼叫Rooms会议室的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        invite_id: 呼叫 ID，必填。
        meeting_room_id: Rooms会议室 ID，与 mra_address 二选一。
        mra_address: 硬件会议终端地址，与 meeting_room_id 二选一。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    invite_id: Required[str]
    meeting_room_id: str
    mra_address: MraAddress


class GetConfigBody(TypedDict, total=False):
    """获取Rooms会议室配置项的 JSON 业务字段.

    Attributes:
        meeting_room_id: Rooms会议室 ID，必填。
    """

    meeting_room_id: Required[str]


class GetConfigResponse(StatusResponse):
    """获取Rooms会议室配置项的返回字段.

    Attributes:
        meeting_settings: Rooms会议室会议配置对象，详见MeetingSettings。
        record_settings: Rooms会议室录制配置对象，详见RecordSettings。
    """

    meeting_settings: Optional[JSONObject] = Field(
        None, description="Rooms会议室会议配置对象，详见MeetingSettings"
    )
    record_settings: Optional[JSONObject] = Field(
        None, description="Rooms会议室录制配置对象，详见RecordSettings"
    )


class GetInfoBody(TypedDict, total=False):
    """获取Rooms会议室详情的 JSON 业务字段.

    Attributes:
        meeting_room_id: Rooms会议室 ID，必填。
    """

    meeting_room_id: Required[str]


class GetInfoResponse(StatusResponse):
    """获取Rooms会议室详情的返回字段.

    Attributes:
        basic_info: Rooms会议室基本信息，详见BasicInfo。
        account_info: Rooms会议室账号信息，详见AccountInfo。
        hardware_info: Rooms会议室硬件信息，详见HardwareInfo。
        pmi_info: Rooms会议室PMI信息，详见PMIInfo。
        monitor_status: 告警通知状态：。
        is_allow_call: 是否允许被呼叫：。
        scheduled_status: 预定状态：。
    """

    basic_info: Optional[JSONObject] = Field(
        None, description="Rooms会议室基本信息，详见BasicInfo"
    )
    account_info: Optional[JSONObject] = Field(
        None, description="Rooms会议室账号信息，详见AccountInfo"
    )
    hardware_info: Optional[JSONObject] = Field(
        None, description="Rooms会议室硬件信息，详见HardwareInfo"
    )
    pmi_info: Optional[JSONObject] = Field(
        None, description="Rooms会议室PMI信息，详见PMIInfo"
    )
    monitor_status: Optional[int] = Field(None, description="告警通知状态：")
    is_allow_call: Optional[bool] = Field(None, description="是否允许被呼叫：")
    scheduled_status: Optional[int] = Field(None, description="预定状态：")


class GetInventoryResponse(StatusResponse):
    """获取Rooms会议室资源的返回字段.

    Attributes:
        normal_count: 普通设备数。
        special_count: 专款设备数。
        normal_used_count: 普通设备使用数。
        special_used_count: 专款设备使用数。
        normal_expired_count: 普通设备过期数。
        special_expired_count: 专款设备过期数。
    """

    normal_count: Optional[int] = Field(None, description="普通设备数")
    special_count: Optional[int] = Field(None, description="专款设备数")
    normal_used_count: Optional[int] = Field(None, description="普通设备使用数")
    special_used_count: Optional[int] = Field(None, description="专款设备使用数")
    normal_expired_count: Optional[int] = Field(None, description="普通设备过期数")
    special_expired_count: Optional[int] = Field(None, description="专款设备过期数")


class GetResponseStatusBody(TypedDict, total=False):
    """获取Rooms会议室应答状态的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，协议字段 meetingid，必填。
        meeting_room_id: Rooms会议室 ID，与 mra_address 二选一。
        mra_address: 硬件会议终端地址，与 meeting_room_id 二选一。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    meeting_room_id: str
    mra_address: MraAddress


class GetResponseStatusResponse(StatusResponse):
    """获取Rooms会议室应答状态的返回字段.

    Attributes:
        status: 应答状态：。
        response_time: 最近一次应答时间。
    """

    status: Optional[int] = Field(None, description="应答状态：")
    response_time: Optional[str] = Field(None, description="最近一次应答时间")


class ListBody(TypedDict, total=False):
    """获取Rooms会议室列表的 JSON 业务字段.

    Attributes:
        meeting_room_name: Rooms会议室名称（支持模糊匹配查找）。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
        limit: 分页大小，从1开始，最大50，默认20。
    """

    meeting_room_name: str
    cursor: str
    limit: Annotated[int, Field(ge=0, le=50)]


class ListControllersBody(TypedDict, total=False):
    """获取控制器列表的 JSON 业务字段.

    Attributes:
        controller_name: 需要获取的控制器名称（支持模糊匹配查找）。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
        limit: 分页大小，从1开始，最大50，默认20。
    """

    controller_name: str
    cursor: str
    limit: Annotated[int, Field(ge=0, le=50)]


class ListControllersResponse(StatusResponse):
    """获取控制器列表的返回字段.

    Attributes:
        has_more: 是否还有更多Rooms会议室列表。
        next_cursor: 分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段。
        controller_info_list: Rooms会议室对象列表，详见ControllerInfo。
    """

    has_more: Optional[bool] = Field(None, description="是否还有更多Rooms会议室列表")
    next_cursor: Optional[str] = Field(
        None,
        description="分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段",
    )
    controller_info_list: Optional[list[JSONObject]] = Field(
        None, description="Rooms会议室对象列表，详见ControllerInfo"
    )


class ListDevicesBody(TypedDict, total=False):
    """获取设备列表的 JSON 业务字段.

    Attributes:
        meeting_room_name: Rooms会议室名称（支持模糊匹配查找）。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
        limit: 分页大小，从1开始，最大50，默认20。
    """

    meeting_room_name: str
    cursor: str
    limit: Annotated[int, Field(ge=0, le=50)]


class ListDevicesResponse(StatusResponse):
    """获取设备列表的返回字段.

    Attributes:
        has_more: 是否还有更多Rooms会议室列表。
        next_cursor: 分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段。
        device_info_list: 设备信息对象列表，详见DeviceInfo。
    """

    has_more: Optional[bool] = Field(None, description="是否还有更多Rooms会议室列表")
    next_cursor: Optional[str] = Field(
        None,
        description="分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段",
    )
    device_info_list: Optional[list[JSONObject]] = Field(
        None, description="设备信息对象列表，详见DeviceInfo"
    )


class ListMeetingsBody(TypedDict, total=False):
    """获取Rooms会议室下的会议列表的 JSON 业务字段.

    Attributes:
        meeting_room_id: Rooms会议室 ID，与rooms_id二者填其一。
        rooms_id: rooms 设备 rooms_id。与meeting_room_id二者填其一。
        start_time: Unix 时间戳。查询起始时间，时间区间不超过90天。
        end_time: Unix 时间戳。查询结束时间，时间区间不超过90天。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
        limit: 分页大小，默认20条，最大20条。
    """

    meeting_room_id: str
    rooms_id: str
    start_time: UInt32
    end_time: UInt32
    cursor: str
    limit: Annotated[int, Field(ge=0, le=20)]


class ListMeetingsResponse(StatusResponse):
    """获取Rooms会议室下的会议列表的返回字段.

    Attributes:
        has_more: 是否还有更多Rooms会议室列表。
        next_cursor: 分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段。
        meeting_info_list: 会议对象列表，详见MeetingInfo。
    """

    has_more: Optional[bool] = Field(None, description="是否还有更多Rooms会议室列表")
    next_cursor: Optional[str] = Field(
        None,
        description="分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段",
    )
    meeting_info_list: Optional[list[JSONObject]] = Field(
        None, description="会议对象列表，详见MeetingInfo"
    )


class ListResponse(StatusResponse):
    """获取Rooms会议室列表的返回字段.

    Attributes:
        has_more: 是否还有更多Rooms会议室列表。
        next_cursor: 分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段。
        meeting_room_list: Rooms会议室对象列表，详见MeetingRoom。
    """

    has_more: Optional[bool] = Field(None, description="是否还有更多Rooms会议室列表")
    next_cursor: Optional[str] = Field(
        None,
        description="分页用，has_more为true时，下一次拉取列表将该字段填入cursor字段",
    )
    meeting_room_list: Optional[list[JSONObject]] = Field(
        None, description="Rooms会议室对象列表，详见MeetingRoom"
    )


class ReleaseBody(TypedDict, total=False):
    """释放Rooms会议室的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        meeting_room_id_list: Rooms会议室 ID 列表，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    meeting_room_id_list: Required[list[str]]
