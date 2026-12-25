"""获客链接、授权与使用额度的数据模型."""

from typing import Annotated, Optional, Union

from pydantic import Field, StrictFloat, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import (
    JSONObject,
    RequestFields,
    StatusResponse,
    max_utf8_bytes,
)
from .content import MemberScope


class PriorityOption(RequestFields, total=False):
    """获客链接优先分配策略.

    Attributes:
        priority_type: 分配方式。
        priority_userid_list: 优先接待成员的 UserID 列表。
    """

    priority_type: int
    priority_userid_list: list[str]


class CreateLinkBody(TypedDict, total=False):
    """创建获客链接的 JSON 业务字段.

    Attributes:
        link_name: 链接名称,最长为30个字符，必填。
        range: 业务规则适用的成员或部门范围。
        skip_verify: 是否无需验证，默认为true。
        priority_option: 获客链接的优先分配选项。
        mark_source: 是否标记客户添加来源为该应用创建的获客链接, 默认值为true; 仅对「营销获客」应用生效。
    """

    link_name: Required[Annotated[str, Field(max_length=30)]]
    range: MemberScope
    skip_verify: bool
    priority_option: PriorityOption
    mark_source: bool


class CreateLinkResponse(StatusResponse):
    """创建获客链接的返回字段.

    Attributes:
        link: 获客链接信息。
    """

    link: Optional[JSONObject] = Field(None, description="link")


class CreateOnceKeyBody(TypedDict, total=False):
    """生成代支付key的 JSON 业务字段.

    Attributes:
        link_id: 获客链接id，必填。
        key_num: 生成的代支付key数量，默认100，最大可填写1000。
    """

    link_id: Required[str]
    key_num: int


class CreateOnceKeyResponse(StatusResponse):
    """生成代支付key的返回字段.

    Attributes:
        keys: 生成的代支付key的列表。
    """

    keys: Optional[list[str]] = Field(None, description="生成的代支付key的列表")


class CustomerBody(TypedDict, total=False):
    """获取由获客链接添加的客户信息的 JSON 业务字段.

    Attributes:
        link_id: 获客链接id。需要是当前应用创建，必填。
        limit: 返回的最大记录数，整型，最大值1000。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    link_id: Required[str]
    limit: Annotated[int, Field(le=1000)]
    cursor: str


class CustomerResponse(StatusResponse):
    """获取由获客链接添加的客户信息的返回字段.

    Attributes:
        customer_list: 通过获客链接添加的客户列表。
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
    """

    customer_list: Optional[list[JSONObject]] = Field(None, description="customer_list")
    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )


class DeleteLinkBody(TypedDict, total=False):
    """删除获客链接的 JSON 业务字段.

    Attributes:
        link_id: 获客链接id。需要是当前应用创建，必填。
    """

    link_id: Required[str]


class GetBody(TypedDict, total=False):
    """获取获客链接详情的 JSON 业务字段.

    Attributes:
        link_id: 获客链接id。需要是当前应用创建，必填。
        extra: 需要额外获取的获客信息。
    """

    link_id: Required[str]
    extra: Annotated[str, max_utf8_bytes(2048)]


class GetChatInfoBody(TypedDict, total=False):
    """获取成员多次收消息详情的 JSON 业务字段.

    Attributes:
        chat_key: 中回调的会话信息凭据ChatKey，回调后30分钟内有效，必填。
    """

    chat_key: Required[str]


class GetChatInfoResponse(StatusResponse):
    """获取成员多次收消息详情的返回字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        external_user_id: 客户id，协议字段 external_userid。
        chat_info: 获客链接关联的会话资料。
    """

    user_id: Optional[str] = Field(None, alias="userid", description="成员的userid")
    external_user_id: Optional[str] = Field(
        None, alias="external_userid", description="客户id"
    )
    chat_info: Optional[JSONObject] = Field(None, description="chat_info")


class GetCompAuthInfoResponse(StatusResponse):
    """获取组件授权信息的返回字段.

    Attributes:
        pay_mode: 使用扣除方式。
        price: 当扣款方式为服务商代付(pay_mode=1)时，代付单价，单位为分。
        link_auth_mode: 链接授权方式。
        auth_apps: 当1为关联应用创建链接时，返回对应的关联应用信息列表。
    """

    pay_mode: Optional[StrictInt] = Field(None, description="使用扣除方式")
    price: Optional[Union[StrictInt, StrictFloat]] = Field(
        None, description="当扣款方式为服务商代付(pay_mode=1)时，代付单价，单位为分"
    )
    link_auth_mode: Optional[StrictInt] = Field(None, description="链接授权方式")
    auth_apps: Optional[list[JSONObject]] = Field(
        None, description="当1为关联应用创建链接时，返回对应的关联应用信息列表"
    )


class GetResponse(StatusResponse):
    """获取获客链接详情的返回字段.

    Attributes:
        link: 获客链接信息。
        range: 业务规则适用的成员或部门范围。
        priority_option: 获客链接的优先分配选项。
    """

    link: Optional[JSONObject] = Field(None, description="link")
    range: Optional[JSONObject] = Field(None, description="range")
    priority_option: Optional[JSONObject] = Field(None, description="priority_option")


class ListLinkBody(TypedDict, total=False):
    """获取获客链接列表的 JSON 业务字段.

    Attributes:
        limit: 返回的最大记录数，整型，最大值100。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    limit: Annotated[int, Field(le=100)]
    cursor: str


class ListLinkResponse(StatusResponse):
    """获取获客链接列表的返回字段.

    Attributes:
        link_id_list: link_id列表。
        next_cursor: 分页游标，在下次请求时填写以获取之后分页的记录。
    """

    link_id_list: Optional[list[str]] = Field(None, description="link_id列表")
    next_cursor: Optional[str] = Field(
        None, description="分页游标，在下次请求时填写以获取之后分页的记录"
    )


class StatisticBody(TypedDict, total=False):
    """查询链接使用详情的 JSON 业务字段.

    Attributes:
        link_id: 获客链接的id，必填。
        start_time: 统计起始时间戳，必填。
        end_time: 统计结束时间戳，必填。
    """

    link_id: Required[str]
    start_time: Required[int]
    end_time: Required[int]


class StatisticResponse(StatusResponse):
    """查询链接使用详情的返回字段.

    Attributes:
        click_link_customer_cnt: 点击链接客户数。
        new_customer_cnt: 新增客户数。
    """

    click_link_customer_cnt: Optional[StrictInt] = Field(
        None, description="点击链接客户数"
    )
    new_customer_cnt: Optional[StrictInt] = Field(None, description="新增客户数")


class UpdateLinkBody(TypedDict, total=False):
    """编辑获客链接的 JSON 业务字段.

    Attributes:
        link_id: 获客链接id。需要是当前应用创建，必填。
        link_name: 链接名称,最长为30个字符。
        range: 业务规则适用的成员或部门范围。
        skip_verify: 是否无需验证，默认为true。
        priority_option: 获客链接的优先分配选项。
        mark_source: 是否标记客户添加来源为该应用创建的获客链接, 默认值为true; 仅对「营销获客」应用生效。
    """

    link_id: Required[str]
    link_name: Annotated[str, Field(max_length=30)]
    range: MemberScope
    skip_verify: bool
    priority_option: PriorityOption
    mark_source: bool


class GetPermitResponse(StatusResponse):
    """获取客户可建联成员的返回字段.

    Attributes:
        user_list: 成员ID列表。
        department_list: 部门ID列表，可根据部门ID再调用「获取部门成员」接口，以获取部门下的成员ID。
        tag_list: 标签ID列表。
    """

    user_list: Optional[list[Union[StrictInt, str]]] = Field(
        None, description="成员ID列表"
    )
    department_list: Optional[list[int]] = Field(
        None,
        description="部门ID列表，可根据部门ID再调用「获取部门成员」接口，以获取部门下的成员ID",
    )
    tag_list: Optional[list[int]] = Field(None, description="标签ID列表")


class CustomerAcquisitionQuotaResponse(StatusResponse):
    """查询剩余使用量的返回字段.

    Attributes:
        total: 历史累计使用量。
        balance: 剩余使用量。
        quota_list: 获客额度明细。
    """

    total: Optional[StrictInt] = Field(None, description="历史累计使用量")
    balance: Optional[StrictInt] = Field(None, description="剩余使用量")
    quota_list: Optional[list[JSONObject]] = Field(None, description="quota_list")
