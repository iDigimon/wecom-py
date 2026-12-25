"""企业微信 dial 数据模型."""

from typing import Optional

from pydantic import Field
from typing_extensions import TypedDict

from ..core.models import JSONObject, StatusResponse


class GetDialRecordBody(TypedDict, total=False):
    """获取公费电话拨打记录的 JSON 业务字段.

    Attributes:
        start_time: 查询的起始时间戳。
        end_time: 查询的结束时间戳。
        offset: 分页查询的偏移量。
        limit: 分页查询的每页大小,默认为100条，如该参数大于100则按100处理。
    """

    start_time: int
    end_time: int
    offset: int
    limit: int


class GetDialRecordResponse(StatusResponse):
    """获取公费电话拨打记录的返回字段.

    Attributes:
        record: 通话记录。
    """

    record: Optional[list[JSONObject]] = Field(None, description="record")
