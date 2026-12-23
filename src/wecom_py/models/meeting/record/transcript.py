"""企业微信 meeting.record.transcript 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, StatusResponse


class GetDetailBody(TypedDict, total=False):
    """获取录制转写详情的 JSON 业务字段.

    Attributes:
        record_file_id: 录制文件 ID，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
        pid: 查询的起始段落 ID。获取 pid 后（含）的段落，默认从0开始。示例："1111"。
        limit: 查询的段落数，默认查询全量数据。
    """

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    pid: str
    limit: int


class GetDetailResponse(StatusResponse):
    """获取录制转写详情的返回字段.

    Attributes:
        has_more: 如果传入 pid 或 limit 字段，且没有一次完全返回，则为 true。
        transcripts: 录制转写详情，详见Detail。
    """

    has_more: Optional[bool] = Field(
        None, description="如果传入 pid 或 limit 字段，且没有一次完全返回，则为 true"
    )
    transcripts: Optional[JSONObject] = Field(
        None, description="录制转写详情，详见Detail"
    )


class GetParagraphListBody(TypedDict, total=False):
    """获取录制转写段落信息的 JSON 业务字段.

    Attributes:
        record_file_id: 录制文件 ID，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
    """

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetParagraphListResponse(StatusResponse):
    """获取录制转写段落信息的返回字段.

    Attributes:
        audio_detect: 声纹识别状态。
        paragraphs: 段落列表，详见Paragraph。
    """

    audio_detect: Optional[int] = Field(None, description="声纹识别状态")
    paragraphs: Optional[list[JSONObject]] = Field(
        None, description="段落列表，详见Paragraph"
    )


class SearchBody(TypedDict, total=False):
    """获取录制转写搜索结果的 JSON 业务字段.

    Attributes:
        record_file_id: 会议录制文件ID，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
        text: 搜索的文本，必填。
    """

    record_file_id: Required[str]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    text: Required[str]


class SearchResponse(StatusResponse):
    """获取录制转写搜索结果的返回字段.

    Attributes:
        hits: 搜索结果列表，详见Result。
        timelines: 搜索结果时间戳对象列表，详见TimeLine。
    """

    hits: Optional[list[JSONObject]] = Field(
        None, description="搜索结果列表，详见Result"
    )
    timelines: Optional[list[JSONObject]] = Field(
        None, description="搜索结果时间戳对象列表，详见TimeLine"
    )
