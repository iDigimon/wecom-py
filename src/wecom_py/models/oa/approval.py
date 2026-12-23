"""企业微信 oa.approval 数据模型."""

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, JSONValue, RequestFields
from ...core.models import StatusResponse as StatusResponse
from .content import LocalizedText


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

    template_id: JSONValue = Field(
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

    template_id: JSONValue = Field(None, description="模版创建成功后返回的模版id")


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
