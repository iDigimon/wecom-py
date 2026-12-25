"""企业微信 meeting.record.record 数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, RequestFields
from ....core.models import StatusResponse as StatusResponse


class RecordingSharing(RequestFields, total=False):
    """会议录制文件的分享策略.

    Attributes:
        enable_sharing: 启用分享。
        sharing_auth_type: 访问权限类型。
        enable_password: 开启密码保护。
        password: 分享密码。
        enable_sharing_expire: 设置分享有效期。
        sharing_expire: 分享过期时间。
        allow_download: 允许下载录制文件。
    """

    enable_sharing: bool
    sharing_auth_type: int
    enable_password: bool
    password: str
    enable_sharing_expire: bool
    sharing_expire: int
    allow_download: bool


class DeleteBody(TypedDict, total=False):
    """删除会议录制的 JSON 业务字段.

    Attributes:
        meeting_record_id: 会议录制ID，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
    """

    meeting_record_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class DeleteFileBody(TypedDict, total=False):
    """删除单个录制文件的 JSON 业务字段.

    Attributes:
        record_file_id: 录制文件ID，必填。
        meeting_id: 会议D，协议字段 meetingid，必填。
    """

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetFileBody(TypedDict, total=False):
    """获取单个录制文件详情的 JSON 业务字段.

    Attributes:
        record_file_id: 会议录制ID，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
    """

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetFileListBody(TypedDict, total=False):
    """获取会议录制地址的 JSON 业务字段.

    Attributes:
        meeting_record_id: 会议录制ID，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
    """

    meeting_record_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetFileListResponse(StatusResponse):
    """获取会议录制地址的返回字段.

    Attributes:
        meeting_record_id: 会议录制 ID。
        meeting_id: 会议 ID，协议字段 meetingid。
        meeting_code: 会议 code。
        title: 会议主题。
        record_files: 直播录制文件列表，详见RecordFile。
    """

    meeting_record_id: Optional[str] = Field(None, description="会议录制 ID")
    meeting_id: Optional[str] = Field(None, alias="meetingid", description="会议 ID")
    meeting_code: Optional[str] = Field(None, description="会议 code")
    title: Optional[str] = Field(None, description="会议主题")
    record_files: Optional[list[JSONObject]] = Field(
        None, description="直播录制文件列表，详见RecordFile"
    )


class GetFileResponse(StatusResponse):
    """获取单个录制文件详情的返回字段.

    Attributes:
        record_file_id: 录制文件 ID。
        meeting_id: 会议ID，协议字段 meetingid。
        meeting_code: 入会码。
        view_address: 播放地址。
        download_address: 下载地址，默认6小时过期。
        download_address_file_type: 下载视频文件格式，例如：mp4。
        audio_address: 音频下载地址，默认6小时过期。
        audio_address_file_type: 下载音频文件格式，例如：m4a。
        meeting_summary: 会议纪要文件列表，详见Summary。
        ai_meeting_transcripts: 录制转写文件（智能优化版）列表，详见AITranscript。
        record_name: 录制文件名。
        start_time: 录制开始时间。
        end_time: 录制结束时间。
        meeting_record_name: 会议录制名。
    """

    record_file_id: Optional[str] = Field(None, description="录制文件 ID")
    meeting_id: Optional[str] = Field(None, alias="meetingid", description="会议ID")
    meeting_code: Optional[str] = Field(None, description="入会码")
    view_address: Optional[str] = Field(None, description="播放地址")
    download_address: Optional[str] = Field(None, description="下载地址，默认6小时过期")
    download_address_file_type: Optional[str] = Field(
        None, description="下载视频文件格式，例如：mp4"
    )
    audio_address: Optional[str] = Field(
        None, description="音频下载地址，默认6小时过期"
    )
    audio_address_file_type: Optional[str] = Field(
        None, description="下载音频文件格式，例如：m4a"
    )
    meeting_summary: Optional[Union[JSONObject, list[JSONObject]]] = Field(
        None, description="会议纪要文件列表，详见Summary"
    )
    ai_meeting_transcripts: Optional[list[JSONObject]] = Field(
        None, description="录制转写文件（智能优化版）列表，详见AITranscript"
    )
    record_name: Optional[str] = Field(None, description="录制文件名")
    start_time: Optional[Union[StrictInt, str]] = Field(
        None, description="录制开始时间"
    )
    end_time: Optional[Union[StrictInt, str]] = Field(None, description="录制结束时间")
    meeting_record_name: Optional[str] = Field(None, description="会议录制名")


class GetStatisticsBody(TypedDict, total=False):
    """获取录制文件访问统计的 JSON 业务字段.

    Attributes:
        meeting_record_id: 会议录制ID，必填。
        meeting_id: 会议标识，协议字段 meetingid。
        start_time: 查询起始时间戳，UNIX 时间戳（单位秒）。说明：默认展示最近31天的数据，时间区间不允许超过31天。
        end_time: 查询结束时间戳，UNIX 时间戳（单位秒）。说明：默认展示最近31天的数据，时间区间不允许超过31天。
    """

    meeting_record_id: Required[str]
    meeting_id: Annotated[str, Field(alias="meetingid")]
    start_time: int
    end_time: int


class GetStatisticsResponse(StatusResponse):
    """获取录制文件访问统计的返回字段.

    Attributes:
        summaries: 统计结果列表，详见Summary。
    """

    summaries: Optional[list[JSONObject]] = Field(
        None, description="统计结果列表，详见Summary"
    )


class ListBody(TypedDict, total=False):
    """获取会议录制列表的 JSON 业务字段.

    Attributes:
        meeting_id: 会议 ID，不为空时优先根据会议 ID 查询，协议字段 meetingid。
        meeting_code: 会议 code。
        start_time: 查询起始时间戳，UNIX 时间戳（单位秒）。说明：查询时间区间跨度不允许超过31天，必填。
        end_time: 查询结束时间戳，UNIX 时间戳（单位秒）。说明：查询时间区间跨度不允许超过31天，必填。
        user_id: 成员标识，协议字段 userid。
        cursor: 上一次调用时返回的next_cursor，初次调用可不传。
        limit: 单次查询返回的最大数量限制，默认为10，最大20。
    """

    meeting_id: Annotated[str, Field(alias="meetingid")]
    meeting_code: str
    start_time: Required[int]
    end_time: Required[int]
    user_id: Annotated[str, Field(alias="userid")]
    cursor: str
    limit: Annotated[int, Field(le=20, ge=1)]


class ListResponse(StatusResponse):
    """获取会议录制列表的返回字段.

    Attributes:
        record_meetings: 包含录制内容的会议列表。
        has_more: 是否还有下一页。
        next_cursor: 后续查询使用的游标。
        record_list: 会议录制列表。
    """

    record_meetings: Optional[list[JSONObject]] = Field(
        None, description="record_meetings"
    )
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    next_cursor: Optional[str] = Field(None, description="后续查询使用的游标")
    record_list: Optional[list[JSONObject]] = Field(None, description="会议录制列表")


class UpdateSharingConfigBody(TypedDict, total=False):
    """修改会议录制共享设置的 JSON 业务字段.

    Attributes:
        meeting_record_id: 会议录制ID，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
        sharing_config: 共享配置。
    """

    meeting_record_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    sharing_config: RecordingSharing
