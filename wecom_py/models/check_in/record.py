"""打卡记录与报表的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
    UInt32,
    max_utf8_bytes,
)


class CheckinRecord(RequestFields, total=False):
    """单次打卡记录.

    Attributes:
        userid: 必填。打卡成员的 UserID。
        checkin_time: 必填。打卡时刻的 Unix 时间戳，单位为秒。
        location_title: 地点名称。
        location_detail: 详细地址。
        mediaids: 附件素材标识列表。
        notes: 打卡备注。
        device_type: 打卡设备类型。
        lat: 纬度。
        lng: 经度。
        device_detail: 设备详情。
        wifiname: 无线网络名称。
        wifimac: 接入点硬件地址。
    """

    userid: Required[str]
    checkin_time: Required[int]
    location_title: str
    location_detail: str
    mediaids: list[str]
    notes: str
    device_type: int
    lat: int
    lng: int
    device_detail: str
    wifiname: str
    wifimac: str


class AddCheckInRecordBody(TypedDict, total=False):
    """添加打卡记录的 JSON 业务字段.

    Attributes:
        records: 打卡记录，一批最多200个，必填。
    """

    records: Required[list[CheckinRecord]]


class GetCheckInDayDataBody(TypedDict, total=False):
    """获取打卡日报数据的 JSON 业务字段.

    Attributes:
        start_time: 获取日报的开始时间。0点Unix时间戳，协议字段 starttime，必填。
        end_time: 获取日报的结束时间。0点Unix时间戳，协议字段 endtime，必填。
        user_id_list: 获取日报的userid列表。单个userid不少于1字节，不多于64字节可填充个数：1 ~ 100，协议字段 useridlist，必填。
    """

    start_time: Required[Annotated[UInt32, Field(alias="starttime")]]
    end_time: Required[Annotated[UInt32, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInDayDataResponse(StatusResponse):
    """获取打卡日报数据的返回字段.

    Attributes:
        datas: 日报数据列表。
    """

    datas: Optional[list[JSONObject]] = Field(None, description="日报数据列表")


class GetCheckInMonthDataBody(TypedDict, total=False):
    """获取打卡月报数据的 JSON 业务字段.

    Attributes:
        start_time: 获取月报的开始时间。0点Unix时间戳，协议字段 starttime，必填。
        end_time: 获取月报的结束时间。0点Unix时间戳，协议字段 endtime，必填。
        user_id_list: -不少于1字节不多于64字节可填充个数：1 ~ 100，协议字段 useridlist，必填。
    """

    start_time: Required[Annotated[UInt32, Field(alias="starttime")]]
    end_time: Required[Annotated[UInt32, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInMonthDataResponse(StatusResponse):
    """获取打卡月报数据的返回字段.

    Attributes:
        datas: 月报数据列表。
    """

    datas: Optional[list[JSONObject]] = Field(None, description="月报数据列表")


class GetCheckInDataBody(TypedDict, total=False):
    """获取打卡记录数据的 JSON 业务字段.

    Attributes:
        open_check_in_data_type: 打卡类型。1：上下班打卡；2：外出打卡；3：全部打卡，协议字段 opencheckindatatype，必填。
        start_time: 获取打卡记录的开始时间。Unix时间戳，协议字段 starttime，必填。
        end_time: 获取打卡记录的结束时间。Unix时间戳，协议字段 endtime，必填。
        user_id_list: 需要获取打卡记录的用户列表，协议字段 useridlist，必填。
    """

    open_check_in_data_type: Required[
        Annotated[IntOption[Literal[1, 2, 3]], Field(alias="opencheckindatatype")]
    ]
    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInDataResponse(StatusResponse):
    """获取打卡记录数据的返回字段.

    Attributes:
        check_in_data: 符合查询范围的打卡记录，协议字段 checkindata。
    """

    check_in_data: Optional[list[JSONObject]] = Field(
        None, alias="checkindata", description="checkindata"
    )


class PunchCorrectionBody(TypedDict, total=False):
    """为打卡人员补卡的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        schedule_date_time: 应打卡日期，为当天0点的Unix时间戳，必填。
        schedule_check_in_time: 排班规定的打卡时间，协议字段 schedule_checkin_time。
        check_in_time: 实际打卡时间，Unix时间戳。相对于schedule_checkin_time的实际打卡时间，具体可以表现为正常/迟到/早退，协议字段 checkin_time，必填。
        remark: 备注信息不超过512字节。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    schedule_date_time: Required[UInt32]
    schedule_check_in_time: Annotated[UInt32, Field(alias="schedule_checkin_time")]
    check_in_time: Required[Annotated[UInt32, Field(alias="checkin_time")]]
    remark: Annotated[str, max_utf8_bytes(512)]
