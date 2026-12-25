"""企业微信 external_contact.group_welcome_template 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, JSONObject
from ...core.models import StatusResponse as StatusResponse
from .content import (
    CustomerImage,
    CustomerLink,
    CustomerMedia,
    CustomerMiniProgram,
    CustomerText,
)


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
        notify: 是否通知成员将这条入群欢迎语应用到客户群中，0-不通知，1-通知， 不填则通知。
    """

    text: CustomerText
    image: CustomerImage
    link: CustomerLink
    mini_program: Annotated[CustomerMiniProgram, Field(alias="miniprogram")]
    file: CustomerMedia
    video: CustomerMedia
    agent_id: Annotated[int, Field(alias="agentid")]
    notify: BinaryFlag


class AddResponse(StatusResponse):
    """添加入群欢迎语素材的返回字段.

    Attributes:
        template_id: 欢迎语素材id。
    """

    template_id: Optional[str] = Field(None, description="欢迎语素材id")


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
    text: CustomerText
    image: CustomerImage
    link: CustomerLink
    mini_program: Annotated[CustomerMiniProgram, Field(alias="miniprogram")]
    file: CustomerMedia
    video: CustomerMedia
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

    text: Optional[JSONObject] = Field(None, description="text")
    image: Optional[JSONObject] = Field(None, description="image")
    link: Optional[JSONObject] = Field(None, description="link")
    mini_program: Optional[JSONObject] = Field(
        None, alias="miniprogram", description="miniprogram"
    )
    file: Optional[JSONObject] = Field(None, description="file")
    video: Optional[JSONObject] = Field(None, description="video")
