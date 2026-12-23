"""企业微信 security.security 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, JSONValue, StatusResponse


class GetFileOperRecordBody(TypedDict, total=False):
    """查询成员的文件操作记录的 JSON 业务字段.

    Attributes:
        start_time: 开始时间，必填。
        end_time: 结束时间，开始时间到结束时间的范围不能超过14天，必填。
        user_id_list: 需要查询的文件操作者的userid，单次最多可以传`100`个用户，协议字段 userid_list。
        operation: 参考。
        cursor: 由企业微信后台返回，第一次调用可不填。
        limit: 限制返回的条数，最多设置为`1000`。
    """

    start_time: Required[int]
    end_time: Required[int]
    user_id_list: Annotated[list[str], Field(alias="userid_list")]
    operation: JSONObject
    cursor: str
    limit: int


class GetFileOperRecordResponse(StatusResponse):
    """查询成员的文件操作记录的返回字段.

    Attributes:
        has_more: 是否还有更多数据。
        next_cursor: 仅has_more值为true时返回该字段，下一次调用将该值填到cursor字段，以实现分页查询。
        record_list: 符合查询条件的操作记录。
    """

    has_more: Optional[bool] = Field(None, description="是否还有更多数据")
    next_cursor: Optional[str] = Field(
        None,
        description="仅has_more值为true时返回该字段，下一次调用将该值填到cursor字段，以实现分页查询",
    )
    record_list: JSONValue = Field(None, description="record_list")


class GetScreenOperRecordBody(TypedDict, total=False):
    """查询成员的截屏及录屏操作记录的 JSON 业务字段.

    Attributes:
        start_time: 开始时间，必填。
        end_time: 结束时间，开始时间到结束时间的范围不能超过14天，必填。
        user_id_list: 需要查询的截屏操作者的userid，单次最多可以传`100`个用户。设置的userid需要在应用的可见范围内，协议字段 userid_list。
        department_id_list: 需要查询的截屏操作者部门的department_id，单次最多可以传`100`个部门id。设置的department_id需要在应用的可见范围内。
        screen_shot_type: 截屏内容的类型，不设置默认为全部1: 聊天2: 通讯录3: 邮件4: 文件5: 日程6: 其他。
        cursor: 由企业微信后台返回，第一次调用可不填。
        limit: 限制返回的条数，最多设置为`1000`。
    """

    start_time: Required[int]
    end_time: Required[int]
    user_id_list: Annotated[list[str], Field(alias="userid_list")]
    department_id_list: list[int]
    screen_shot_type: int
    cursor: str
    limit: int


class GetScreenOperRecordResponse(StatusResponse):
    """查询成员的截屏及录屏操作记录的返回字段.

    Attributes:
        has_more: 是否还有更多数据。
        next_cursor: 仅has_more值为true时返回该字段，下一次调用将该值填到cursor字段，以实现分页查询。
        record_list: 符合查询条件的操作记录。
    """

    has_more: Optional[bool] = Field(None, description="是否还有更多数据")
    next_cursor: Optional[str] = Field(
        None,
        description="仅has_more值为true时返回该字段，下一次调用将该值填到cursor字段，以实现分页查询",
    )
    record_list: JSONValue = Field(None, description="record_list")


class GetServerDomainIpResponse(StatusResponse):
    """获取企业微信域名IP信息的返回字段.

    Attributes:
        domain_list: 服务端域名列表。
        ip_list: 服务端 IP 地址列表。
    """

    domain_list: JSONValue = Field(None, description="domain_list")
    ip_list: JSONValue = Field(None, description="ip_list")
