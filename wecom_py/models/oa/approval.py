"""审批申请与模板的数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    JSONObject,
    RequestFields,
    StatusResponse,
)
from .content import LocalizedText, RecordFilter


class GetApprovalDataBody(TypedDict, total=False):
    """获取审批数据（旧）的 JSON 业务字段.

    Attributes:
        start_time: 获取审批记录的开始时间。Unix时间戳，协议字段 starttime，必填。
        end_time: 获取审批记录的结束时间。Unix时间戳，协议字段 endtime，必填。
        next_sp_num: 第一个拉取的审批单号，不填从该时间段的第一个审批单拉取，协议字段 next_spnum。
    """

    start_time: Required[Annotated[int, Field(alias="starttime")]]
    end_time: Required[Annotated[int, Field(alias="endtime")]]
    next_sp_num: Annotated[int, Field(alias="next_spnum")]


class GetApprovalDataResponse(StatusResponse):
    """获取审批数据（旧）的返回字段.

    Attributes:
        count: 拉取的审批单个数，最大值为100，当total参数大于100时，可运用next_spnum参数进行多次拉取。
        total: 时间段内的总审批单个数。
        next_sp_num: 拉取列表的最后一个审批单号，协议字段 next_spnum。
        data: 符合查询条件的审批数据。
    """

    count: Optional[StrictInt] = Field(
        None,
        description="拉取的审批单个数，最大值为100，当total参数大于100时，可运用next_spnum参数进行多次拉取",
    )
    total: Optional[StrictInt] = Field(None, description="时间段内的总审批单个数")
    next_sp_num: Optional[StrictInt] = Field(
        None, alias="next_spnum", description="拉取列表的最后一个审批单号"
    )
    data: Optional[list[JSONObject]] = Field(None, description="data")


class GetOpenApprovalDataBody(TypedDict, total=False):
    """查询应用审批单的当前状态的 JSON 业务字段.

    Attributes:
        third_no: 审批单号，由开发者自行定义，不可重复，协议字段 thirdNo，必填。
    """

    third_no: Required[Annotated[str, Field(alias="thirdNo")]]


class GetOpenApprovalDataResponse(StatusResponse):
    """查询应用审批单的当前状态的返回字段.

    Attributes:
        data: 符合查询条件的审批数据。
    """

    data: Optional[JSONObject] = Field(None, description="data")


class ControlProperty(RequestFields, total=False):
    """审批模板的控件属性.

    Attributes:
        control: 控件类型。
        id: 控件标识。
        title: 控件标题。
        placeholder: 输入提示。
        require: 是否必填。
        un_print: 是否不参与打印。
    """

    control: str
    id: str
    title: list[LocalizedText]
    placeholder: list[LocalizedText]
    require: BinaryFlag
    un_print: BinaryFlag


class Choice(RequestFields, total=False):
    """审批选项.

    Attributes:
        key: 选项标识。
        value: 选项文字。
    """

    key: str
    value: LocalizedText


class ChoiceConfig(RequestFields, total=False):
    """选择控件配置.

    Attributes:
        type: 选择方式。
        options: 可选项。
    """

    type: str
    options: list[Choice]


class ControlConfig(RequestFields, total=False):
    """按审批控件类型提供的配置.

    Attributes:
        selector: 选择控件参数。
    """

    selector: ChoiceConfig


class TemplateControl(RequestFields, total=False):
    """审批模板的控件定义.

    Attributes:
        property: 基础属性。
        config: 控件配置。
    """

    property: ControlProperty
    config: ControlConfig


class TemplateContent(RequestFields, total=False):
    """审批模板内容.

    Attributes:
        controls: 必填。控件定义列表。
    """

    controls: Required[list[TemplateControl]]


class CopyTemplateResponse(StatusResponse):
    """复制/更新模板到企业的返回字段.

    Attributes:
        template_id: 企业模板id，即将服务商模板复制/更新到企业后，企业审批应用中目标模板的id ，同一个服务商模板复制到不同企业，将获得不同的模板id。
    """

    template_id: Optional[str] = Field(
        None,
        description="企业模板id，即将服务商模板复制/更新到企业后，企业审批应用中目标模板的id ，同一个服务商模板复制到不同企业，将获得不同的模板id",
    )


class CreateTemplateBody(TypedDict, total=False):
    """创建审批模板的 JSON 业务字段.

    Attributes:
        template_name: 模版名称数组，必填。
        template_content: 审批模版控件设置，由多个表单控件及其内容组成，其中包含需要对控件赋值的信息，必填。
    """

    template_name: Required[list[LocalizedText]]
    template_content: Required[TemplateContent]


class CreateTemplateResponse(StatusResponse):
    """创建审批模板的返回字段.

    Attributes:
        template_id: 模版创建成功后返回的模版id。
    """

    template_id: Optional[str] = Field(None, description="模版创建成功后返回的模版id")


class UpdateTemplateBody(TypedDict, total=False):
    """更新审批模板的 JSON 业务字段.

    Attributes:
        template_id: 模版id，必填。
        template_name: 模版名称数组，必填。
        template_content: 审批模版控件设置，可以参考一节 template_content 参数说明，必填。
    """

    template_id: Required[str]
    template_name: Required[list[LocalizedText]]
    template_content: Required[TemplateContent]


class CopyTemplateBody(TypedDict):
    """Copy Template Body 字段.

    Attributes:
        open_template_id: 服务商审批模板的唯一标识id。可在“获取审批单据详情”、“审批状态变化回调通知”中获得，也可在服务商后台-应用管理-审批模板的模板编辑页面中获得。
    """

    open_template_id: str


class ProcessNode(RequestFields, total=False):
    """自定义审批流程节点.

    Attributes:
        type: 节点类型。
        apv_rel: 节点内的审批关系。
        userid: 审批或抄送成员 UserID 列表。
    """

    type: int
    apv_rel: int
    userid: list[str]


class ApprovalFlow(RequestFields, total=False):
    """自定义审批人.

    Attributes:
        process_type: 流程类型。
        node_list: 按处理顺序排列的节点。
    """

    process_type: int
    node_list: list[ProcessNode]


class ApprovalValue(RequestFields, total=False):
    """按控件类型填写的审批值.

    Attributes:
        text: 文本内容。
        new_number: 数字内容。
        new_money: 金额内容。
        date: 日期及精度。
        selector: 选项信息。
        files: 附件列表。
        members: 所选成员。
        departments: 所选部门。
    """

    text: str
    new_number: str
    new_money: str
    date: JSONObject
    selector: JSONObject
    files: list[JSONObject]
    members: list[JSONObject]
    departments: list[JSONObject]


class ApprovalControl(RequestFields, total=False):
    """一项表单控件的填充值.

    Attributes:
        control: 必填。控件类型。
        id: 必填。模板中的控件标识。
        value: 必填。当前控件的值。
    """

    control: Required[str]
    id: Required[str]
    value: Required[ApprovalValue]


class ApprovalData(RequestFields, total=False):
    """发起审批的表单内容.

    Attributes:
        contents: 必填。按模板填写的控件列表。
    """

    contents: Required[list[ApprovalControl]]


class ApprovalSummary(RequestFields, total=False):
    """审批摘要中的一行.

    Attributes:
        summary_info: 必填。各语言的摘要文字。
    """

    summary_info: Required[list[LocalizedText]]


class ApplyEventBody(TypedDict, total=False):
    """提交审批申请的 JSON 业务字段.

    Attributes:
        creator_user_id: 申请人userid，此审批申请将以此员工身份提交，申请人需在应用可见范围内，协议字段 creator_userid，必填。
        template_id: 模板id。可在“获取审批申请详情”、“审批状态变化回调通知”中获得，也可在审批模板的模板编辑页面链接中获得。暂不支持通过接口提交[打卡补卡][调班]模板审批单，必填。
        use_template_approver: 传 0 时自行指定审批流程。传 1 时使用管理后台配置的模板流程，模板中不能有“申请人自选”节点，必填。
        choose_department: 提单者提单部门id，不填默认为主部门。
        process: 自定义审批流程。use_template_approver 为 0 时必填。
        apply_data: 表单控件的标识、类型与填写值，须匹配审批模板并提供所有必填控件的值，必填。
        summary_list: 显示在审批消息中的摘要，最多 3 行，必填。
    """

    creator_user_id: Required[Annotated[str, Field(alias="creator_userid")]]
    template_id: Required[str]
    use_template_approver: Required[BinaryFlag]
    choose_department: int
    process: ApprovalFlow
    apply_data: Required[ApprovalData]
    summary_list: Required[list[ApprovalSummary]]


class ApplyEventResponse(StatusResponse):
    """提交审批申请的返回字段.

    Attributes:
        sp_no: 表单提交成功后，返回的表单编号。
    """

    sp_no: Optional[str] = Field(None, description="表单提交成功后，返回的表单编号")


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

    info: Optional[JSONObject] = Field(None, description="info")


class GetApprovalInfoBody(TypedDict, total=False):
    """批量获取审批单号的 JSON 业务字段.

    Attributes:
        start_time: 审批单提交时间范围的起点，Unix 时间戳（秒），协议字段 starttime，必填。
        end_time: 审批单提交时间范围的终点，Unix 时间戳（秒），协议字段 endtime，必填。
        new_cursor: 分页游标。首次传空字符串，后续传上次返回的 new_next_cursor，必填。
        size: 每页请求的审批记录数，取值为 1 到 100，必填。
        filters: 筛选条件，可对批量拉取的审批申请设置约束条件，支持设置多个条件。
    """

    start_time: Required[Annotated[Union[str, int], Field(alias="starttime")]]
    end_time: Required[Annotated[Union[str, int], Field(alias="endtime")]]
    new_cursor: Required[str]
    size: Required[Annotated[int, Field(le=100, ge=1)]]
    filters: list[RecordFilter]


class GetApprovalInfoResponse(StatusResponse):
    """批量获取审批单号的返回字段.

    Attributes:
        sp_no_list: 审批单号列表，包含满足条件的审批申请。
        new_next_cursor: 下一页游标，未返回时表示拉取结束。
    """

    sp_no_list: Optional[list[str]] = Field(
        None, description="审批单号列表，包含满足条件的审批申请"
    )
    new_next_cursor: Optional[str] = Field(
        None, description="下一页游标，未返回时表示拉取结束"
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

    template_names: Optional[list[JSONObject]] = Field(
        None,
        description="模板名称，若配置了多语言则会包含中英文的模板名称，默认为zh_CN中文",
    )
    template_content: Optional[JSONObject] = Field(None, description="模板控件信息")
