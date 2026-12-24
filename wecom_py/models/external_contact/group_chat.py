"""客户群、进群方式与统计的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    IntOption,
    JSONValue,
    RequestFields,
    StatusResponse,
)


class OpenGidToChatIdBody(TypedDict, total=False):
    """客户群opengid转换的 JSON 业务字段.

    Attributes:
        open_gid: 小程序在微信获取到的群ID，协议字段 opengid，必填。
    """

    open_gid: Required[Annotated[str, Field(alias="opengid")]]


class OpenGidToChatIdResponse(StatusResponse):
    """客户群opengid转换的返回字段.

    Attributes:
        chat_id: 可用于获取客户群详情的群标识。
    """

    chat_id: Optional[str] = Field(None, description="可用于获取客户群详情的群标识")


class GroupOwners(RequestFields, total=False):
    """按客户群群主筛选.

    Attributes:
        userid_list: 群主的 UserID 列表。
    """

    userid_list: list[str]


class AddJoinWayBody(TypedDict, total=False):
    """配置客户群进群方式的 JSON 业务字段.

    Attributes:
        scene: 场景。1 - 群的小程序插件2 - 群的二维码插件，必填。
        remark: 联系方式的备注信息，用于助记，超过30个字符将被截断。
        auto_create_room: 当群满了后，是否自动新建群。0-否；1-是。 默认为1。
        room_base_name: 自动建群的群名前缀，当auto_create_room为1时有效。最长40个utf8字符。
        room_base_id: 自动建群的群起始序号，当auto_create_room为1时有效。
        chat_id_list: 使用此配置的客户群 ID 列表，最多 5 个。普通应用取当前群 ID，营销获客类应用通过选择客户群取得，必填。
        state: 企业自定义的state参数，用于区分不同的入群渠道。不超过30个UTF-8字符如果有设置此参数，在调用获取客户群详情接口时会返回每个群成员对应的该参数值，详见文末。
        mark_source: 是否标记客户添加来源为该应用创建的「加入群聊」, 默认值为true; 仅对「营销获客」应用生效。
        room_template_id: 群模版id，如配置了群模板id，则会忽略room_base_name/room_base_id这两个字段，以群模板配置为准。
    """

    scene: Required[int]
    remark: str
    auto_create_room: BinaryFlag
    room_base_name: str
    room_base_id: int
    chat_id_list: Required[Annotated[list[str], Field(max_length=5)]]
    state: str
    mark_source: bool
    room_template_id: int


class AddJoinWayResponse(StatusResponse):
    """配置客户群进群方式的返回字段.

    Attributes:
        config_id: 配置id。
    """

    config_id: JSONValue = Field(None, description="配置id")


class DelJoinWayBody(TypedDict, total=False):
    """删除客户群进群方式配置的 JSON 业务字段.

    Attributes:
        config_id: 配置id，必填。
    """

    config_id: Required[str]


class GetBody(TypedDict, total=False):
    """获取客户群详情的 JSON 业务字段.

    Attributes:
        chat_id: 客户群ID，必填。
        need_name: 是否需要返回群成员的名字group_chat.member_list.name。0-不返回；1-返回。默认不返回。
    """

    chat_id: Required[str]
    need_name: BinaryFlag


class GetJoinWayBody(TypedDict, total=False):
    """获取客户群进群方式配置的 JSON 业务字段.

    Attributes:
        config_id: 配置id，必填。
    """

    config_id: Required[str]


class GetJoinWayResponse(StatusResponse):
    """获取客户群进群方式配置的返回字段.

    Attributes:
        join_way: 配置详情。
    """

    join_way: JSONValue = Field(None, description="配置详情")


class GetNewExternalUserIdBody(TypedDict, total=False):
    """转换客户群成员external_userid的 JSON 业务字段.

    Attributes:
        chat_id: 客户群ID，必填。
        external_user_id_list: 旧外部联系人id列表，建议200个，最多不超过1000个，协议字段 external_userid_list，必填。
    """

    chat_id: Required[str]
    external_user_id_list: Required[
        Annotated[list[str], Field(alias="external_userid_list", max_length=1000)]
    ]


class GetNewExternalUserIdResponse(StatusResponse):
    """转换客户群成员external_userid的返回字段.

    Attributes:
        external_user_id: 外部联系人标识，协议字段 external_userid。
        new_external_user_id: 新外部联系人id，协议字段 new_external_userid。
    """

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="external_userid"
    )
    new_external_user_id: JSONValue = Field(
        None, alias="new_external_userid", description="新外部联系人id"
    )


class GetResponse(StatusResponse):
    """获取客户群详情的返回字段.

    Attributes:
        group_chat: 客户群详情。
    """

    group_chat: JSONValue = Field(None, description="客户群详情")


class GetRoomTemplateListBody(TypedDict, total=False):
    """获取群模板列表的 JSON 业务字段.

    Attributes:
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值100，默认值100。
    """

    cursor: str
    limit: Annotated[int, Field(le=100)]


class GetRoomTemplateListResponse(StatusResponse):
    """获取群模板列表的返回字段.

    Attributes:
        next_cursor: 分页游标，下次请求时填写以获取之后分页的记录。
        room_template_list: 群模板列表。
    """

    next_cursor: JSONValue = Field(
        None, description="分页游标，下次请求时填写以获取之后分页的记录"
    )
    room_template_list: JSONValue = Field(None, description="群模板列表")


class ListBody(TypedDict, total=False):
    """获取客户群列表的 JSON 业务字段.

    Attributes:
        status_filter: 客户群跟进状态过滤。0 - 所有列表(即不过滤)1 - 离职待继承2 - 离职继承中3 - 离职继承完成默认为0。
        owner_filter: 按客户群群主筛选的条件。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用不填。
        limit: 分页，预期请求的数据量，取值范围 1 ~ 1000，必填。
    """

    status_filter: IntOption[Literal[0, 1, 2, 3]]
    owner_filter: GroupOwners
    cursor: str
    limit: Required[Annotated[int, Field(le=1000, ge=1)]]


class ListResponse(StatusResponse):
    """获取客户群列表的返回字段.

    Attributes:
        group_chat_list: 客户群列表。
        next_cursor: 分页游标，下次请求时填写以获取之后分页的记录。
    """

    group_chat_list: JSONValue = Field(None, description="客户群列表")
    next_cursor: JSONValue = Field(
        None, description="分页游标，下次请求时填写以获取之后分页的记录"
    )


class OnJobTransferBody(TypedDict, total=False):
    """分配在职成员的客户群的 JSON 业务字段.

    Attributes:
        chat_id_list: 需要转群主的客户群ID列表。取值范围： 1 ~ 100，必填。
        new_owner: 新群主ID，必填。
    """

    chat_id_list: Required[list[str]]
    new_owner: Required[str]


class OnJobTransferResponse(StatusResponse):
    """分配在职成员的客户群的返回字段.

    Attributes:
        failed_chat_list: 没能成功继承的群。
    """

    failed_chat_list: JSONValue = Field(None, description="没能成功继承的群")


class StatisticBody(TypedDict, total=False):
    """按群主聚合的方式的 JSON 业务字段.

    Attributes:
        day_begin_time: 起始日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
        day_end_time: 结束日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。如果不填，默认同 day_begin_time（即默认取一天的数据）。
        owner_filter: 群主过滤。如果不填，表示获取应用可见范围内全部群主的数据（但是不建议这么用，如果可见范围人数超过1000人，为了防止数据包过大，会报错 81017）。
        order_by: 排序方式。1 - 新增群的数量2 - 群总数3 - 新增群人数4 - 群总人数默认为1。
        order_asc: 是否升序。0-否；1-是。默认降序。
        offset: 分页，偏移量, 默认为0。
        limit: 分页，预期请求的数据量，默认为500，取值范围 1 ~ 1000。
    """

    day_begin_time: Required[int]
    day_end_time: int
    owner_filter: GroupOwners
    order_by: int
    order_asc: BinaryFlag
    offset: int
    limit: Annotated[int, Field(le=1000, ge=1)]


class StatisticGroupByDayBody(TypedDict, total=False):
    """按自然日聚合的方式的 JSON 业务字段.

    Attributes:
        day_begin_time: 起始日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
        day_end_time: 结束日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。如果不填，默认同 day_begin_time（即默认取一天的数据）。
        owner_filter: 群主过滤。如果不填，表示获取应用可见范围内全部群主的数据（但是不建议这么用，如果可见范围人数超过1000人，为了防止数据包过大，会报错 81017）。
    """

    day_begin_time: Required[int]
    day_end_time: int
    owner_filter: GroupOwners


class StatisticGroupByDayResponse(StatusResponse):
    """按自然日聚合的方式的返回字段.

    Attributes:
        items: 记录列表。
    """

    items: JSONValue = Field(None, description="记录列表")


class StatisticResponse(StatusResponse):
    """按群主聚合的方式的返回字段.

    Attributes:
        total: 命中过滤条件的记录总个数。
        next_offset: 当前分页的下一个offset。
        items: 记录列表。
    """

    total: JSONValue = Field(None, description="命中过滤条件的记录总个数")
    next_offset: JSONValue = Field(None, description="当前分页的下一个offset")
    items: JSONValue = Field(None, description="记录列表")


class TransferBody(TypedDict, total=False):
    """分配离职成员的客户群的 JSON 业务字段.

    Attributes:
        chat_id_list: 需要转群主的客户群ID列表。取值范围： 1 ~ 100，必填。
        new_owner: 新群主ID，必填。
    """

    chat_id_list: Required[list[str]]
    new_owner: Required[str]


class TransferResponse(StatusResponse):
    """分配离职成员的客户群的返回字段.

    Attributes:
        failed_chat_list: 没能成功继承的群。
    """

    failed_chat_list: JSONValue = Field(None, description="没能成功继承的群")


class UpdateJoinWayBody(TypedDict, total=False):
    """更新客户群进群方式配置的 JSON 业务字段.

    Attributes:
        config_id: 配置id，必填。
        scene: 场景。1 - 群的小程序插件2 - 群的二维码插件，必填。
        remark: 联系方式的备注信息，用于助记，超过30个字符将被截断。
        auto_create_room: 当群满了后，是否自动新建群。0-否；1-是。 默认为1。
        room_base_name: 自动建群的群名前缀，当auto_create_room为1时有效。最长40个utf8字符。
        room_base_id: 自动建群的群起始序号，当auto_create_room为1时有效。
        chat_id_list: 使用此配置的客户群 ID 列表，最多 5 个。普通应用取当前群 ID，营销获客类应用通过选择客户群取得，必填。
        state: 企业自定义的state参数，用于区分不同的入群渠道。不超过30个UTF-8字符如果有设置此参数，在调用获取客户群详情接口时会返回每个群成员对应的该参数值，详见文末。
        mark_source: 是否标记客户添加来源为该应用创建的「加入群聊」, 默认值为true; 仅对「营销获客」应用生效。
        room_template_id: 群模版id，如配置了群模板id，则会忽略room_base_name/room_base_id这两个字段，以群模板配置为准。
    """

    config_id: Required[str]
    scene: Required[int]
    remark: str
    auto_create_room: BinaryFlag
    room_base_name: str
    room_base_id: int
    chat_id_list: Required[Annotated[list[str], Field(max_length=5)]]
    state: str
    mark_source: bool
    room_template_id: int
