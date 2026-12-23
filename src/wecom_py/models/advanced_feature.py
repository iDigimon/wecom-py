"""企业微信 advanced_feature 数据模型."""

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import JSONObject, JSONValue
from ..core.models import StatusResponse as StatusResponse


class GetApplyIdListBody(TypedDict, total=False):
    """批量获取申请单ID的 JSON 业务字段.

    Attributes:
        business_type: 申请的高级账号类型1-邮件 2-文档 3-微盘 4-会议，必填。
        limit: 分页查询的数据上限。默认100，最大200注意：不保证每次返回的数据刚好为指定limit，须用返回的has_more判断是否继续请求。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        req_type: 0-所有 1-仅api单 2-非api 申请单， 默认为0。
    """

    business_type: Required[int]
    limit: int
    cursor: str
    req_type: int


class GetApplyIdListResponse(StatusResponse):
    """批量获取申请单ID的返回字段.

    Attributes:
        next_cursor: 分页请求的下一页游标。
        apply_id_list: 申请id列表。
        has_more: 是否还有下一页数据。
    """

    next_cursor: JSONValue = Field(None, description="分页请求的下一页游标")
    apply_id_list: JSONValue = Field(None, description="申请id列表")
    has_more: JSONValue = Field(None, description="是否还有下一页数据")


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

    approval_info: JSONValue = Field(None, description="approval_info")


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
    approval_status: Required[int]
    apply_id: Required[str]
    approval_url: Required[str]
    process_list: JSONObject
