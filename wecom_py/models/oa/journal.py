"""企业微信 oa.journal 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse, UInt32, UInt64
from .content import RecordFilter


class DownloadWeDriveFileBody(TypedDict, total=False):
    """下载微盘文件的 JSON 业务字段.

    Attributes:
        journal_uuid: 汇报记录id，协议字段 journaluuid，必填。
        file_id: 微盘fileid。返回的微盘附件fileid。必须是journaluuid对应的汇报关联的wedrive_files，协议字段 fileid，必填。
    """

    journal_uuid: Required[Annotated[str, Field(alias="journaluuid")]]
    file_id: Required[Annotated[str, Field(alias="fileid")]]


class DownloadWeDriveFileResponse(StatusResponse):
    """下载微盘文件的返回字段.

    Attributes:
        download_url: 下载请求url (有效期2个小时)。
        cookie_name: 下载请求带cookie的key。
        cookie_value: 下载请求带cookie的value。
    """

    download_url: Optional[str] = Field(None, description="下载请求url (有效期2个小时)")
    cookie_name: Optional[str] = Field(None, description="下载请求带cookie的key")
    cookie_value: Optional[str] = Field(None, description="下载请求带cookie的value")


class GetRecordDetailBody(TypedDict, total=False):
    """获取汇报记录详情的 JSON 业务字段.

    Attributes:
        journal_uuid: -不多于256字节，协议字段 journaluuid，必填。
    """

    journal_uuid: Required[Annotated[str, Field(alias="journaluuid")]]


class GetRecordDetailResponse(StatusResponse):
    """获取汇报记录详情的返回字段.

    Attributes:
        info: 汇报详情。
    """

    info: Optional[JSONObject] = Field(None, description="汇报详情")


class GetRecordListBody(TypedDict, total=False):
    """批量获取汇报记录单号的 JSON 业务字段.

    Attributes:
        start_time: 开始时间，协议字段 starttime，必填。
        end_time: 结束时间,开始时间和结束时间间隔不能超过一个月，协议字段 endtime，必填。
        cursor: 游标首次请求传0，非首次请求携带上一次请求返回的next_cursor，必填。
        limit: 拉取条数，必填。
        filters: 过滤条件。
    """

    start_time: Required[Annotated[UInt32, Field(alias="starttime")]]
    end_time: Required[Annotated[UInt32, Field(alias="endtime")]]
    cursor: Required[UInt32]
    limit: Required[UInt32]
    filters: list[RecordFilter]


class GetRecordListResponse(StatusResponse):
    """批量获取汇报记录单号的返回字段.

    Attributes:
        journal_uuid_list: 汇报记录id列表，协议字段 journaluuid_list。
        next_cursor: 下一次拉取游标。
        end_flag: 0代表还有数据，1代表已无数据，协议字段 endflag。
    """

    journal_uuid_list: Optional[list[str]] = Field(
        None, alias="journaluuid_list", description="汇报记录id列表"
    )
    next_cursor: Optional[int] = Field(None, description="下一次拉取游标")
    end_flag: Optional[int] = Field(
        None, alias="endflag", description="0代表还有数据，1代表已无数据"
    )


class GetStatListBody(TypedDict, total=False):
    """获取汇报统计数据的 JSON 业务字段.

    Attributes:
        template_id: 汇报表单id,不多于256字节，必填。
        start_time: 开始时间，协议字段 starttime，必填。
        end_time: 结束时间，时间区间最大长度为一年，协议字段 endtime，必填。
    """

    template_id: Required[str]
    start_time: Required[Annotated[UInt64, Field(alias="starttime")]]
    end_time: Required[Annotated[UInt64, Field(alias="endtime")]]


class GetStatListResponse(StatusResponse):
    """获取汇报统计数据的返回字段.

    Attributes:
        stat_list: 统计数据列表。
    """

    stat_list: Optional[list[JSONObject]] = Field(None, description="统计数据列表")
