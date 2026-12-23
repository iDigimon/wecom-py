"""企业微信 external_contact.group_welcome_template 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue
from ...core.models import StatusResponse as StatusResponse


class AddBody(TypedDict, total=False):
    """添加入群欢迎语素材的 JSON 业务字段.

    Attributes:
        text: 文本消息内容。
        image: 图片消息内容。
        link: 链接信息。
        mini_program: 小程序消息内容，协议字段 miniprogram。
        file: 文件消息内容。
        video: 视频消息内容。
        agent_id: 企业应用标识，协议字段 agentid。
        notify: 是否通知成员将这条入群欢迎语应用到客户群中，0-不通知，1-通知， **不填则通知**。
    """

    text: JSONObject
    image: JSONObject
    link: JSONObject
    mini_program: Annotated[JSONObject, Field(alias="miniprogram")]
    file: JSONObject
    video: JSONObject
    agent_id: Annotated[int, Field(alias="agentid")]
    notify: int


class AddResponse(StatusResponse):
    """添加入群欢迎语素材的返回字段.

    Attributes:
        template_id: 欢迎语素材id。
    """

    template_id: JSONValue = Field(None, description="欢迎语素材id")


class DelBody(TypedDict, total=False):
    """删除入群欢迎语素材的 JSON 业务字段.

    Attributes:
        template_id: 欢迎语素材id，必填。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    template_id: Required[str]
    agent_id: Annotated[int, Field(alias="agentid")]


class EditBody(TypedDict, total=False):
    """编辑入群欢迎语素材的 JSON 业务字段.

    Attributes:
        template_id: 欢迎语素材id，必填。
        text: 文本消息内容。
        image: 图片消息内容。
        link: 链接信息。
        mini_program: 小程序消息内容，协议字段 miniprogram。
        file: 文件消息内容。
        video: 视频消息内容。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    template_id: Required[str]
    text: JSONObject
    image: JSONObject
    link: JSONObject
    mini_program: Annotated[JSONObject, Field(alias="miniprogram")]
    file: JSONObject
    video: JSONObject
    agent_id: Annotated[int, Field(alias="agentid")]


class GetBody(TypedDict, total=False):
    """获取入群欢迎语素材的 JSON 业务字段.

    Attributes:
        template_id: 欢迎语素材id，必填。
    """

    template_id: Required[str]


class GetResponse(StatusResponse):
    """获取入群欢迎语素材的返回字段.

    Attributes:
        text: 文本消息内容。
        image: 图片消息内容。
        link: 链接信息。
        mini_program: 小程序消息内容，协议字段 miniprogram。
        file: 文件消息内容。
        video: 视频消息内容。
    """

    text: JSONValue = Field(None, description="text")
    image: JSONValue = Field(None, description="image")
    link: JSONValue = Field(None, description="link")
    mini_program: JSONValue = Field(
        None, alias="miniprogram", description="miniprogram"
    )
    file: JSONValue = Field(None, description="file")
    video: JSONValue = Field(None, description="video")
