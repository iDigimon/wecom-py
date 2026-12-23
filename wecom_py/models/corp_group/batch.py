"""企业微信 corp_group.batch 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, StatusResponse


class ExternalUserIdToPendingIdBody(TypedDict, total=False):
    """external_userid查询pending_id的 JSON 业务字段.

    Attributes:
        chat_id: 群id，如果有传入该参数，则只检查群主是否在可见范围，同时会忽略在该群以外的external_userid。如果不传入该参数，则只检查客户跟进人是否在可见范围内。
        external_user_id: 上游或下游企业外部联系人id，最多同时查询100个，协议字段 external_userid，必填。
    """

    chat_id: str
    external_user_id: Required[Annotated[list[str], Field(alias="external_userid")]]


class ExternalUserIdToPendingIdResponse(StatusResponse):
    """external_userid查询pending_id的返回字段.

    Attributes:
        result: 转换结果。
    """

    result: JSONValue = Field(None, description="转换结果")
