"""企业微信 check_in 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import (
    IntOption,
    JSONObject,
    JSONValue,
    RequestFields,
    UInt32,
    max_utf8_bytes,
)
from ..core.models import StatusResponse as StatusResponse


class ShiftTime(RequestFields, total=False):
    """一个班次的打卡时间，按当天零时起的秒数填写.

    Attributes:
        time_id: 时段标识。
        work_sec: 上班时间。
        off_work_sec: 下班时间。
        remind_work_sec: 上班提醒时间。
        remind_off_work_sec: 下班提醒时间。
        earliest_work_sec: 最早上班打卡时间。
        latest_work_sec: 最晚上班打卡时间。
        earliest_off_work_sec: 最早下班打卡时间。
        latest_off_work_sec: 最晚下班打卡时间。
    """

    time_id: int
    work_sec: int
    off_work_sec: int
    remind_work_sec: int
    remind_off_work_sec: int
    earliest_work_sec: int
    latest_work_sec: int
    earliest_off_work_sec: int
    latest_off_work_sec: int


class Workday(RequestFields, total=False):
    """工作日设置.

    Attributes:
        workdays: 生效的星期列表。
        checkintime: 上下班打卡时段。
        flex_on_duty_time: 上班弹性时间。
        flex_off_duty_time: 下班弹性时间。
    """

    workdays: list[int]
    checkintime: list[ShiftTime]
    flex_on_duty_time: int
    flex_off_duty_time: int


class CheckinWifi(RequestFields, total=False):
    """允许打卡的网络.

    Attributes:
        wifiname: 无线网络名称。
        wifimac: 接入点硬件地址。
    """

    wifiname: str
    wifimac: str


class CheckinLocation(RequestFields, total=False):
    """允许打卡的地点.

    Attributes:
        lat: 纬度。
        lng: 经度。
        loc_title: 地点名称。
        loc_detail: 详细地址。
        distance: 允许打卡的范围，单位为米。
    """

    lat: int
    lng: int
    loc_title: str
    loc_detail: str
    distance: int


class CheckinRange(RequestFields, total=False):
    """打卡人员范围.

    Attributes:
        party_id: 部门标识列表。
        userid: 成员标识列表。
        tagid: 标签标识列表。
    """

    party_id: list[int]
    userid: list[str]
    tagid: list[int]


class CheckinGroup(RequestFields, total=False):
    """打卡规则组.

    Attributes:
        groupid: 修改时使用的规则组标识。
        grouptype: 规则类型。
        groupname: 规则名称。
        checkindate: 工作日及打卡时间。
        sync_holidays: 同步法定节假日。
        need_photo: 打卡时是否要求拍照。
        note_can_use_local_pic: 备注是否可以选取本地图片。
        wifimac_infos: 打卡网络列表。
        loc_infos: 打卡地点列表。
        range: 适用人员。
        white_users: 豁免成员列表。
        allow_checkin_offworkday: 非工作日是否允许打卡。
        allow_apply_offworkday: 非工作日是否允许申请。
        use_face_detect: 是否启用人脸识别。
        checkin_method_type: 打卡方式。
    """

    groupid: int
    grouptype: int
    groupname: str
    checkindate: list[Workday]
    sync_holidays: bool
    need_photo: bool
    note_can_use_local_pic: bool
    wifimac_infos: list[CheckinWifi]
    loc_infos: list[CheckinLocation]
    range: CheckinRange
    white_users: list[str]
    allow_checkin_offworkday: bool
    allow_apply_offworkday: bool
    use_face_detect: bool
    checkin_method_type: int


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


class ShiftAssignment(RequestFields, total=False):
    """单个成员的排班项.

    Attributes:
        userid: 必填。成员 UserID。
        day: 必填。月份中的日期。
        schedule_id: 必填。班次标识。
    """

    userid: Required[str]
    day: Required[int]
    schedule_id: Required[int]


class AddCheckInOptionBody(TypedDict, total=False):
    """创建打卡规则的 JSON 业务字段.

    Attributes:
        effective_now: 是否立即生效, 默认为false。
        group: 打卡规则详细定义。
    """

    effective_now: bool
    group: CheckinGroup


class AddCheckInRecordBody(TypedDict, total=False):
    """添加打卡记录的 JSON 业务字段.

    Attributes:
        records: 打卡记录，一批最多200个，必填。
    """

    records: Required[list[CheckinRecord]]


class AddCheckInUserFaceBody(TypedDict, total=False):
    """录入打卡人员人脸信息的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        user_face: 需要录入的人脸图片数据，需要将图片数据base64处理后填入，对已录入的人脸会进行更新处理，协议字段 userface。
    """

    user_id: Annotated[str, Field(alias="userid")]
    user_face: Annotated[str, Field(alias="userface")]


class ClearCheckInOptionArrayFieldBody(TypedDict, total=False):
    """清空打卡规则数组元素的 JSON 业务字段.

    Attributes:
        group_id: 打卡规则id，协议字段 groupid，必填。
        clear_field: 要清空的打卡规则字段，必填。
        effective_now: 是否立即生效, 默认为false。
    """

    group_id: Required[Annotated[int, Field(alias="groupid")]]
    clear_field: Required[list[int]]
    effective_now: bool


class DelCheckInOptionBody(TypedDict, total=False):
    """删除打卡规则的 JSON 业务字段.

    Attributes:
        group_id: 打卡规则id，协议字段 groupid，必填。
        effective_now: 是否立即生效, 默认为false。
    """

    group_id: Required[Annotated[int, Field(alias="groupid")]]
    effective_now: bool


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

    check_in_data: JSONValue = Field(
        None, alias="checkindata", description="checkindata"
    )


class GetCheckInOptionBody(TypedDict, total=False):
    """获取员工打卡规则的 JSON 业务字段.

    Attributes:
        datetime: 需要获取规则的日期当天0点的Unix时间戳，必填。
        user_id_list: 需要获取打卡规则的用户列表，协议字段 useridlist，必填。
    """

    datetime: Required[int]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetCheckInOptionResponse(StatusResponse):
    """获取员工打卡规则的返回字段.

    Attributes:
        info: 返回的打卡规则列表。
    """

    info: Optional[list[JSONObject]] = Field(None, description="返回的打卡规则列表")


class GetCheckInScheduleListBody(TypedDict, total=False):
    """获取打卡人员排班信息的 JSON 业务字段.

    Attributes:
        start_time: 获取排班信息的开始时间。Unix时间戳，协议字段 starttime，必填。
        end_time: 获取排班信息的结束时间。Unix时间戳（与starttime跨度不超过一个月），协议字段 endtime，必填。
        user_id_list: 需要获取排班信息的用户列表（不超过100个），协议字段 useridlist，必填。
    """

    start_time: Required[Annotated[UInt32, Field(alias="starttime")]]
    end_time: Required[Annotated[UInt32, Field(alias="endtime")]]
    user_id_list: Required[
        Annotated[list[str], Field(alias="useridlist", max_length=100)]
    ]


class GetCheckInScheduleListResponse(StatusResponse):
    """获取打卡人员排班信息的返回字段.

    Attributes:
        schedule_list: 排班表信息。
    """

    schedule_list: Optional[list[JSONObject]] = Field(None, description="排班表信息")


class GetCorpCheckInOptionResponse(StatusResponse):
    """获取企业所有打卡规则的返回字段.

    Attributes:
        group: 企业规则信息列表。
    """

    group: Optional[list[JSONObject]] = Field(None, description="企业规则信息列表")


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


class SetCheckInScheduleListBody(TypedDict, total=False):
    """为打卡人员排班的 JSON 业务字段.

    Attributes:
        group_id: 打卡规则的规则id，可通过“获取打卡规则”、“获取打卡数据”、“获取打卡人员排班信息”等相关接口获取，协议字段 groupid，必填。
        items: 排班表信息，必填。
        year_month: 排班表月份，格式为年月，如202011，协议字段 yearmonth，必填。
    """

    group_id: Required[Annotated[int, Field(alias="groupid")]]
    items: Required[list[ShiftAssignment]]
    year_month: Required[Annotated[int, Field(alias="yearmonth")]]


class UpdateCheckInOptionBody(TypedDict, total=False):
    """修改打卡规则的 JSON 业务字段.

    Attributes:
        effective_now: 是否立即生效, 默认为false。
        group: 打卡规则详细定义。
    """

    effective_now: bool
    group: CheckinGroup
