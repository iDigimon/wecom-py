"""企业微信 open_hw.device 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    IntOption,
    JSONValue,
    RequestFields,
    UInt32,
    max_utf8_bytes,
)
from ...core.models import StatusResponse as StatusResponse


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

    device_detail: JSONValue = Field(None, description="device_detail")


class GetPrinterJobDownloadUrlBody(TypedDict, total=False):
    """获取打印文件的 JSON 业务字段.

    Attributes:
        job_id: 下载任务的id，协议字段 jobid，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class GetPrinterJobDownloadUrlResponse(StatusResponse):
    """获取打印文件的返回字段.

    Attributes:
        download_url: 下载链接。
        encoding_aes_key: Base64编码后的加密密钥，协议字段 encoding_aeskey。
    """

    download_url: JSONValue = Field(None, description="下载链接")
    encoding_aes_key: JSONValue = Field(
        None, alias="encoding_aeskey", description="Base64编码后的加密密钥"
    )


class GetPrinterJobListBody(TypedDict, total=False):
    """获取打印任务列表的 JSON 业务字段.

    Attributes:
        open_user_id: 成员id，协议字段 open_userid，必填。
        status: 任务状态： 0：获取未打印的任务； 1：获取打印成功的任务；2：获取打印失败的任务；不填则获取所有任务。
        cursor: 请求偏移量。
        limit: 本次请求任务数，不填默认为100，最大为200。
        begin_time: 打印任务起始时间。
        end_time: 打印任务结束时间。
        job_id_list: 任务id列表 ，最大支持传入200个jobid，协议字段 jobid_list。
    """

    open_user_id: Required[Annotated[str, Field(alias="open_userid")]]
    status: IntOption[Literal[0, 1, 2]]
    cursor: str
    limit: Annotated[int, Field(ge=0, le=200)]
    begin_time: UInt32
    end_time: UInt32
    job_id_list: Annotated[list[str], Field(alias="jobid_list", max_length=200)]


class GetPrinterJobListResponse(StatusResponse):
    """获取打印任务列表的返回字段.

    Attributes:
        printer_job_list: 打印任务列表。
        next_cursor: 请求偏移量，当没有next_cursor时表示列表已拉完。
    """

    printer_job_list: JSONValue = Field(None, description="打印任务列表")
    next_cursor: JSONValue = Field(
        None, description="请求偏移量，当没有next_cursor时表示列表已拉完"
    )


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

    user_info: JSONValue = Field(None, alias="userinfo", description="userinfo")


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

    next_cursor: JSONValue = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页",
    )
    perm_version: JSONValue = Field(None, description="当前云端通讯录版本号")
    user_info: JSONValue = Field(None, alias="userinfo", description="userinfo")


class PushScanFileBody(TypedDict, total=False):
    """上传扫描文件的 JSON 业务字段.

    Attributes:
        open_user_id: 用户id，协议字段 open_userid，必填。
        file_name: 文件名，协议字段 filename，必填。
        media_id: 上传扫描文件后取得的临时素材 ID。
        download_url: cdn下载链接，由厂商侧提供（如有），没有cdn能力的厂商可以使用mediaid，当传入download_url时，接口会忽略mediaid字段。
        auth_code: 上传扫描文件auth_code 参见 auth_code字段，必填。
    """

    open_user_id: Required[Annotated[str, Field(alias="open_userid")]]
    file_name: Required[Annotated[str, Field(alias="filename")]]
    media_id: str
    download_url: str
    auth_code: Required[str]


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

    fail_list: JSONValue = Field(None, description="上报失败列表")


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

    fail_list: JSONValue = Field(None, description="上报失败列表")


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


class ReportPrinterJobStatusBody(TypedDict, total=False):
    """上报打印任务状态的 JSON 业务字段.

    Attributes:
        job_id: 下载任务的id，协议字段 jobid，必填。
        status: 打印结果，1 失败，2 成功，必填。
        err_code: 打印失败时的错误码，status 为 1 时必填，协议字段 errcode。
        err_msg: UTF-8 编码的打印失败说明，status 为 1 时必填，协议字段 errmsg。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    status: Required[IntOption[Literal[1, 2]]]
    err_code: Annotated[UInt32, Field(alias="errcode")]
    err_msg: Annotated[str, Field(alias="errmsg")]


class ReportPrinterStatusBody(TypedDict, total=False):
    """上报打印机状态变更的 JSON 业务字段.

    Attributes:
        status: 1：打印机正常 2：打印机异常，必填。
        exception: 异常描述，必须是utf8编码，当status为2时必填。
    """

    status: Required[IntOption[Literal[1, 2]]]
    exception: str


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

    fail_list: JSONValue = Field(None, description="上报失败列表")


class SetPrinterJobTransResultBody(TypedDict, total=False):
    """返回转码后的打印文件的 JSON 业务字段.

    Attributes:
        job_id: 转码任务id，协议字段 jobid，必填。
        setting_version: 预览转码设置列表 版本号，当用户更改打印配置选项时，version自增，服务商只需要对接收到的最新version进行转码即可，必填。
        type: 0: pdf , 1: jpg ，默认为0。
        page: 当前media_id / download_url 内容图片对应的页码，仅当type为 1时有效且参数必传，页码从1开始。
        page_size: 转码后的 pdf总页数 / 图片总张数，必填。
        media_id: 二进制对应的mediaid。
        download_url: cdn下载链接，由厂商侧提供（如有），没有cdn能力的厂商可以使用mediaid，当传入download_url时，接口会忽略mediaid字段。
        err_code: 转码失败错误码，协议字段 errcode。
        err_msg: 转码失败错误描述，协议字段 errmsg。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    setting_version: Required[UInt32]
    type: BinaryFlag
    page: UInt32
    page_size: Required[UInt32]
    media_id: str
    download_url: str
    err_code: Annotated[int, Field(alias="errcode")]
    err_msg: Annotated[str, Field(alias="errmsg")]
