"""企业微信 health 数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, StatusResponse


class GetHealthReportStatBody(TypedDict, total=False):
    """获取健康上报使用统计的 JSON 业务字段.

    Attributes:
        date: 具体某天的使用统计，最长支持获取30天前数据，必填。
    """

    date: Required[str]


class GetHealthReportStatResponse(StatusResponse):
    """获取健康上报使用统计的返回字段.

    Attributes:
        pv: 应用使用次数。
        uv: 应用使用成员数。
    """

    pv: Optional[StrictInt] = Field(None, description="应用使用次数")
    uv: Optional[StrictInt] = Field(None, description="应用使用成员数")


class GetReportAnswerBody(TypedDict, total=False):
    """获取用户填写答案的 JSON 业务字段.

    Attributes:
        job_id: 任务ID，协议字段 jobid，必填。
        date: 具体某天任务的填写答案，仅支持获取最近14天数据，必填。
        offset: 数据偏移量。
        limit: 拉取的数据量，最大值100。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    date: Required[str]
    offset: int
    limit: Annotated[int, Field(le=100)]


class GetReportAnswerResponse(StatusResponse):
    """获取用户填写答案的返回字段.

    Attributes:
        answers: 答案列表。
    """

    answers: Optional[list[JSONObject]] = Field(None, description="答案列表")


class GetReportJobInfoBody(TypedDict, total=False):
    """获取健康上报任务详情的 JSON 业务字段.

    Attributes:
        job_id: 任务ID，协议字段 jobid，必填。
        date: 具体某天任务详情，仅支持获取最近14天数据，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]
    date: Required[str]


class GetReportJobInfoResponse(StatusResponse):
    """获取健康上报任务详情的返回字段.

    Attributes:
        job_info: 上报任务详情。
    """

    job_info: Optional[JSONObject] = Field(None, description="job_info")


class GetReportJobIdsBody(TypedDict, total=False):
    """获取健康上报任务ID列表的 JSON 业务字段.

    Attributes:
        offset: 分页，偏移量, 默认为0。
        limit: 分页，预期请求的数据量，默认为100，取值范围 1 ~ 100。
    """

    offset: int
    limit: Annotated[int, Field(le=100, ge=1)]


class GetReportJobIdsResponse(StatusResponse):
    """获取健康上报任务ID列表的返回字段.

    Attributes:
        ending: 是否结束。
        job_ids: 任务id，协议字段 jobids。
    """

    ending: Optional[StrictInt] = Field(None, description="是否结束")
    job_ids: Optional[list[str]] = Field(None, alias="jobids", description="任务id")
