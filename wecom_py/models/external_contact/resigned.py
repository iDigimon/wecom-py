"""企业微信 external_contact.resigned 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class TransferCustomerBody(TypedDict, total=False):
    """分配离职成员的客户的 JSON 业务字段.

    Attributes:
        handover_user_id: 原跟进成员的userid，协议字段 handover_userid，必填。
        takeover_user_id: 接替成员的userid，协议字段 takeover_userid，必填。
        external_user_id: 客户的external_userid列表，最多一次转移100个客户，协议字段 external_userid，必填。
    """

    handover_user_id: Required[Annotated[str, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[str, Field(alias="takeover_userid")]]
    external_user_id: Required[Annotated[list[str], Field(alias="external_userid")]]


class TransferCustomerResponse(StatusResponse):
    """分配离职成员的客户的返回字段.

    Attributes:
        customer: 客户及其接替结果。
    """

    customer: Optional[list[JSONObject]] = Field(None, description="customer")


class TransferResultBody(TypedDict, total=False):
    """查询客户接替状态的 JSON 业务字段.

    Attributes:
        handover_user_id: 原添加成员的userid，协议字段 handover_userid，必填。
        takeover_user_id: 接替成员的userid，协议字段 takeover_userid，必填。
        cursor: 分页查询的cursor，每个分页返回的数据不会超过1000条；不填或为空表示获取第一个分页。
    """

    handover_user_id: Required[Annotated[str, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[str, Field(alias="takeover_userid")]]
    cursor: str


class TransferResultResponse(StatusResponse):
    """查询客户接替状态的返回字段.

    Attributes:
        customer: 客户及其接替结果。
        next_cursor: 下个分页的起始cursor。
    """

    customer: Optional[list[JSONObject]] = Field(None, description="customer")
    next_cursor: Optional[str] = Field(None, description="下个分页的起始cursor")
