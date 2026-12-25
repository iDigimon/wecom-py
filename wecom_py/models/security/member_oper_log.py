"""成员操作日志与文件、屏幕操作记录的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
    UInt32,
    UInt64,
)


class ListBody(TypedDict, total=False):
    """获取成员操作记录的 JSON 业务字段.

    Attributes:
        start_time: 开始时间取值范围：不早于180天前，必填。
        end_time: 结束时间取值范围：大于start_time，小于当前时间。开始时间和结束时间之间的跨度不能超过7天，必填。
        oper_type: 要查询的操作类型。
        user_id: 成员标识，协议字段 userid。
        cursor: 分页游标。不填表示首页。
        limit: 最大记录数。不填默认最多获取400个记录取值范围：1 ~ 400`注意：不保证每次返回的数据刚好为指定limit`，必须用返回的 `has_more` 判断是否继续请求。
    """

    start_time: Required[UInt64]
    end_time: Required[UInt64]
    oper_type: UInt32
    user_id: Annotated[str, Field(alias="userid")]
    cursor: str
    limit: Annotated[int, Field(ge=0, le=400)]


class ListResponse(StatusResponse):
    """获取成员操作记录的返回字段.

    Attributes:
        has_more: 是否还有下一页。
        next_cursor: 下一页的分页游标。
        record_list: 记录列表。
    """

    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    next_cursor: Optional[str] = Field(None, description="下一页的分页游标")
    record_list: Optional[list[JSONObject]] = Field(None, description="记录列表")


class FileOperation(RequestFields, total=False):
    """文件操作筛选条件.

    Attributes:
        type: 操作类型。
        source: 文件来源。
    """

    type: int
    source: int


class GetFileOperRecordBody(TypedDict, total=False):
    """查询成员的文件操作记录的 JSON 业务字段.

    Attributes:
        start_time: 开始时间，必填。
        end_time: 结束时间，开始时间到结束时间的范围不能超过14天，必填。
        user_id_list: 需要查询的文件操作者的userid，单次最多可以传`100`个用户，协议字段 userid_list。
        operation: 按文件操作类型和来源筛选记录。
        cursor: 由企业微信后台返回，第一次调用可不填。
        limit: 限制返回的条数，最多设置为`1000`。
    """

    start_time: Required[int]
    end_time: Required[int]
    user_id_list: Annotated[list[str], Field(alias="userid_list")]
    operation: FileOperation
    cursor: str
    limit: Annotated[int, Field(le=1000)]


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
    record_list: Optional[list[JSONObject]] = Field(None, description="record_list")


class GetScreenOperRecordBody(TypedDict, total=False):
    """查询成员的截屏及录屏操作记录的 JSON 业务字段.

    Attributes:
        start_time: 开始时间，必填。
        end_time: 结束时间，开始时间到结束时间的范围不能超过14天，必填。
        user_id_list: 需要查询的截屏操作者的userid，单次最多可以传`100`个用户。设置的userid需要在应用的可见范围内，协议字段 userid_list。
        department_id_list: 需要查询的截屏操作者部门的department_id，单次最多可以传`100`个部门id。设置的department_id需要在应用的可见范围内。
        screen_shot_type: 截屏类别，1 聊天，2 通讯录，3 邮件，4 文件，5 日程，6 其他。省略时查询全部。
        cursor: 由企业微信后台返回，第一次调用可不填。
        limit: 限制返回的条数，最多设置为`1000`。
    """

    start_time: Required[int]
    end_time: Required[int]
    user_id_list: Annotated[list[str], Field(alias="userid_list")]
    department_id_list: list[int]
    screen_shot_type: IntOption[Literal[1, 2, 3, 4, 5, 6]]
    cursor: str
    limit: Annotated[int, Field(le=1000)]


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
    record_list: Optional[list[JSONObject]] = Field(None, description="record_list")
