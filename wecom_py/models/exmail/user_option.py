"""企业微信 exmail.user_option 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, RequestFields
from ...core.models import StatusResponse as StatusResponse


class MailOptionItem(RequestFields, total=False):
    """企业邮箱选项.

    Attributes:
        type: 设置项类型。
        value: 选项值。
    """

    type: int
    value: str


class MailOptions(RequestFields, total=False):
    """企业邮箱配置.

    Attributes:
        list: 要修改的设置项。
    """

    list: list[MailOptionItem]


class GetBody(TypedDict, total=False):
    """获取用户功能属性的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        type: 功能设置属性类型 1: 强制启用安全登录 2: IMAP/SMTP服务 3: POP/SMTP服务 4: 是否启用安全登录，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    type: Required[list[int]]


class GetResponse(StatusResponse):
    """获取用户功能属性的返回字段.

    Attributes:
        option: 用户的邮箱设置。
    """

    option: JSONValue = Field(None, description="option")


class UpdateBody(TypedDict, total=False):
    """更改用户功能属性的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        option: 用户的邮箱设置。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    option: MailOptions
