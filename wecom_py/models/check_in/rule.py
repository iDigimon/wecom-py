"""打卡规则的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields, StatusResponse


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


class AddCheckInOptionBody(TypedDict, total=False):
    """创建打卡规则的 JSON 业务字段.

    Attributes:
        effective_now: 是否立即生效, 默认为false。
        group: 打卡规则详细定义。
    """

    effective_now: bool
    group: CheckinGroup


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


class GetCorpCheckInOptionResponse(StatusResponse):
    """获取企业所有打卡规则的返回字段.

    Attributes:
        group: 企业规则信息列表。
    """

    group: Optional[list[JSONObject]] = Field(None, description="企业规则信息列表")


class UpdateCheckInOptionBody(TypedDict, total=False):
    """修改打卡规则的 JSON 业务字段.

    Attributes:
        effective_now: 是否立即生效, 默认为false。
        group: 打卡规则详细定义。
    """

    effective_now: bool
    group: CheckinGroup
