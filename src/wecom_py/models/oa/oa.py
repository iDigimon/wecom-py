"""企业微信 oa.oa 数据模型."""

from typing import Annotated, Union

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue, StatusResponse


class ApplyEventBody(TypedDict, total=False):
    """提交审批申请的 JSON 业务字段.

    Attributes:
        creator_user_id: 申请人userid，此审批申请将以此员工身份提交，申请人需在应用可见范围内，协议字段 creator_userid，必填。
        template_id: 模板id。可在“获取审批申请详情”、“审批状态变化回调通知”中获得，也可在审批模板的模板编辑页面链接中获得。暂不支持通过接口提交[打卡补卡][调班]模板审批单，必填。
        use_template_approver: 审批人模式：0-通过接口指定审批人、抄送人（此时process参数必填）; 1-使用此模板在管理后台设置的审批流程(需要保证审批流程中没有“申请人自选”节点)，支持条件审批。默认为0。
        choose_department: 提单者提单部门id，不填默认为主部门。
        process: 新版流程列表。
        apply_data: 审批申请数据，可定义审批申请中各个控件的值，其中必填项必须有值，选填项可为空，数据结构同“获取审批申请详情”接口返回值中同名参数“apply_data”，必填。
        summary_list: 摘要信息，用于显示在审批通知卡片、审批列表的摘要信息，最多3行，必填。
    """

    creator_user_id: Required[Annotated[str, Field(alias="creator_userid")]]
    template_id: Required[str]
    use_template_approver: int
    choose_department: int
    process: JSONObject
    apply_data: Required[JSONObject]
    summary_list: Required[list[JSONObject]]


class ApplyEventResponse(StatusResponse):
    """提交审批申请的返回字段.

    Attributes:
        sp_no: 表单提交成功后，返回的表单编号。
    """

    sp_no: JSONValue = Field(None, description="表单提交成功后，返回的表单编号")


class GetApprovalDetailBody(TypedDict, total=False):
    """获取审批申请详情的 JSON 业务字段.

    Attributes:
        sp_no: 审批单编号，必填。
    """

    sp_no: Required[str]


class GetApprovalDetailResponse(StatusResponse):
    """获取审批申请详情的返回字段.

    Attributes:
        info: 审批申请详情。
    """

    info: JSONValue = Field(None, description="info")


class GetApprovalInfoBody(TypedDict, total=False):
    """批量获取审批单号的 JSON 业务字段.

    Attributes:
        start_time: 审批单提交的时间范围，开始时间，UNix时间戳，协议字段 starttime，必填。
        end_time: 审批单提交的时间范围，结束时间，Unix时间戳，协议字段 endtime，必填。
        new_cursor: 分页查询游标，默认为空串，后续使用返回的new_next_cursor进行分页拉取。
        size: 每页请求的审批记录数。
        filters: 筛选条件，可对批量拉取的审批申请设置约束条件，支持设置多个条件。
    """

    start_time: Required[Annotated[Union[str, int], Field(alias="starttime")]]
    end_time: Required[Annotated[Union[str, int], Field(alias="endtime")]]
    new_cursor: str
    size: int
    filters: list[JSONObject]


class GetApprovalInfoResponse(StatusResponse):
    """批量获取审批单号的返回字段.

    Attributes:
        sp_no_list: 审批单号列表，包含满足条件的审批申请。
    """

    sp_no_list: JSONValue = Field(
        None, description="审批单号列表，包含满足条件的审批申请"
    )


class GetTemplateDetailBody(TypedDict, total=False):
    """获取审批模板详情的 JSON 业务字段.

    Attributes:
        template_id: 模板的唯一标识id。可在“获取审批单据详情”、“审批状态变化回调通知”中获得，也可在审批模板的模板编辑页面浏览器Url链接中获得，必填。
    """

    template_id: Required[str]


class GetTemplateDetailResponse(StatusResponse):
    """获取审批模板详情的返回字段.

    Attributes:
        template_names: 模板名称，若配置了多语言则会包含中英文的模板名称，默认为zh_CN中文。
        template_content: 模板控件信息。
    """

    template_names: JSONValue = Field(
        None,
        description="模板名称，若配置了多语言则会包含中英文的模板名称，默认为zh_CN中文",
    )
    template_content: JSONValue = Field(None, description="模板控件信息")
