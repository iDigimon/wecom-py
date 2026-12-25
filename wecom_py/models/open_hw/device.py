"""设备凭据、成员与状态上报的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
    UInt32,
    max_utf8_bytes,
)


class DeviceUser(RequestFields, total=False):
    """硬件用户.

    Attributes:
        open_userid: 必填。设备用户标识。
        user_type: 必填。0 企业成员，2 学生。
    """

    open_userid: Required[str]
    user_type: Required[IntOption[Literal[0, 2]]]


class AccessRecord(RequestFields, total=False):
    """门禁通行记录.

    Attributes:
        open_userid: 必填。用户标识。
        user_type: 必填。0 企业成员，2 学生。
        timestamp: 必填。通行时间戳。
        pass_type: 通行类型。
        pass_method: 验证方式。
    """

    open_userid: Required[str]
    user_type: Required[IntOption[Literal[0, 2]]]
    timestamp: Required[int]
    pass_type: int
    pass_method: int


class DeviceCheckin(RequestFields, total=False):
    """硬件打卡记录.

    Attributes:
        open_userid: 必填。用户标识。
        user_type: 必填。0 企业成员，2 学生。
        timestamp: 必填。打卡时间戳。
    """

    open_userid: Required[str]
    user_type: Required[IntOption[Literal[0, 2]]]
    timestamp: Required[int]


class TemperatureRecord(RequestFields, total=False):
    """测温记录.

    Attributes:
        open_userid: 必填。用户标识。
        user_type: 必填。0 企业成员，2 学生。
        temperature: 必填。测得的体温字符串。
        timestamp: 必填。测量时间戳。
        status: 必填。0 正常，1 发热，2 过低。
    """

    open_userid: Required[str]
    user_type: Required[IntOption[Literal[0, 2]]]
    temperature: Required[str]
    timestamp: Required[int]
    status: Required[IntOption[Literal[0, 1, 2]]]


class GenIdDynamicQrCodeBody(TypedDict, total=False):
    """获取设备身份识别二维码的 JSON 业务字段.

    Attributes:
        device_sn: 设备sn编码。
        state: 扫码后下发透传给设备的state值。
    """

    device_sn: str
    state: str


class GenIdDynamicQrCodeResponse(StatusResponse):
    """获取设备身份识别二维码的返回字段.

    Attributes:
        qr_code_content: 设备动态身份识别二维码url，协议字段 qrcode_content。
        expires_in: 二维码有效时间，这里固定5min 300s ，5min后动态二维码过期。
    """

    qr_code_content: Optional[str] = Field(
        None, alias="qrcode_content", description="设备动态身份识别二维码url"
    )
    expires_in: Optional[int] = Field(
        None, description="二维码有效时间，这里固定5min 300s ，5min后动态二维码过期"
    )


class GenLoginQrCodeBody(TypedDict, total=False):
    """获取设备管理二维码的 JSON 业务字段.

    Attributes:
        state: 扫码后下发透传给设备的state值。
        type: 二维码类型，0 静态二维码 1 动态二维码。
    """

    state: str
    type: BinaryFlag


class GenLoginQrCodeResponse(StatusResponse):
    """获取设备管理二维码的返回字段.

    Attributes:
        qr_code_content: 静态设备管理二维码url，协议字段 qrcode_content。
        expires_in: 动态设备管理二维码的有效期，单位为秒。
    """

    qr_code_content: Optional[str] = Field(
        None, alias="qrcode_content", description="静态设备管理二维码url"
    )
    expires_in: Optional[int] = Field(
        None, description="动态设备管理二维码的有效期，单位为秒"
    )


class GetDeviceDetailBody(TypedDict, total=False):
    """获取设备详情的 JSON 业务字段.

    Attributes:
        device_sn: 设备SN，必填。
    """

    device_sn: Required[str]


class GetDeviceDetailResponse(StatusResponse):
    """获取设备详情的返回字段.

    Attributes:
        device_detail: 已绑定设备的详细信息。
    """

    device_detail: Optional[JSONObject] = Field(None, description="device_detail")


class GetUserInfoByIdsBody(TypedDict, total=False):
    """获取设备中指定成员的信息的 JSON 业务字段.

    Attributes:
        user_item: 获取成员的id列表，最多100条，必填。
    """

    user_item: Required[list[DeviceUser]]


class GetUserInfoByIdsResponse(StatusResponse):
    """获取设备中指定成员的信息的返回字段.

    Attributes:
        user_info: 用户资料，协议字段 userinfo。
    """

    user_info: Optional[JSONObject] = Field(
        None, alias="userinfo", description="userinfo"
    )


class GetUserInfoByPageBody(TypedDict, total=False):
    """全量获取设备成员列表的 JSON 业务字段.

    Attributes:
        cursor: 上一次调用时返回的next_cursor，初次调用可以不填。
        limit: 返回的最大记录数，整型，最大值200，默认值100。
        only_perm_version: 是否仅获取perm_version，若为true，会忽略输入的其他参数。
    """

    cursor: str
    limit: Annotated[int, Field(ge=0, le=200)]
    only_perm_version: bool


class GetUserInfoByPageResponse(StatusResponse):
    """全量获取设备成员列表的返回字段.

    Attributes:
        next_cursor: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页。
        perm_version: 当前云端通讯录版本号。
        user_info: 用户资料，协议字段 userinfo。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页",
    )
    perm_version: Optional[StrictInt] = Field(None, description="当前云端通讯录版本号")
    user_info: Optional[JSONObject] = Field(
        None, alias="userinfo", description="userinfo"
    )


class ReportAccessDataBody(TypedDict, total=False):
    """上报门禁通行记录的 JSON 业务字段.

    Attributes:
        access_data: 门禁数据，最多批量上报100条数据，必填。
    """

    access_data: Required[list[AccessRecord]]


class ReportAccessDataResponse(StatusResponse):
    """上报门禁通行记录的返回字段.

    Attributes:
        fail_list: 上报失败列表。
    """

    fail_list: Optional[list[JSONObject]] = Field(None, description="上报失败列表")


class ReportBioInfoResultBody(TypedDict, total=False):
    """上报成员识别信息变化结果的 JSON 业务字段.

    Attributes:
        oper_id: 设备操作标识。
        open_user_id: 录入成员的open_userid，oper_id不存在或者为空时生效，协议字段 open_userid。
        user_type: 成员类型，0 企业成员，2 家校学生，oper_id不存在或者为空时生效。
        bio_info_type: 上报生物信息结果类型，1 指纹，2 人脸，oper_id不存在或者为空时生效。
        err_msg: 识别信息录入事件的操作结果描述，如：设备离线，找不到人脸等，协议字段 errmsg。
        err_code: 识别信息录入事件的操作结果：0-录入成功；1-设备离线；其他失败-厂商自定义，协议字段 errcode，必填。
    """

    oper_id: str
    open_user_id: Annotated[str, Field(alias="open_userid")]
    user_type: IntOption[Literal[0, 2]]
    bio_info_type: IntOption[Literal[1, 2]]
    err_msg: Annotated[str, Field(alias="errmsg")]
    err_code: Required[Annotated[UInt32, Field(alias="errcode")]]


class ReportCheckInDataBody(TypedDict, total=False):
    """上报考勤打卡记录的 JSON 业务字段.

    Attributes:
        check_in_data: 打卡数据，最多批量上报100条数据，协议字段 checkin_data，必填。
    """

    check_in_data: Required[Annotated[list[DeviceCheckin], Field(alias="checkin_data")]]


class ReportCheckInDataResponse(StatusResponse):
    """上报考勤打卡记录的返回字段.

    Attributes:
        fail_list: 上报失败列表。
    """

    fail_list: Optional[list[JSONObject]] = Field(None, description="上报失败列表")


class ReportDeviceStatusBody(TypedDict, total=False):
    """更新设备状态的 JSON 业务字段.

    Attributes:
        online_status: 设备在线状态：1-在线，2-离线，必填。
        cur_version: 设备当前固件版本，最长32字节，必填。
        upgradable_version: 当前设备可升级的固件版本，最长32字节。
        upgradable_version_desc: 当前设备可升级固件信息的简要描述，最长256字节。
    """

    online_status: Required[IntOption[Literal[1, 2]]]
    cur_version: Required[Annotated[str, max_utf8_bytes(32)]]
    upgradable_version: Annotated[str, max_utf8_bytes(32)]
    upgradable_version_desc: Annotated[str, max_utf8_bytes(256)]


class ReportFirmwareUpgradeResultBody(TypedDict, total=False):
    """上报设备固件升级结果的 JSON 业务字段.

    Attributes:
        oper_id: 固件升级事件中携带的操作id，必填。
        cur_version: 设备当前固件版本，必填。
        err_msg: 固件升级结果描述，升级失败时请简短描述失败原因，协议字段 errmsg。
        err_code: 固件升级结果，0-升级成功，1-设备离线，其他失败-厂商自定义，协议字段 errcode，必填。
    """

    oper_id: Required[str]
    cur_version: Required[str]
    err_msg: Annotated[str, Field(alias="errmsg")]
    err_code: Required[Annotated[UInt32, Field(alias="errcode")]]


class ReportRemoteOpenResultBody(TypedDict, total=False):
    """上报远程开门结果的 JSON 业务字段.

    Attributes:
        oper_id: 远程开门指令的操作id，用户发起远程开门操作后，企业微信给厂商的回调中会携带操作id，必填。
        type: 上报类型 remote_open_door 门禁app点击远程开门，scan_qrcode_open 扫码门禁开门，必填。
        err_msg: 远程开门事件的操作结果描述，如：设备离线等，协议字段 errmsg。
        err_code: 远程开门事件的操作结果：门禁远程开门指令执行结果，0：成功， 1：失败，协议字段 errcode，必填。
    """

    oper_id: Required[str]
    type: Required[Literal["remote_open_door", "scan_qrcode_open"]]
    err_msg: Annotated[str, Field(alias="errmsg")]
    err_code: Required[Annotated[UInt32, Field(alias="errcode")]]


class ReportTemperatureDataBody(TypedDict, total=False):
    """上报体温检测记录的 JSON 业务字段.

    Attributes:
        temperature_data: 温度数据，最多批量上报100条，必填。
    """

    temperature_data: Required[list[TemperatureRecord]]


class ReportTemperatureDataResponse(StatusResponse):
    """上报体温检测记录的返回字段.

    Attributes:
        fail_list: 上报失败列表。
    """

    fail_list: Optional[list[JSONObject]] = Field(None, description="上报失败列表")


class GetDeviceSecretBody(TypedDict, total=False):
    """获取设备授权密钥的 JSON 业务字段.

    Attributes:
        auth_code: 企业绑定设备时，企业微信回调的授权code，长度为64至512个字节。 仅支持消费一次，必填。
    """

    auth_code: Required[str]


class GetDeviceSecretResponse(StatusResponse):
    """获取设备授权密钥的返回字段.

    Attributes:
        device_secret: 设备授权密钥，最长为512字节。
        device_access_token: 设备access_token,最长为512字节。
        expires_in: 设备access_token超时时间（秒）。
    """

    device_secret: Optional[str] = Field(
        None, description="设备授权密钥，最长为512字节"
    )
    device_access_token: Optional[str] = Field(
        None, description="设备access_token,最长为512字节"
    )
    expires_in: Optional[StrictInt] = Field(
        None, description="设备access_token超时时间（秒）"
    )
