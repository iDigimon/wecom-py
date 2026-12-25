"""企业微信 meeting.vip 数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictBool
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class BatchAddJobResultBody(TypedDict, total=False):
    """查询分配高级功能账号结果的 JSON 业务字段.

    Attributes:
        job_id: 批量分配高级功能的任务id，协议字段 jobid，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class BatchAddJobResultResponse(StatusResponse):
    """查询分配高级功能账号结果的返回字段.

    Attributes:
        job_result: 执行任务结果详情。
    """

    job_result: Optional[JSONObject] = Field(None, description="执行任务结果详情")


class BatchDelJobResultBody(TypedDict, total=False):
    """查询取消高级功能账号结果的 JSON 业务字段.

    Attributes:
        job_id: 批量取消高级功能的任务id，协议字段 jobid，必填。
    """

    job_id: Required[Annotated[str, Field(alias="jobid")]]


class BatchDelJobResultResponse(StatusResponse):
    """查询取消高级功能账号结果的返回字段.

    Attributes:
        job_result: 执行任务结果详情。
    """

    job_result: Optional[JSONObject] = Field(None, description="执行任务结果详情")


class ListBody(TypedDict, total=False):
    """获取高级功能账号列表的 JSON 业务字段.

    Attributes:
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 每页记录数。
    """

    cursor: str
    limit: Annotated[int, Field(le=200)]


class ListResponse(StatusResponse):
    """获取高级功能账号列表的返回字段.

    Attributes:
        has_more: 是否还有更多数据未获取。
        next_cursor: 下一次请求的cursor值。
        user_id_list: 符合条件的企业成员userid列表，协议字段 userid_list。
    """

    has_more: Optional[StrictBool] = Field(None, description="是否还有更多数据未获取")
    next_cursor: Optional[str] = Field(None, description="下一次请求的cursor值")
    user_id_list: Optional[list[str]] = Field(
        None, alias="userid_list", description="符合条件的企业成员userid列表"
    )


class SubmitBatchAddJobBody(TypedDict, total=False):
    """分配高级功能账号的 JSON 业务字段.

    Attributes:
        user_id_list: 要分配高级功能的企业成员userid列表，单次操作最大限制100个，协议字段 userid_list，必填。
    """

    user_id_list: Required[
        Annotated[list[str], Field(alias="userid_list", max_length=100)]
    ]


class SubmitBatchAddJobResponse(StatusResponse):
    """分配高级功能账号的返回字段.

    Attributes:
        job_id: 批量分配高级功能的任务id，协议字段 jobid。
        invalid_user_id_list: 非法的userid 列表，不在应用可见范围的userid以及无法识别的userid，协议字段 invalid_userid_list。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="批量分配高级功能的任务id"
    )
    invalid_user_id_list: Optional[list[str]] = Field(
        None,
        alias="invalid_userid_list",
        description="非法的userid 列表，不在应用可见范围的userid以及无法识别的userid",
    )


class SubmitBatchDelJobBody(TypedDict, total=False):
    """取消高级功能账号的 JSON 业务字段.

    Attributes:
        user_id_list: 要撤销分配高级功能的企业成员userid列表，单次操作最多限制100个，协议字段 userid_list，必填。
    """

    user_id_list: Required[
        Annotated[list[str], Field(alias="userid_list", max_length=100)]
    ]


class SubmitBatchDelJobResponse(StatusResponse):
    """取消高级功能账号的返回字段.

    Attributes:
        job_id: 批量取消高级功能的任务id，协议字段 jobid。
        invalid_user_id_list: 非法的userid 列表，不在应用可见范围的useri以及无法识别的userid，协议字段 invalid_userid_list。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="批量取消高级功能的任务id"
    )
    invalid_user_id_list: Optional[list[str]] = Field(
        None,
        alias="invalid_userid_list",
        description="非法的userid 列表，不在应用可见范围的useri以及无法识别的userid",
    )
