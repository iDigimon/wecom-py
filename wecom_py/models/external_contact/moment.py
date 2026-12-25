"""客户朋友圈发表任务与互动的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
)
from .content import CustomerAttachment, CustomerTagGroup, CustomerText, MemberScope


class MomentScope(RequestFields, total=False):
    """朋友圈的发送人与客户范围.

    Attributes:
        sender_list: 允许发送的成员及部门。
        external_contact_list: 可见客户标签。
    """

    sender_list: MemberScope
    external_contact_list: CustomerTagGroup


class AddMomentTaskBody(TypedDict, total=False):
    """创建发表任务的 JSON 业务字段.

    Attributes:
        text: 朋友圈正文，与 attachments 至少提供一项。
        attachments: 与 text 至少提供一项。可选择最多 9 张图片、1 个视频或 1 个链接，类型不能混用。
        visible_range: 指定的发表范围；若未指定，则表示执行者为应用可见范围内所有成员。
    """

    text: CustomerText
    attachments: list[CustomerAttachment]
    visible_range: MomentScope


class AddMomentTaskResponse(StatusResponse):
    """创建发表任务的返回字段.

    Attributes:
        job_id: 异步任务id，最大长度为64字节，24小时有效，协议字段 jobid。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节，24小时有效"
    )


class CancelMomentTaskBody(TypedDict, total=False):
    """停止发表企业朋友圈的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈id，可通过接口获取朋友圈企业发表的列表，必填。
    """

    moment_id: Required[str]


class GetMomentCommentsBody(TypedDict, total=False):
    """获取客户朋友圈的互动数据的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈id,仅支持企业发表的朋友圈id，必填。
        user_id: 成员标识，协议字段 userid，必填。
    """

    moment_id: Required[str]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetMomentCommentsResponse(StatusResponse):
    """获取客户朋友圈的互动数据的返回字段.

    Attributes:
        comment_list: 评论列表。
        like_list: 点赞列表。
    """

    comment_list: Optional[list[JSONObject]] = Field(None, description="评论列表")
    like_list: Optional[list[JSONObject]] = Field(None, description="点赞列表")


class GetMomentCustomerListBody(TypedDict, total=False):
    """获取客户朋友圈发表时选择的可见范围的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈id,仅支持企业发表的朋友圈id，必填。
        user_id: 成员标识，协议字段 userid，必填。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。
    """

    moment_id: Required[str]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    cursor: str
    limit: int


class GetMomentCustomerListResponse(StatusResponse):
    """获取客户朋友圈发表时选择的可见范围的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        customer_list: 成员可见客户列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    customer_list: Optional[list[JSONObject]] = Field(
        None, description="成员可见客户列表"
    )


class GetMomentListBody(TypedDict, total=False):
    """获取企业全部的发表列表的 JSON 业务字段.

    Attributes:
        start_time: 朋友圈记录开始时间。Unix时间戳，必填。
        end_time: 朋友圈记录结束时间。Unix时间戳，必填。
        creator: 朋友圈创建人的userid。
        filter_type: 朋友圈类型。0：企业发表 1：个人发表 2：所有，包括个人创建以及企业创建，默认情况下为所有类型。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。
    """

    start_time: Required[int]
    end_time: Required[int]
    creator: str
    filter_type: IntOption[Literal[0, 1, 2]]
    cursor: str
    limit: int


class GetMomentListResponse(StatusResponse):
    """获取企业全部的发表列表的返回字段.

    Attributes:
        next_cursor: 分页游标，下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        moment_list: 朋友圈列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    moment_list: Optional[list[JSONObject]] = Field(None, description="朋友圈列表")


class GetMomentSendResultBody(TypedDict, total=False):
    """获取客户朋友圈发表后的可见客户列表的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈id,仅支持企业发表的朋友圈id，必填。
        user_id: 成员标识，协议字段 userid，必填。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。
    """

    moment_id: Required[str]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    cursor: str
    limit: int


class GetMomentSendResultResponse(StatusResponse):
    """获取客户朋友圈发表后的可见客户列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        customer_list: 成员发送成功客户列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    customer_list: Optional[list[JSONObject]] = Field(
        None, description="成员发送成功客户列表"
    )


class GetMomentTaskBody(TypedDict, total=False):
    """获取客户朋友圈企业发表的列表的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈id,仅支持企业发表的朋友圈id，必填。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。
    """

    moment_id: Required[str]
    cursor: str
    limit: int


class GetMomentTaskResponse(StatusResponse):
    """获取客户朋友圈企业发表的列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        task_list: 发表任务列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    task_list: Optional[list[JSONObject]] = Field(None, description="发表任务列表")


class GetMomentTaskResultResponse(StatusResponse):
    """获取任务创建结果的返回字段.

    Attributes:
        status: 任务状态，整型，1表示开始创建任务，2表示正在创建任务中，3表示创建任务已完成。
        type: 当前业务类型。
        result: 详细的处理结果。
    """

    status: Optional[StrictInt] = Field(
        None,
        description="任务状态，整型，1表示开始创建任务，2表示正在创建任务中，3表示创建任务已完成",
    )
    type: Optional[str] = Field(
        None, description="操作类型，字节串，此处固定为add_moment_task"
    )
    result: Optional[JSONObject] = Field(None, description="详细的处理结果")
