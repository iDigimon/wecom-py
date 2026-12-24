"""企业微信 media.media 数据模型."""

from dataclasses import dataclass
from typing import Annotated, Literal, Optional

import httpx
from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, JSONValue, max_utf8_bytes
from ...core.models import StatusResponse as StatusResponse
from ..multipart import (
    MediaUploadResponse as MediaUploadResponse,
)


@dataclass(frozen=True)
class MediaDownload:
    """临时素材的文件内容、HTTP 状态码和响应头，含分块下载的 Content-Range.

    Attributes:
        content: 本次下载的原始字节。
        status_code: HTTP 状态码。
        headers: 服务器返回的 HTTP 头。
    """

    content: bytes
    status_code: int
    headers: httpx.Headers


class GetUploadByUrlResultBody(TypedDict, total=False):
    """查询异步任务结果的 JSON 业务字段.

    Attributes:
        job_id: 任务id。可通过此jobid查询结果，协议字段 jobid，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid"), max_utf8_bytes(128)]]


class GetUploadByUrlResultResponse(StatusResponse):
    """查询异步任务结果的返回字段.

    Attributes:
        status: 任务状态。
        detail: 结果明细。
    """

    status: JSONValue = Field(None, description="任务状态")
    detail: Optional[JSONObject] = Field(None, description="结果明细")


class UploadByUrlBody(TypedDict, total=False):
    """生成异步上传任务的 JSON 业务字段.

    Attributes:
        scene: 传 1 上传客户联系入群欢迎语素材，必填。
        type: 媒体类型，video 表示视频，file 表示普通文件，必填。
        file_name: 文件名，标识文件展示的名称。比如，使用该media_id发消息时，展示的文件名由该字段控制。不超过128字节，协议字段 filename，必填。
        url: 目标资源地址，必填。
        md5: 文件md5。对比从url下载下来的文件md5是否一致。不超过32字节，必填。
    """

    scene: Required[IntOption[Literal[1]]]
    type: Required[Literal["video", "file"]]
    file_name: Required[Annotated[str, Field(alias="filename"), max_utf8_bytes(128)]]
    url: Required[Annotated[str, max_utf8_bytes(1024)]]
    md5: Required[Annotated[str, max_utf8_bytes(32)]]


class UploadByUrlResponse(StatusResponse):
    """生成异步上传任务的返回字段.

    Attributes:
        job_id: 任务id，协议字段 jobid。
    """

    job_id: JSONValue = Field(None, alias="jobid", description="任务id")


class UploadImgResponse(StatusResponse):
    """上传图片的返回字段.

    Attributes:
        url: 上传后得到的图片URL。
    """

    url: JSONValue = Field(None, description="上传后得到的图片URL")
