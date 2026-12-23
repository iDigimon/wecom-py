"""企业微信 check_in 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, JSONValue
from ..core.models import StatusResponse as StatusResponse


class AddCheckInOptionBody(TypedDict, total=False):
    """创建打卡规则的 JSON 业务字段.

    Attributes:
        effective_now: 是否立即生效, 默认为false。
        group: 打卡规则详细定义。
    """

    effective_now: bool
    group: JSONObject


class AddCheckInRecordBody(TypedDict, total=False):
    """添加打卡记录的 JSON 业务字段.

    Attributes:
        records: 打卡记录，一批最多200个，必填。
    """

    records: Required[list[JSONObject]]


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

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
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

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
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
        Annotated[int, Field(alias="opencheckindatatype")]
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

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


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
    schedule_date_time: Required[int]
    schedule_check_in_time: Annotated[int, Field(alias="schedule_checkin_time")]
    check_in_time: Required[Annotated[int, Field(alias="checkin_time")]]
    remark: str


class SetCheckInScheduleListBody(TypedDict, total=False):
    """为打卡人员排班的 JSON 业务字段.

    Attributes:
        group_id: 打卡规则的规则id，可通过“获取打卡规则”、“获取打卡数据”、“获取打卡人员排班信息”等相关接口获取，协议字段 groupid，必填。
        items: 排班表信息，必填。
        year_month: 排班表月份，格式为年月，如202011，协议字段 yearmonth，必填。
    """

    group_id: Required[Annotated[int, Field(alias="groupid")]]
    items: Required[list[JSONObject]]
    year_month: Required[Annotated[int, Field(alias="yearmonth")]]


class UpdateCheckInOptionBody(TypedDict, total=False):
    """修改打卡规则的 JSON 业务字段.

    Attributes:
        effective_now: 是否立即生效, 默认为false。
        group: 打卡规则详细定义。
    """

    effective_now: bool
    group: JSONObject
