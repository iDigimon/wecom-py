"""企业微信 exmail.mail 数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import StatusResponse


class GetNewCountBody(TypedDict, total=False):
    """获取邮件未读数的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetNewCountResponse(StatusResponse):
    """获取邮件未读数的返回字段.

    Attributes:
        count: 成员邮箱中邮件未读数。
    """

    count: Optional[StrictInt] = Field(None, description="成员邮箱中邮件未读数")
