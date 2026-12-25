"""企业微信 external_contact.customer_strategy 数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields
from ...core.models import StatusResponse as StatusResponse
from .content import StrategyMember


class CustomerPrivileges(RequestFields, total=False):
    """客户联系管理规则中的权限开关.

    Attributes:
        view_customer_list: 查看客户列表。
        view_customer_data: 查看客户数据。
        view_room_list: 查看客户群列表。
        contact_me: 配置联系我。
        join_room: 配置入群方式。
        share_customer: 共享客户。
        oper_resign_customer: 分配离职成员客户。
        oper_resign_group: 分配离职成员客户群。
        send_customer_msg: 群发客户消息。
        edit_welcome_msg: 编辑欢迎语。
        view_behavior_data: 查看行为统计。
        view_room_data: 查看群聊统计。
        send_group_msg: 群发客户群消息。
        room_deduplication: 客户群去重。
        rapid_reply: 管理快捷回复。
        onjob_customer_transfer: 转接在职成员客户。
        edit_anti_spam_rule: 编辑防骚扰规则。
        export_customer_list: 导出客户列表。
        export_customer_data: 导出客户数据。
        export_customer_group_list: 导出客户群列表。
        manage_customer_tag: 管理客户标签。
    """

    view_customer_list: bool
    view_customer_data: bool
    view_room_list: bool
    contact_me: bool
    join_room: bool
    share_customer: bool
    oper_resign_customer: bool
    oper_resign_group: bool
    send_customer_msg: bool
    edit_welcome_msg: bool
    view_behavior_data: bool
    view_room_data: bool
    send_group_msg: bool
    room_deduplication: bool
    rapid_reply: bool
    onjob_customer_transfer: bool
    edit_anti_spam_rule: bool
    export_customer_list: bool
    export_customer_data: bool
    export_customer_group_list: bool
    manage_customer_tag: bool


class CreateBody(TypedDict, total=False):
    """创建新的规则组的 JSON 业务字段.

    Attributes:
        parent_id: 父规则组id， 如果当前规则组没父规则组，则为0。
        strategy_name: 规则组名称，必填。
        admin_list: 规则组管理员userid列表，必填。
        privilege: 权限配置，如果为空则不对权限做编辑，如果有则覆盖旧的权限配置。
        range: 业务规则适用的成员或部门范围。
    """

    parent_id: int
    strategy_name: Required[str]
    admin_list: Required[list[str]]
    privilege: CustomerPrivileges
    range: list[StrategyMember]


class CreateResponse(StatusResponse):
    """创建新的规则组的返回字段.

    Attributes:
        strategy_id: 规则组id。
    """

    strategy_id: Optional[Union[StrictInt, str]] = Field(None, description="规则组id")


class DelBody(TypedDict, total=False):
    """删除规则组的 JSON 业务字段.

    Attributes:
        strategy_id: 规则组id，必填。
    """

    strategy_id: Required[int]


class EditBody(TypedDict, total=False):
    """编辑规则组及其管理范围的 JSON 业务字段.

    Attributes:
        strategy_id: 规则组id，必填。
        strategy_name: 规则组名称。
        admin_list: 规则组管理员userid列表。
        privilege: 权限配置，如果为空则不对权限做编辑，如果有则覆盖旧的权限配置。
        range_add: 新纳入规则的对象。
        range_del: 从规则范围中移除的对象。
    """

    strategy_id: Required[int]
    strategy_name: str
    admin_list: list[str]
    privilege: CustomerPrivileges
    range_add: list[StrategyMember]
    range_del: list[StrategyMember]


class GetBody(TypedDict, total=False):
    """获取规则组详情的 JSON 业务字段.

    Attributes:
        strategy_id: 规则组id，必填。
    """

    strategy_id: Required[int]


class GetRangeBody(TypedDict, total=False):
    """获取规则组管理范围的 JSON 业务字段.

    Attributes:
        strategy_id: 规则组id，必填。
        cursor: 分页查询游标，首次调用可不填。
        limit: 分页大小,默认为1000，最大不超过1000。
    """

    strategy_id: Required[int]
    cursor: str
    limit: Annotated[int, Field(le=1000)]


class GetRangeResponse(StatusResponse):
    """获取规则组管理范围的返回字段.

    Attributes:
        range: 业务规则适用的成员或部门范围。
        next_cursor: 分页游标，用于查询下一个分页的数据，无更多数据时不返回。
    """

    range: Optional[list[JSONObject]] = Field(None, description="range")
    next_cursor: Optional[str] = Field(
        None, description="分页游标，用于查询下一个分页的数据，无更多数据时不返回"
    )


class GetResponse(StatusResponse):
    """获取规则组详情的返回字段.

    Attributes:
        strategy: 客户联系管理规则。
    """

    strategy: Optional[JSONObject] = Field(None, description="strategy")


class ListBody(TypedDict, total=False):
    """获取规则组列表的 JSON 业务字段.

    Attributes:
        cursor: 分页查询游标，首次调用可不填。
        limit: 分页大小,默认为1000，最大不超过1000。
    """

    cursor: str
    limit: Annotated[int, Field(le=1000)]


class ListResponse(StatusResponse):
    """获取规则组列表的返回字段.

    Attributes:
        strategy: 客户联系管理规则。
        next_cursor: 分页游标，用于查询下一个分页的数据，无更多数据时不返回。
    """

    strategy: Optional[list[JSONObject]] = Field(None, description="strategy")
    next_cursor: Optional[str] = Field(
        None, description="分页游标，用于查询下一个分页的数据，无更多数据时不返回"
    )
