"""企业微信 hardware 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, StatusResponse


class GetDeviceFeatureBody(TypedDict, total=False):
    """获取设备自定义参数的 JSON 业务字段.

    Attributes:
        device_sn: 设备序列号。
    """

    device_sn: str


class GetDeviceFeatureResponse(StatusResponse):
    """获取设备自定义参数的返回字段.

    Attributes:
        device_feature: 设备反馈的自定义标识串（可以由厂商自由扩展）。
    """

    device_feature: Optional[str] = Field(
        None, description="设备反馈的自定义标识串（可以由厂商自由扩展）"
    )


class GetHardwareCheckInDataBody(TypedDict, total=False):
    """获取设备打卡数据的 JSON 业务字段.

    Attributes:
        filter_type: 过滤类型，1表示按打卡时间过滤，2表示按设备上传打卡记录的时间过滤，默认值是1。
        start_time: Unix时间戳，当filter_type为1时，表示打卡的开始时间；当filter_type为2时，表示设备上传记录的开始时间，协议字段 starttime，必填。
        end_time: Unix时间戳，当filter_type为1时，表示打卡的结束时间；当filter_type为2时，表示设备上传记录的结束时间，协议字段 endtime，必填。
        user_id_list: 需要获取打卡记录的用户列表，协议字段 useridlist，必填。
    """

    filter_type: int
    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]


class GetHardwareCheckInDataResponse(StatusResponse):
    """获取设备打卡数据的返回字段.

    Attributes:
        check_in_data: 符合查询范围的打卡记录，协议字段 checkindata。
    """

    check_in_data: Optional[list[JSONObject]] = Field(
        None, alias="checkindata", description="checkindata"
    )
