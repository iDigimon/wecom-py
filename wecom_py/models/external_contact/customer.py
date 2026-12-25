"""客户资料、跟进与转接的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictBool
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse
from ..id_convert import ExternalUserIdMapping
from .content import CustomerAttachment, CustomerText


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

    external_contact_list: Optional[list[JSONObject]] = Field(
        None, description="external_contact_list"
    )
    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    fail_info: Optional[JSONObject] = Field(None, description="fail_info")


class BatchToExternalUserIdBody(TypedDict, total=False):
    """手机号转外部联系人ID的 JSON 业务字段.

    Attributes:
        mobiles: 家长手机号列表，最多支持100个，必填。
    """

    mobiles: Required[Annotated[list[str], Field(max_length=100)]]


class BatchToExternalUserIdResponse(StatusResponse):
    """手机号转外部联系人ID的返回字段.

    Attributes:
        success_list: 转换成功列表。
        fail_list: 转换失败列表。
    """

    success_list: Optional[list[JSONObject]] = Field(None, description="转换成功列表")
    fail_list: Optional[list[JSONObject]] = Field(None, description="转换失败列表")


class CheckFollowUserBody(TypedDict, total=False):
    """检查用户是否配置了客户联系功能使用权限的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        party_id: 部门id，协议字段 partyid。
    """

    user_id: Annotated[list[str], Field(alias="userid")]
    party_id: Annotated[list[int], Field(alias="partyid")]


class CheckFollowUserResponse(StatusResponse):
    """检查用户是否配置了客户联系功能使用权限的返回字段.

    Attributes:
        authorized: 已获授权的成员。
        unauthorized: 未获授权的成员。
    """

    authorized: Optional[JSONObject] = Field(None, description="authorized")
    unauthorized: Optional[JSONObject] = Field(None, description="unauthorized")


class ContactListBody(TypedDict, total=False):
    """获取已服务的外部联系人的 JSON 业务字段.

    Attributes:
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，默认为1000。
    """

    cursor: str
    limit: int


class ContactListResponse(StatusResponse):
    """获取已服务的外部联系人的返回字段.

    Attributes:
        info_list: 已服务的外部联系人列表。
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空,**有效期为4小时。
    """

    info_list: Optional[list[JSONObject]] = Field(None, description="info_list")
    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空,**有效期为4小时",
    )


class ConvertToOpenIdBody(TypedDict, total=False):
    """外部联系人openid转换的 JSON 业务字段.

    Attributes:
        external_user_id: 外部联系人的userid，注意不是企业成员的账号，协议字段 external_userid，必填。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]


class ConvertToOpenIdResponse(StatusResponse):
    """外部联系人openid转换的返回字段.

    Attributes:
        open_id: 外部联系人的微信标识，协议字段 openid。
    """

    open_id: Optional[str] = Field(
        None, alias="openid", description="外部联系人的微信标识"
    )


class FromServiceExternalUserIdBody(TypedDict, total=False):
    """external_userid转换的 JSON 业务字段.

    Attributes:
        external_user_id: 服务商主体的external_userid，必须是source_agentid对应的应用所获取，协议字段 external_userid，必填。
        source_agent_id: 企业授权的代开发自建应用或第三方应用的agentid，协议字段 source_agentid，必填。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    source_agent_id: Required[Annotated[int, Field(alias="source_agentid")]]


class FromServiceExternalUserIdResponse(StatusResponse):
    """external_userid转换的返回字段.

    Attributes:
        external_user_id: 企业主体的external_userid，协议字段 external_userid。
    """

    external_user_id: Optional[str] = Field(
        None, alias="external_userid", description="企业主体的external_userid"
    )


class GetFollowUserListResponse(StatusResponse):
    """获取配置了客户联系功能的成员列表的返回字段.

    Attributes:
        follow_user: 配置了客户联系功能的成员userid列表。
    """

    follow_user: Optional[list[str]] = Field(
        None, description="配置了客户联系功能的成员userid列表"
    )


class GetNewExternalUserIdBody(TypedDict, total=False):
    """转换external_userid的 JSON 业务字段.

    Attributes:
        external_user_id_list: 旧外部联系人id列表，建议200个，最多不超过1000个，协议字段 external_userid_list，必填。
    """

    external_user_id_list: Required[
        Annotated[list[str], Field(alias="external_userid_list", max_length=1000)]
    ]


class GetNewExternalUserIdResponse(StatusResponse):
    """转换外部联系人标识后的结果.

    Attributes:
        items: 请求中每个客户的新旧标识。
    """

    items: list[ExternalUserIdMapping]


class GetResponse(StatusResponse):
    """获取客户详情的返回字段.

    Attributes:
        external_contact: 外部联系人基础资料。
        follow_user: 跟进该外部联系人的企业成员。
        next_cursor: 分页的cursor，当跟进人多于500人时返回。
    """

    external_contact: Optional[JSONObject] = Field(None, description="external_contact")
    follow_user: Optional[list[JSONObject]] = Field(None, description="follow_user")
    next_cursor: Optional[str] = Field(
        None, description="分页的cursor，当跟进人多于500人时返回"
    )


class GetUnassignedListBody(TypedDict, total=False):
    """获取待分配的离职成员列表的 JSON 业务字段.

    Attributes:
        cursor: 分页查询游标，字符串类型，适用于数据量较大的情况，如果使用该参数则无需填写page_id，该参数由上一次调用返回。
        page_size: 每次返回的最大记录数，默认为1000，最大值为1000。
        page_id: 查询待分配离职成员的分页标识。
    """

    cursor: str
    page_size: Annotated[int, Field(le=1000)]
    page_id: int


class GetUnassignedListResponse(StatusResponse):
    """获取待分配的离职成员列表的返回字段.

    Attributes:
        info: 查询结果详情。
        is_last: 是否是最后一条记录。
        next_cursor: 分页查询游标,已经查完则返回空("")，使用```page_id```作为查询参数时不返回。
    """

    info: Optional[list[JSONObject]] = Field(None, description="info")
    is_last: Optional[StrictBool] = Field(None, description="是否是最后一条记录")
    next_cursor: Optional[str] = Field(
        None,
        description='分页查询游标,已经查完则返回空("")，使用```page_id```作为查询参数时不返回',
    )


class GetUserBehaviorDataBody(TypedDict, total=False):
    """获取「联系客户统计」数据的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        party_id: 部门ID列表，最多100个，协议字段 partyid。
        start_time: 数据起始时间，必填。
        end_time: 数据结束时间，必填。
    """

    user_id: Annotated[list[str], Field(alias="userid", max_length=100)]
    party_id: Annotated[list[int], Field(alias="partyid", max_length=100)]
    start_time: Required[int]
    end_time: Required[int]


class GetUserBehaviorDataResponse(StatusResponse):
    """获取「联系客户统计」数据的返回字段.

    Attributes:
        behavior_data: 成员的客户联系行为统计。
    """

    behavior_data: Optional[list[JSONObject]] = Field(None, description="behavior_data")


class ListResponse(StatusResponse):
    """获取客户列表的返回字段.

    Attributes:
        external_user_id: 外部联系人的userid列表，协议字段 external_userid。
    """

    external_user_id: Optional[list[str]] = Field(
        None, alias="external_userid", description="外部联系人的userid列表"
    )


class RemarkBody(TypedDict, total=False):
    """修改客户备注信息的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        external_user_id: 外部联系人userid，协议字段 external_userid，必填。
        remark: 此用户对外部联系人的备注，最多20个字符。
        description: 此用户对外部联系人的描述，最多150个字符。
        remark_company: 此用户对外部联系人备注的所属公司名称，最多20个字符。
        remark_mobiles: 此用户对外部联系人备注的手机号。
        remark_pic_media_id: 备注图片的mediaid，协议字段 remark_pic_mediaid。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    remark: Annotated[str, Field(max_length=20)]
    description: Annotated[str, Field(max_length=150)]
    remark_company: Annotated[str, Field(max_length=20)]
    remark_mobiles: list[str]
    remark_pic_media_id: Annotated[str, Field(alias="remark_pic_mediaid")]


class SendWelcomeMsgBody(TypedDict, total=False):
    """发送新客户欢迎语的 JSON 业务字段.

    Attributes:
        welcome_code: 通过推送给企业的发送欢迎语的凭证，有效期为20秒，必填。
        text: 文本消息内容。
        attachments: 附件，最多可添加9个附件。
    """

    welcome_code: Required[str]
    text: CustomerText
    attachments: list[CustomerAttachment]


class ToServiceExternalUserIdBody(TypedDict, total=False):
    """代开发应用external_userid转换的 JSON 业务字段.

    Attributes:
        external_user_id: 代开发自建应用获取到的外部联系人ID，协议字段 external_userid，必填。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]


class ToServiceExternalUserIdResponse(StatusResponse):
    """代开发应用external_userid转换的返回字段.

    Attributes:
        external_user_id: 客户标识，协议字段 external_userid。
    """

    external_user_id: Optional[str] = Field(
        None, alias="external_userid", description="客户标识"
    )


class TransferBody(TypedDict, total=False):
    """离职成员的外部联系人再分配的 JSON 业务字段.

    Attributes:
        external_user_id: 外部联系人的userid，注意不是企业成员的账号，协议字段 external_userid，必填。
        handover_user_id: 离职成员的userid，协议字段 handover_userid，必填。
        takeover_user_id: 接替成员的userid，协议字段 takeover_userid，必填。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    handover_user_id: Required[Annotated[str, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[str, Field(alias="takeover_userid")]]


class TransferCustomerBody(TypedDict, total=False):
    """分配在职成员的客户的 JSON 业务字段.

    Attributes:
        handover_user_id: 原跟进成员的userid，协议字段 handover_userid，必填。
        takeover_user_id: 接替成员的userid，协议字段 takeover_userid，必填。
        external_user_id: 客户的external_userid列表，每次最多分配100个客户，协议字段 external_userid，必填。
        transfer_success_msg: 转移成功后发给客户的消息，最多200个字符，不填则使用默认文案。
    """

    handover_user_id: Required[Annotated[str, Field(alias="handover_userid")]]
    takeover_user_id: Required[Annotated[str, Field(alias="takeover_userid")]]
    external_user_id: Required[Annotated[list[str], Field(alias="external_userid")]]
    transfer_success_msg: Annotated[str, Field(max_length=200)]


class TransferCustomerResponse(StatusResponse):
    """分配在职成员的客户的返回字段.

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
