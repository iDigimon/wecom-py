"""企业微信 oa.approval 数据模型."""

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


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

    template_name: Required[list[JSONObject]]
    template_content: Required[JSONObject]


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
    template_name: Required[list[JSONObject]]
    template_content: Required[JSONObject]


class CopyTemplateBody(TypedDict):
    """Copy Template Body 字段.

    Attributes:
        open_template_id: 服务商审批模板的唯一标识id。可在“获取审批单据详情”、“审批状态变化回调通知”中获得，也可在服务商后台-应用管理-审批模板的模板编辑页面中获得。
    """

    open_template_id: str
