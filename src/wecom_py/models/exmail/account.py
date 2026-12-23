"""企业微信 exmail.account 数据模型."""

from typing import Annotated, Union

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import StatusResponse as StatusResponse


class ActEmailBody(TypedDict, total=False):
    """禁用/启用邮箱账号的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        public_email_id: 业务邮箱ID,userid与publicemail_id至少应该传一项，同时传则只操作userid，协议字段 publicemail_id。
        type: 1启用，2禁用，必填。
    """

    user_id: Annotated[str, Field(alias="userid")]
    public_email_id: Annotated[Union[int, str], Field(alias="publicemail_id")]
    type: Required[int]
