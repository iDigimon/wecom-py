"""企业微信 exmail.user_option 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, JSONObject, RequestFields
from ...core.models import StatusResponse as StatusResponse


class MailOptionItem(RequestFields, total=False):
    """企业邮箱选项.

    Attributes:
        type: 设置项类型。
        value: 选项值。
    """

    type: Required[IntOption[Literal[1, 2, 3, 4]]]
    value: Required[Literal["0", "1"]]


class MailOptions(RequestFields, total=False):
    """企业邮箱配置.

    Attributes:
        list: 要修改的设置项。
    """

    list: Required[Annotated[list[MailOptionItem], Field(min_length=1)]]


class GetBody(TypedDict, total=False):
    """获取用户功能属性的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        type: 功能设置属性类型 1: 强制启用安全登录 2: IMAP/SMTP服务 3: POP/SMTP服务 4: 是否启用安全登录，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    type: Required[IntOption[Literal[1, 2, 3, 4]]]


class GetResponse(StatusResponse):
    """获取用户功能属性的返回字段.

    Attributes:
        type: 功能设置属性类型，1 至 4。
        value: 设置值，1 启用，0 关闭。
        option: 用户的邮箱设置。
    """

    type: Optional[int] = Field(None, description="功能设置属性类型")
    value: Optional[str] = Field(None, description="功能设置属性值")
    option: Optional[JSONObject] = Field(None, description="option")


class UpdateBody(TypedDict, total=False):
    """更改用户功能属性的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        option: 批量更新时使用的设置列表。
        type: 要更新的功能属性类型，1 到 4。
        value: 设置值，1 启用，0 关闭。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    option: MailOptions
    type: IntOption[Literal[1, 2, 3, 4]]
    value: Literal["0", "1"]
