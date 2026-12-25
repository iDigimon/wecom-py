"""客户联系「联系我」配置与临时会话的数据模型."""

from typing import Annotated, Any, Literal, Mapping, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
)
from .content import CustomerImage, CustomerLink, CustomerMiniProgram, CustomerText


class Conclusions(RequestFields, total=False):
    """临时会话结束时发送的结束语.

    Attributes:
        text: 结束语正文。
        image: 附图。
        link: 链接。
        miniprogram: 小程序。
    """

    text: CustomerText
    image: CustomerImage
    link: CustomerLink
    miniprogram: CustomerMiniProgram


class AddContactWayBody(TypedDict, total=False):
    """配置客户联系「联系我」方式的 JSON 业务字段.

    Attributes:
        type: 联系方式类型,1-单人, 2-多人，必填。
        scene: 场景，1-在小程序中联系，2-通过二维码联系，必填。
        style: 在小程序中联系时使用的控件样式。
        remark: 联系方式的备注信息，用于助记，不超过30个字符。
        skip_verify: 外部客户添加时是否无需验证，默认为true。
        state: 标识客户添加渠道的自定义字符串，最多 30 个字符。
        user: 使用该联系方式的用户userID列表，在type为1时为必填，且只能有一个。
        party: 使用该联系方式的部门id列表，只在type为2时有效。
        is_temp: 是否临时会话模式，true表示使用临时会话模式，默认为false。
        expires_in: 临时会话二维码有效期，以秒为单位。该参数仅在is_temp为true时有效，默认7天，最多为14天。
        chat_expires_in: 临时会话有效期，以秒为单位。该参数仅在is_temp为true时有效，默认为添加好友后24小时，最多为14天。
        union_id: 可进行临时会话的客户unionid，该参数仅在is_temp为true时有效，如不指定则不进行限制，协议字段 unionid。
        is_exclusive: 是否开启同一外部企业客户只能添加同一个员工，默认为否，开启后，同一个企业的客户会优先添加到同一个跟进人。
        mark_source: 是否标记客户添加来源为该应用创建的「联系我」, 默认为true; 仅对「营销获客」应用生效。
        conclusions: 临时会话结束后自动发送给客户的结束语，仅 is_temp 为 True 时有效。
    """

    type: Required[IntOption[Literal[1, 2]]]
    scene: Required[IntOption[Literal[1, 2]]]
    style: int
    remark: Annotated[str, Field(max_length=30)]
    skip_verify: bool
    state: Annotated[str, Field(max_length=30)]
    user: list[str]
    party: list[int]
    is_temp: bool
    expires_in: int
    chat_expires_in: int
    union_id: Annotated[str, Field(alias="unionid")]
    is_exclusive: bool
    mark_source: bool
    conclusions: Conclusions


class AddContactWayResponse(StatusResponse):
    """配置客户联系「联系我」方式的返回字段.

    Attributes:
        config_id: 新增联系方式的配置id。
        qr_code: 联系我二维码链接，仅在scene为2时返回。
    """

    config_id: Optional[str] = Field(None, description="新增联系方式的配置id")
    qr_code: Optional[str] = Field(
        None, description="联系我二维码链接，仅在scene为2时返回"
    )


class CloseTempChatBody(TypedDict, total=False):
    """结束临时会话的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        external_user_id: 客户的外部联系人userid，协议字段 external_userid，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]


class DelContactWayBody(TypedDict, total=False):
    """删除企业已配置的「联系我」方式的 JSON 业务字段.

    Attributes:
        config_id: 新增联系方式的配置id，必填。
    """

    config_id: Required[str]


class GetContactWayBody(TypedDict, total=False):
    """获取企业已配置的「联系我」方式的 JSON 业务字段.

    Attributes:
        config_id: 新增联系方式的配置id，必填。
    """

    config_id: Required[str]


class GetContactWayResponse(StatusResponse):
    """获取企业已配置的「联系我」方式的返回字段.

    Attributes:
        contact_way: 联系方式配置。
    """

    contact_way: Optional[JSONObject] = Field(None, description="contact_way")


class ListContactWayBody(TypedDict, total=False):
    """获取企业已配置的「联系我」列表的 JSON 业务字段.

    Attributes:
        start_time: 「联系我」创建起始时间戳, 默认为90天前。
        end_time: 「联系我」创建结束时间戳, 默认为当前时间。
        cursor: 分页查询使用的游标，为上次请求返回的 next_cursor。
        limit: 每次查询的分页大小，默认为100条，最多支持1000条。
    """

    start_time: int
    end_time: int
    cursor: str
    limit: Annotated[int, Field(le=1000)]


class ListContactWayResponse(StatusResponse):
    """获取企业已配置的「联系我」列表的返回字段.

    Attributes:
        contact_way: 联系方式配置。
        next_cursor: 分页参数，用于查询下一个分页的数据，**为空时表示没有更多的分页。
    """

    contact_way: Optional[list[JSONObject]] = Field(None, description="contact_way")
    next_cursor: Optional[str] = Field(
        None,
        description="分页参数，用于查询下一个分页的数据，**为空时表示没有更多的分页",
    )


class UpdateContactWayBody(TypedDict, total=False):
    """更新企业已配置的「联系我」方式的 JSON 业务字段.

    Attributes:
        config_id: 新增联系方式的配置id，必填。
        remark: 联系方式的备注信息，用于助记，不超过30个字符。
        skip_verify: 外部客户添加时是否无需验证，默认为true。
        style: 在小程序中联系时使用的控件样式。
        state: 标识客户添加渠道的自定义字符串，最多 30 个字符。
        user: 使用该联系方式的用户userID列表，在type为1时为必填，且只能有一个。
        party: 使用该联系方式的部门id列表，只在type为2时有效。
        expires_in: 临时会话二维码有效期，以秒为单位。该参数仅在is_temp为true时有效，默认7天，最多为14天。
        chat_expires_in: 临时会话有效期，以秒为单位。该参数仅在is_temp为true时有效，默认为添加好友后24小时，最多为14天。
        union_id: 可进行临时会话的客户unionid，该参数仅在is_temp为true时有效，如不指定则不进行限制，协议字段 unionid。
        mark_source: 是否标记客户添加来源为该应用创建的「联系我」, 默认为true; 仅对「营销获客」应用生效。
        conclusions: 临时会话结束后自动发送给客户的结束语，仅 is_temp 为 True 时有效。
    """

    config_id: Required[str]
    remark: Annotated[str, Field(max_length=30)]
    skip_verify: bool
    style: int
    state: str
    user: list[str]
    party: list[int]
    expires_in: int
    chat_expires_in: int
    union_id: Annotated[str, Field(alias="unionid")]
    mark_source: bool
    conclusions: Conclusions


def _check_contact_way(body: Mapping[str, Any]) -> None:
    """检查单人联系方式的成员数量.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    if body["type"] == 1 and len(body.get("user", ())) != 1:
        raise ValueError("A single-user contact link requires exactly one user")
