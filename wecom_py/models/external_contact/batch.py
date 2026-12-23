"""企业微信 external_contact.batch 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, StatusResponse


class GetByUserBody(TypedDict, total=False):
    """批量获取客户详情的 JSON 业务字段.

    Attributes:
        user_id_list: 企业成员的userid列表，字符串类型，最多支持100个，协议字段 userid_list，必填。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取最大值。
    """

    user_id_list: Required[Annotated[list[str], Field(alias="userid_list")]]
    cursor: str
    limit: int


class GetByUserResponse(StatusResponse):
    """批量获取客户详情的返回字段.

    Attributes:
        external_contact_list: 符合条件的外部联系人列表。
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        fail_info: 未成功查询的对象及原因。
    """

    external_contact_list: JSONValue = Field(None, description="external_contact_list")
    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    fail_info: JSONValue = Field(None, description="fail_info")
