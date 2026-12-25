"""打印机、扫描文件与打印任务的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    IntOption,
    JSONObject,
    StatusResponse,
    UInt32,
)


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

    download_url: Optional[str] = Field(None, description="下载链接")
    encoding_aes_key: Optional[str] = Field(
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

    printer_job_list: Optional[list[JSONObject]] = Field(
        None, description="打印任务列表"
    )
    next_cursor: Optional[str] = Field(
        None, description="请求偏移量，当没有next_cursor时表示列表已拉完"
    )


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
