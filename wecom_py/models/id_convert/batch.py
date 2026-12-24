"""企业微信 id_convert.batch 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue, StatusResponse


class ExternalUserIdToPendingIdBody(TypedDict, total=False):
    """external_userid查询pending_id的 JSON 业务字段.

    Attributes:
        chat_id: 群id，如果有传入该参数，则只检查群主是否在可见范围，同时会忽略在该群以外的external_userid。如果不传入该参数，则只检查客户跟进人是否在可见范围内。
        external_user_id: 该授权企业的外部联系人ID，协议字段 external_userid，必填。
    """

    chat_id: str
    external_user_id: Required[Annotated[list[str], Field(alias="external_userid")]]


class ExternalUserIdToPendingIdResponse(StatusResponse):
    """external_userid查询pending_id的返回字段.

    Attributes:
        external_user_id: 该企业的外部联系人ID，协议字段 external_userid。
        pending_id: 该微信账号还未成为企业客户时，unionid_to_external_userid接口返回的临时外部联系人ID。
        result: 逐个客户的标识转换结果。
    """

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="该企业的外部联系人ID"
    )
    pending_id: JSONValue = Field(
        None,
        description="该微信账号还未成为企业客户时，unionid_to_external_userid接口返回的临时外部联系人ID",
    )
    result: Optional[list[JSONObject]] = Field(
        None, description="逐个客户的标识转换结果"
    )
