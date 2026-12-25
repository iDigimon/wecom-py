"""企业微信 advanced_feature 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field, StrictBool
from typing_extensions import Required, TypedDict

from ..core.models import IntOption, JSONObject, RequestFields
from ..core.models import StatusResponse as StatusResponse


class ApprovalNode(RequestFields, total=False):
    """高级功能审批节点.

    Attributes:
        current_approvers: 当前审批人成员标识列表。
        completed_approvers: 已处理成员标识列表。
        node_apv_status: 节点审批状态。
        node_apv_rel: 审批方式。
        apv_update_time: 审批状态更新时间戳。
    """

    current_approvers: list[str]
    completed_approvers: list[str]
    node_apv_status: int
    node_apv_rel: int
    apv_update_time: int


class ApprovalProcess(RequestFields, total=False):
    """高级功能审批流程.

    Attributes:
        node_list: 依次排列的审批节点。
    """

    node_list: list[ApprovalNode]


class GetApplyIdListBody(TypedDict, total=False):
    """批量获取申请单ID的 JSON 业务字段.

    Attributes:
        business_type: 高级账号类型，1 邮件，2 文档，3 微盘，4 会议，必填。
        limit: 分页查询的数据上限。默认100，最大200注意：不保证每次返回的数据刚好为指定limit，须用返回的has_more判断是否继续请求。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        req_type: 0-所有 1-仅api单 2-非api 申请单， 默认为0。
        user_id: 提出申请的成员 ID，协议字段 userid，必填。
    """

    business_type: Required[IntOption[Literal[1, 2, 3, 4]]]
    limit: Annotated[int, Field(ge=0, le=200)]
    cursor: str
    req_type: IntOption[Literal[0, 1, 2]]
    user_id: Required[Annotated[str, Field(alias="userid", min_length=1)]]


class GetApplyIdListResponse(StatusResponse):
    """批量获取申请单ID的返回字段.

    Attributes:
        next_cursor: 分页请求的下一页游标。
        apply_id_list: 申请id列表。
        has_more: 是否还有下一页数据。
    """

    next_cursor: Optional[str] = Field(None, description="分页请求的下一页游标")
    apply_id_list: Optional[list[str]] = Field(None, description="申请id列表")
    has_more: Optional[StrictBool] = Field(None, description="是否还有下一页数据")


class GetApprovalInfoBody(TypedDict, total=False):
    """获取申请单详细信息的 JSON 业务字段.

    Attributes:
        apply_id: 申请id，必填。
    """

    apply_id: Required[str]


class GetApprovalInfoResponse(StatusResponse):
    """获取申请单详细信息的返回字段.

    Attributes:
        approval_info: 审批单详情。
    """

    approval_info: Optional[JSONObject] = Field(None, description="approval_info")


class SetApprovalDetailBody(TypedDict, total=False):
    """设置审批单审批信息的 JSON 业务字段.

    Attributes:
        approval_id: 审批id，注意：应用生成审批id后，审批id和申请id是一一对应的，不可改变，必填。
        approval_status: 审批单状态：1-审批中; 2-已驳回; 3-已同意; 101-已撤销，必填。
        apply_id: 申请id，必填。
        approval_url: 审批详情页地址，必填。
        process_list: 审批流程节点列表。
    """

    approval_id: Required[str]
    approval_status: Required[IntOption[Literal[1, 2, 3, 101]]]
    apply_id: Required[str]
    approval_url: Required[str]
    process_list: ApprovalProcess
