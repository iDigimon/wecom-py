"""企业微信 external_contact.external_contact 数据模型."""

from typing import Annotated, Any, Literal, Mapping, Optional, Union

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    IntOption,
    JSONObject,
    JSONValue,
    RequestFields,
    max_utf8_bytes,
)
from ...core.models import StatusResponse as StatusResponse
from .content import (
    CustomerAttachment,
    CustomerImage,
    CustomerLink,
    CustomerMiniProgram,
    CustomerText,
    MemberScope,
)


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


class CustomerTag(RequestFields, total=False):
    """客户标签定义.

    Attributes:
        name: 必填。标签名称。
        order: 标签排序值。
    """

    name: Required[str]
    order: int


class CustomerTagGroup(RequestFields, total=False):
    """一组客户标签.

    Attributes:
        tag_list: 标签标识列表。
    """

    tag_list: list[str]


class TagFilter(RequestFields, total=False):
    """筛选群发对象的标签组.

    Attributes:
        group_list: 客户标签条件。
    """

    group_list: list[CustomerTagGroup]


class MomentScope(RequestFields, total=False):
    """朋友圈的发送人与客户范围.

    Attributes:
        sender_list: 允许发送的成员及部门。
        external_contact_list: 可见客户标签。
    """

    sender_list: MemberScope
    external_contact_list: CustomerTagGroup


class AlbumAttachment(RequestFields, total=False):
    """商品图册附件.

    Attributes:
        type: 附件类型。
        image: 商品图片。
    """

    type: str
    image: CustomerImage


class InterceptCondition(RequestFields, total=False):
    """消息拦截附加条件.

    Attributes:
        semantics_list: 要匹配的语义类型。
    """

    semantics_list: list[int]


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

    config_id: JSONValue = Field(None, description="新增联系方式的配置id")
    qr_code: JSONValue = Field(None, description="联系我二维码链接，仅在scene为2时返回")


class AddCorpTagBody(TypedDict, total=False):
    """添加企业客户或班级标签的 JSON 业务字段.

    Attributes:
        group_id: 标签组id。
        group_name: 标签组名称，最长为30个字符。
        order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        tag: 客户标签信息。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    group_id: str
    group_name: Annotated[str, Field(max_length=30)]
    order: int
    tag: list[CustomerTag]
    agent_id: Annotated[int, Field(alias="agentid")]


class AddCorpTagResponse(StatusResponse):
    """添加企业客户或班级标签的返回字段.

    Attributes:
        tag_group: 标签组列表。
    """

    tag_group: JSONValue = Field(None, description="tag_group")


class AddFollowRuleBody(TypedDict, total=False):
    """添加规则配置的 JSON 业务字段.

    Attributes:
        external_subscriber_range: 适用规则的家长范围对象，按协议原名填写，必填。
        user_range: 允许家长添加好友的教师范围对象，按协议原名填写，必填。
    """

    external_subscriber_range: Required[JSONObject]
    user_range: Required[JSONObject]


class AddFollowRuleResponse(StatusResponse):
    """添加规则配置的返回字段.

    Attributes:
        rule_id: 添加的规则id。
    """

    rule_id: JSONValue = Field(None, description="添加的规则id")


class AddInterceptRuleBody(TypedDict, total=False):
    """新建敏感词规则的 JSON 业务字段.

    Attributes:
        rule_name: 规则名称，长度1~20个utf8字符，必填。
        word_list: 敏感词列表，敏感词长度1~32个utf8字符，列表大小不能超过300个，必填。
        semantics_list: 额外的拦截语义规则，1：手机号、2：邮箱地址、3：红包。
        intercept_type: 拦截方式，1:警告并拦截发送；2:仅发警告，必填。
        applicable_range: 需要执行拦截规则的成员和部门，必填。
    """

    rule_name: Required[str]
    word_list: Required[list[str]]
    semantics_list: list[int]
    intercept_type: Required[IntOption[Literal[1, 2]]]
    applicable_range: Required[MemberScope]


class AddInterceptRuleResponse(StatusResponse):
    """新建敏感词规则的返回字段.

    Attributes:
        rule_id: 规则id。
    """

    rule_id: JSONValue = Field(None, description="规则id")


class AddMomentTaskBody(TypedDict, total=False):
    """创建发表任务的 JSON 业务字段.

    Attributes:
        text: 朋友圈正文，与 attachments 至少提供一项。
        attachments: 与 text 至少提供一项。可选择最多 9 张图片、1 个视频或 1 个链接，类型不能混用。
        visible_range: 指定的发表范围；若未指定，则表示执行者为应用可见范围内所有成员。
    """

    text: CustomerText
    attachments: list[CustomerAttachment]
    visible_range: MomentScope


class AddMomentTaskResponse(StatusResponse):
    """创建发表任务的返回字段.

    Attributes:
        job_id: 异步任务id，最大长度为64字节，24小时有效，协议字段 jobid。
    """

    job_id: JSONValue = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节，24小时有效"
    )


class AddMsgTemplateBody(TypedDict, total=False):
    """创建企业群发的 JSON 业务字段.

    Attributes:
        chat_type: 群发任务的类型，默认为single，表示发送给客户，group表示发送给客户群。
        external_user_id: 客户的externaluserid列表，仅在chat_type为single时有效，最多可一次指定1万个客户，协议字段 external_userid。
        chat_id_list: 客户群id列表，仅在chat_type为group时有效，最多可一次指定2000个客户群。指定群id之后，收到任务的群主无须再选择客户群，仅对4.1.10及以上版本的企业微信终端生效。
        tag_filter: 接收客户的标签筛选条件。
        sender: 发送企业群发消息的成员userid，当类型为发送给客户群时必填。
        allow_select: 是否允许成员在待发送客户列表中重新进行选择，默认为false，仅支持客户群发场景。
        text: 群发正文，与 attachments 至少提供一项。
        attachments: 群发附件，最多 9 个，与 text 至少提供一项。
    """

    chat_type: Literal["single", "group"]
    external_user_id: Annotated[list[str], Field(alias="external_userid")]
    chat_id_list: list[str]
    tag_filter: TagFilter
    sender: Annotated[str, Field(min_length=1)]
    allow_select: bool
    text: CustomerText
    attachments: list[CustomerAttachment]


class AddMsgTemplateResponse(StatusResponse):
    """创建企业群发的返回字段.

    Attributes:
        fail_list: 无效或无法发送的external_userid或chatid列表。
        msg_id: 企业群发消息的id，可用于获取群发消息发送结果，协议字段 msgid。
    """

    fail_list: JSONValue = Field(
        None, description="无效或无法发送的external_userid或chatid列表"
    )
    msg_id: JSONValue = Field(
        None, alias="msgid", description="企业群发消息的id，可用于获取群发消息发送结果"
    )


class AddPendingSubsciberBody(TypedDict, total=False):
    """批量导入家长的 JSON 业务字段.

    Attributes:
        pending_info: 每项为一名待导入家长的资料对象，按协议原名填写，每次最多 1000 项，必填。
    """

    pending_info: Required[list[JSONObject]]


class AddPendingSubsciberResponse(StatusResponse):
    """批量导入家长的返回字段.

    Attributes:
        fail_list: 失败记录, 每个失败记录也会返回errcode以及errmsg。
    """

    fail_list: JSONValue = Field(
        None, description="失败记录, 每个失败记录也会返回errcode以及errmsg"
    )


class AddProductAlbumBody(TypedDict, total=False):
    """创建商品图册的 JSON 业务字段.

    Attributes:
        description: 商品的名称、特色等;不超过300个字，必填。
        price: 商品的价格，单位为分；最大不超过5万元，必填。
        product_sn: 商品编码；不超过128个字节；只能输入数字和字母。
        attachments: 附件类型，仅支持image，最多不超过9个附件，必填。
    """

    description: Required[str]
    price: Required[int]
    product_sn: Annotated[str, max_utf8_bytes(128)]
    attachments: Required[list[AlbumAttachment]]


class AddProductAlbumResponse(StatusResponse):
    """创建商品图册的返回字段.

    Attributes:
        product_id: 商品id。
    """

    product_id: JSONValue = Field(None, description="商品id")


class AddStrategyTagBody(TypedDict, total=False):
    """为指定规则组创建企业客户标签的 JSON 业务字段.

    Attributes:
        strategy_id: 规则组id，必填。
        group_id: 要查询的标签组id，返回该标签组以及其下的所有标签信息。
        group_name: 标签组名称，最长为30个字符。
        order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        tag: 客户标签信息。
    """

    strategy_id: Required[int]
    group_id: str
    group_name: Annotated[str, Field(max_length=30)]
    order: int
    tag: list[CustomerTag]


class AddStrategyTagResponse(StatusResponse):
    """为指定规则组创建企业客户标签的返回字段.

    Attributes:
        tag_group: 标签组列表。
    """

    tag_group: JSONValue = Field(None, description="tag_group")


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

    success_list: JSONValue = Field(None, description="转换成功列表")
    fail_list: JSONValue = Field(None, description="转换失败列表")


class CancelGroupMsgSendBody(TypedDict, total=False):
    """停止企业群发的 JSON 业务字段.

    Attributes:
        msg_id: 群发消息的id，通过接口返回，协议字段 msgid，必填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]


class CancelMomentTaskBody(TypedDict, total=False):
    """停止发表企业朋友圈的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈id，可通过接口获取朋友圈企业发表的列表，必填。
    """

    moment_id: Required[str]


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

    authorized: JSONValue = Field(None, description="authorized")
    unauthorized: JSONValue = Field(None, description="unauthorized")


class CloseTempChatBody(TypedDict, total=False):
    """结束临时会话的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        external_user_id: 客户的外部联系人userid，协议字段 external_userid，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]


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

    info_list: JSONValue = Field(None, description="info_list")
    next_cursor: JSONValue = Field(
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


class CustomerAcquisitionQuotaResponse(StatusResponse):
    """查询剩余使用量的返回字段.

    Attributes:
        total: 历史累计使用量。
        balance: 剩余使用量。
        quota_list: 获客额度明细。
    """

    total: JSONValue = Field(None, description="历史累计使用量")
    balance: JSONValue = Field(None, description="剩余使用量")
    quota_list: JSONValue = Field(None, description="quota_list")


class DelContactWayBody(TypedDict, total=False):
    """删除企业已配置的「联系我」方式的 JSON 业务字段.

    Attributes:
        config_id: 新增联系方式的配置id，必填。
    """

    config_id: Required[str]


class DelCorpTagBody(TypedDict, total=False):
    """删除企业客户或班级标签的 JSON 业务字段.

    Attributes:
        tag_id: 要查询的标签id，如果不填则获取该学校的所有班级标签，目前暂不支持标签组id。
        group_id: 标签组id。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    tag_id: list[str]
    group_id: list[str]
    agent_id: Annotated[int, Field(alias="agentid")]


class DelFollowRuleBody(TypedDict, total=False):
    """删除规则配置的 JSON 业务字段.

    Attributes:
        rule_id: 规则id，从1开始自增，必填。
    """

    rule_id: Required[int]


class DelInterceptRuleBody(TypedDict, total=False):
    """删除敏感词规则的 JSON 业务字段.

    Attributes:
        rule_id: 规则id，必填。
    """

    rule_id: Required[str]


class DelStrategyTagBody(TypedDict, total=False):
    """删除指定规则组下的企业客户标签的 JSON 业务字段.

    Attributes:
        tag_id: 要查询的标签id。
        group_id: 要查询的标签组id，返回该标签组以及其下的所有标签信息。
    """

    tag_id: list[str]
    group_id: list[str]


class DeleteProductAlbumBody(TypedDict, total=False):
    """删除商品图册的 JSON 业务字段.

    Attributes:
        product_id: 商品id，必填。
    """

    product_id: Required[str]


class EditCorpTagBody(TypedDict, total=False):
    """编辑企业客户或班级标签的 JSON 业务字段.

    Attributes:
        id: 标签或标签组的id列表，必填。
        name: 新的标签或标签组名称，最长为30个字符。
        order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
        agent_id: 企业应用标识，协议字段 agentid。
    """

    id: Required[Union[str, list[str]]]
    name: Annotated[str, Field(max_length=30)]
    order: int
    agent_id: Annotated[int, Field(alias="agentid")]


class EditFollowRuleBody(TypedDict, total=False):
    """编辑规则配置的 JSON 业务字段.

    Attributes:
        rule_id: 规则id，从1开始自增，必填。
        external_subscriber_range: 适用规则的家长范围对象，按协议原名填写。
        user_range: 允许家长添加好友的教师范围对象，按协议原名填写。
    """

    rule_id: Required[int]
    external_subscriber_range: JSONObject
    user_range: JSONObject


class EditStrategyTagBody(TypedDict, total=False):
    """编辑指定规则组下的企业客户标签的 JSON 业务字段.

    Attributes:
        id: 标签或标签组的id，必填。
        name: 新的标签或标签组名称，最长为30个字符。
        order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
    """

    id: Required[str]
    name: Annotated[str, Field(max_length=30)]
    order: int


class EditSubscriberBody(TypedDict, total=False):
    """编辑已关注「学校通知」的家长的 JSON 业务字段.

    Attributes:
        external_user_id: 外部联系人userid，协议字段 external_userid，必填。
        tag_id: 默认标签id。
        remark: 外部联系人的默认备注信息，最长为20个字符。
        remark_mobiles: 外部联系人的默认备注手机号。
    """

    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    tag_id: list[str]
    remark: Annotated[str, Field(max_length=20)]
    remark_mobiles: list[str]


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

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="企业主体的external_userid"
    )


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

    contact_way: JSONValue = Field(None, description="contact_way")


class GetCorpTagListBody(TypedDict, total=False):
    """获取企业客户或班级标签库的 JSON 业务字段.

    Attributes:
        tag_id: 要查询的标签id，如果不填则获取该学校的所有班级标签，目前暂不支持标签组id。
        group_id: 标签组id。
    """

    tag_id: list[str]
    group_id: list[str]


class GetCorpTagListResponse(StatusResponse):
    """获取企业客户或班级标签库的返回字段.

    Attributes:
        tag_group: 标签组列表。
    """

    tag_group: JSONValue = Field(None, description="标签组列表")


class GetFollowUserListResponse(StatusResponse):
    """获取配置了客户联系功能的成员列表的返回字段.

    Attributes:
        follow_user: 配置了客户联系功能的成员userid列表。
    """

    follow_user: JSONValue = Field(
        None, description="配置了客户联系功能的成员userid列表"
    )


class GetGroupMsgListV2Body(TypedDict, total=False):
    """获取群发记录列表的 JSON 业务字段.

    Attributes:
        chat_type: 群发任务的类型，默认为single，表示发送给客户，group表示发送给客户群。
        start_time: 群发任务记录开始时间，必填。
        end_time: 群发任务记录结束时间，必填。
        creator: 群发任务创建人企业账号id。
        filter_type: 创建人类型。0：企业发表 1：个人发表 2：所有，包括个人创建以及企业创建，默认情况下为所有类型。
        limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    chat_type: Required[Literal["single", "group"]]
    start_time: Required[int]
    end_time: Required[int]
    creator: str
    filter_type: IntOption[Literal[0, 1, 2]]
    limit: int
    cursor: str


class GetGroupMsgListV2Response(StatusResponse):
    """获取群发记录列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        group_msg_list: 群发记录列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    group_msg_list: JSONValue = Field(None, description="群发记录列表")


class GetGroupMsgSendResultBody(TypedDict, total=False):
    """获取企业群发成员执行结果的 JSON 业务字段.

    Attributes:
        msg_id: 群发消息的id，通过接口返回，协议字段 msgid，必填。
        user_id: 成员标识，协议字段 userid，必填。
        limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    limit: int
    cursor: str


class GetGroupMsgSendResultResponse(StatusResponse):
    """获取企业群发成员执行结果的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        send_list: 群成员发送结果列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    send_list: JSONValue = Field(None, description="群成员发送结果列表")


class GetGroupMsgTaskBody(TypedDict, total=False):
    """获取群发成员发送任务列表的 JSON 业务字段.

    Attributes:
        msg_id: 群发消息的id，通过接口返回，协议字段 msgid，必填。
        limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]
    limit: int
    cursor: str


class GetGroupMsgTaskResponse(StatusResponse):
    """获取群发成员发送任务列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        task_list: 群发成员发送任务列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    task_list: JSONValue = Field(None, description="群发成员发送任务列表")


class GetInterceptRuleBody(TypedDict, total=False):
    """获取敏感词规则详情的 JSON 业务字段.

    Attributes:
        rule_id: 规则id，必填。
    """

    rule_id: Required[str]


class GetInterceptRuleListResponse(StatusResponse):
    """获取敏感词规则列表的返回字段.

    Attributes:
        rule_list: 聊天敏感词拦截规则列表。
    """

    rule_list: JSONValue = Field(None, description="rule_list")


class GetInterceptRuleResponse(StatusResponse):
    """获取敏感词规则详情的返回字段.

    Attributes:
        rule: 聊天敏感词拦截规则。
    """

    rule: JSONValue = Field(None, description="rule")


class GetMomentCommentsBody(TypedDict, total=False):
    """获取客户朋友圈的互动数据的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈id,仅支持企业发表的朋友圈id，必填。
        user_id: 成员标识，协议字段 userid，必填。
    """

    moment_id: Required[str]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetMomentCommentsResponse(StatusResponse):
    """获取客户朋友圈的互动数据的返回字段.

    Attributes:
        comment_list: 评论列表。
        like_list: 点赞列表。
    """

    comment_list: JSONValue = Field(None, description="评论列表")
    like_list: JSONValue = Field(None, description="点赞列表")


class GetMomentCustomerListBody(TypedDict, total=False):
    """获取客户朋友圈发表时选择的可见范围的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈id,仅支持企业发表的朋友圈id，必填。
        user_id: 成员标识，协议字段 userid，必填。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。
    """

    moment_id: Required[str]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    cursor: str
    limit: int


class GetMomentCustomerListResponse(StatusResponse):
    """获取客户朋友圈发表时选择的可见范围的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        customer_list: 成员可见客户列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    customer_list: JSONValue = Field(None, description="成员可见客户列表")


class GetMomentListBody(TypedDict, total=False):
    """获取企业全部的发表列表的 JSON 业务字段.

    Attributes:
        start_time: 朋友圈记录开始时间。Unix时间戳，必填。
        end_time: 朋友圈记录结束时间。Unix时间戳，必填。
        creator: 朋友圈创建人的userid。
        filter_type: 朋友圈类型。0：企业发表 1：个人发表 2：所有，包括个人创建以及企业创建，默认情况下为所有类型。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。
    """

    start_time: Required[int]
    end_time: Required[int]
    creator: str
    filter_type: IntOption[Literal[0, 1, 2]]
    cursor: str
    limit: int


class GetMomentListResponse(StatusResponse):
    """获取企业全部的发表列表的返回字段.

    Attributes:
        next_cursor: 分页游标，下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        moment_list: 朋友圈列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    moment_list: JSONValue = Field(None, description="朋友圈列表")


class GetMomentSendResultBody(TypedDict, total=False):
    """获取客户朋友圈发表后的可见客户列表的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈id,仅支持企业发表的朋友圈id，必填。
        user_id: 成员标识，协议字段 userid，必填。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。
    """

    moment_id: Required[str]
    user_id: Required[Annotated[str, Field(alias="userid")]]
    cursor: str
    limit: int


class GetMomentSendResultResponse(StatusResponse):
    """获取客户朋友圈发表后的可见客户列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        customer_list: 成员发送成功客户列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    customer_list: JSONValue = Field(None, description="成员发送成功客户列表")


class GetMomentTaskBody(TypedDict, total=False):
    """获取客户朋友圈企业发表的列表的 JSON 业务字段.

    Attributes:
        moment_id: 朋友圈id,仅支持企业发表的朋友圈id，必填。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。
    """

    moment_id: Required[str]
    cursor: str
    limit: int


class GetMomentTaskResponse(StatusResponse):
    """获取客户朋友圈企业发表的列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        task_list: 发表任务列表。
    """

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    task_list: JSONValue = Field(None, description="发表任务列表")


class GetMomentTaskResultResponse(StatusResponse):
    """获取任务创建结果的返回字段.

    Attributes:
        status: 任务状态，整型，1表示开始创建任务，2表示正在创建任务中，3表示创建任务已完成。
        type: 当前业务类型。
        result: 详细的处理结果。
    """

    status: JSONValue = Field(
        None,
        description="任务状态，整型，1表示开始创建任务，2表示正在创建任务中，3表示创建任务已完成",
    )
    type: JSONValue = Field(
        None, description="操作类型，字节串，此处固定为add_moment_task"
    )
    result: JSONValue = Field(None, description="详细的处理结果")


class GetNewExternalUserIdBody(TypedDict, total=False):
    """转换external_userid的 JSON 业务字段.

    Attributes:
        external_user_id_list: 旧外部联系人id列表，建议200个，最多不超过1000个，协议字段 external_userid_list，必填。
    """

    external_user_id_list: Required[
        Annotated[list[str], Field(alias="external_userid_list", max_length=1000)]
    ]


class GetNewExternalUserIdResponse(StatusResponse):
    """转换external_userid的返回字段.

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


class GetPendingSubsciberBody(TypedDict, total=False):
    """获取家长信息的 JSON 业务字段.

    Attributes:
        foreign_key: 唯一关联家长手机号的自定义标识。同一手机号须使用同一标识，不同号码不能复用，必填。
    """

    foreign_key: Required[str]


class GetPendingSubsciberResponse(StatusResponse):
    """获取家长信息的返回字段.

    Attributes:
        pending_info: 需要导入的信息。
    """

    pending_info: JSONValue = Field(None, description="需要导入的信息")


class GetProductAlbumBody(TypedDict, total=False):
    """获取商品图册的 JSON 业务字段.

    Attributes:
        product_id: 商品id，必填。
    """

    product_id: Required[str]


class GetProductAlbumListBody(TypedDict, total=False):
    """获取商品图册列表的 JSON 业务字段.

    Attributes:
        limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    limit: int
    cursor: str


class GetProductAlbumListResponse(StatusResponse):
    """获取商品图册列表的返回字段.

    Attributes:
        next_cursor: 用于分页查询的游标，字符串类型，用于下一次调用。
        product_list: 商品列表。
    """

    next_cursor: JSONValue = Field(
        None, description="用于分页查询的游标，字符串类型，用于下一次调用"
    )
    product_list: JSONValue = Field(None, description="商品列表")


class GetProductAlbumResponse(StatusResponse):
    """获取商品图册的返回字段.

    Attributes:
        product: 商品详情。
    """

    product: JSONValue = Field(None, description="商品详情")


class GetResponse(StatusResponse):
    """获取客户详情的返回字段.

    Attributes:
        external_contact: 外部联系人基础资料。
        follow_user: 跟进该外部联系人的企业成员。
        next_cursor: 分页的cursor，当跟进人多于500人时返回。
    """

    external_contact: JSONValue = Field(None, description="external_contact")
    follow_user: JSONValue = Field(None, description="follow_user")
    next_cursor: JSONValue = Field(
        None, description="分页的cursor，当跟进人多于500人时返回"
    )


class GetStrategyTagListBody(TypedDict, total=False):
    """获取指定规则组下的企业客户标签的 JSON 业务字段.

    Attributes:
        strategy_id: 规则组id。
        tag_id: 要查询的标签id。
        group_id: 要查询的标签组id，返回该标签组以及其下的所有标签信息。
    """

    strategy_id: int
    tag_id: list[str]
    group_id: list[str]


class GetStrategyTagListResponse(StatusResponse):
    """获取指定规则组下的企业客户标签的返回字段.

    Attributes:
        tag_group: 标签组列表。
    """

    tag_group: JSONValue = Field(None, description="标签组列表")


class GetSubscribeModeResponse(StatusResponse):
    """获取关注「学校通知」的模式的返回字段.

    Attributes:
        subscribe_mode: 关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入。
    """

    subscribe_mode: JSONValue = Field(
        None, description="关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入"
    )


class GetSubscribeQrCodeResponse(StatusResponse):
    """获取「学校通知」二维码的返回字段.

    Attributes:
        qr_code_big: 1200px的大尺寸二维码，协议字段 qrcode_big。
        qr_code_middle: 430px的中尺寸二维码，协议字段 qrcode_middle。
        qr_code_thumb: 258px的小尺寸二维码，协议字段 qrcode_thumb。
    """

    qr_code_big: JSONValue = Field(
        None, alias="qrcode_big", description="1200px的大尺寸二维码"
    )
    qr_code_middle: JSONValue = Field(
        None, alias="qrcode_middle", description="430px的中尺寸二维码"
    )
    qr_code_thumb: JSONValue = Field(
        None, alias="qrcode_thumb", description="258px的小尺寸二维码"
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

    info: JSONValue = Field(None, description="info")
    is_last: JSONValue = Field(None, description="是否是最后一条记录")
    next_cursor: JSONValue = Field(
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

    behavior_data: JSONValue = Field(None, description="behavior_data")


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

    contact_way: JSONValue = Field(None, description="contact_way")
    next_cursor: JSONValue = Field(
        None,
        description="分页参数，用于查询下一个分页的数据，**为空时表示没有更多的分页",
    )


class ListFollowRuleResponse(StatusResponse):
    """获取家长可添加老师的规则配置的返回字段.

    Attributes:
        follow_rule: 企业关注者（家长）可以添加企业成员（老师）好友的规则。
    """

    follow_rule: JSONValue = Field(
        None, description="企业关注者（家长）可以添加企业成员（老师）好友的规则"
    )


class ListPendingSubsciberBody(TypedDict, total=False):
    """获取家长列表的 JSON 业务字段.

    Attributes:
        offset: 分页，偏移量，必填。
        limit: 分页，预期请求的数据量，必填。
    """

    offset: Required[int]
    limit: Required[int]


class ListPendingSubsciberResponse(StatusResponse):
    """获取家长列表的返回字段.

    Attributes:
        total: 数据总条数。
        pending_info: 需要导入的信息，一次最多可获取1000条。
    """

    total: JSONValue = Field(None, description="数据总条数")
    pending_info: JSONValue = Field(
        None, description="需要导入的信息，一次最多可获取1000条"
    )


class ListResponse(StatusResponse):
    """获取客户列表的返回字段.

    Attributes:
        external_user_id: 外部联系人的userid列表，协议字段 external_userid。
    """

    external_user_id: JSONValue = Field(
        None, alias="external_userid", description="外部联系人的userid列表"
    )


class ListSubscriberBody(TypedDict, total=False):
    """获取已关注「学校通知」的家长列表的 JSON 业务字段.

    Attributes:
        tag_id: 用于筛选的标签 ID。标签组须先展开为具体标签。
        offset: 分页查询的偏移量，默认为0。
        limit: 分页查询的每页大小，默认为1000条， 最大为10000条，大于10000条则按10000处理。
    """

    tag_id: str
    offset: int
    limit: int


class ListSubscriberResponse(StatusResponse):
    """获取已关注「学校通知」的家长列表的返回字段.

    Attributes:
        external_subscriber: 外部关注者（家长）的信息列表。
    """

    external_subscriber: JSONValue = Field(
        None, description="外部关注者（家长）的信息列表"
    )


class MarkTagBody(TypedDict, total=False):
    """编辑客户企业标签的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        external_user_id: 外部联系人userid，协议字段 external_userid，必填。
        add_tag: 要标记的标签列表。
        remove_tag: 要移除的标签列表。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    add_tag: list[str]
    remove_tag: list[str]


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


class RemindGroupMsgSendBody(TypedDict, total=False):
    """提醒成员群发的 JSON 业务字段.

    Attributes:
        msg_id: 群发消息的id，通过接口返回，协议字段 msgid，必填。
    """

    msg_id: Required[Annotated[str, Field(alias="msgid")]]


class RemoveSubscriberBody(TypedDict, total=False):
    """移除已关注「学校通知」的家长的 JSON 业务字段.

    Attributes:
        external_user_id: 需要剔除的外部关注者id列表，最多200个，协议字段 external_userid，必填。
    """

    external_user_id: Required[
        Annotated[list[str], Field(alias="external_userid", max_length=200)]
    ]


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


class SetSubscribeModeBody(TypedDict, total=False):
    """设置关注「学校通知」的模式的 JSON 业务字段.

    Attributes:
        subscribe_mode: 关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入，必填。
    """

    subscribe_mode: Required[IntOption[Literal[1, 2]]]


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

    customer: JSONValue = Field(None, description="customer")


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

    customer: JSONValue = Field(None, description="customer")
    next_cursor: JSONValue = Field(None, description="下个分页的起始cursor")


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


class UpdateInterceptRuleBody(TypedDict, total=False):
    """修改敏感词规则的 JSON 业务字段.

    Attributes:
        rule_id: 规则id，必填。
        rule_name: 规则名称，长度1~20个utf8字符。
        word_list: 敏感词列表，敏感词长度1~32个utf8字符，列表大小不能超过300个。
        extra_rule: 额外的规则。
        intercept_type: 拦截方式，1:警告并拦截发送；2:仅发警告。
        add_applicable_range: 需要新增的使用范围。
        remove_applicable_range: 需要删除的使用范围。
    """

    rule_id: Required[str]
    rule_name: str
    word_list: list[str]
    extra_rule: InterceptCondition
    intercept_type: IntOption[Literal[1, 2]]
    add_applicable_range: MemberScope
    remove_applicable_range: MemberScope


class UpdatePendingSubsciberBody(TypedDict, total=False):
    """修改家长信息的 JSON 业务字段.

    Attributes:
        student_name: 学生名字，必填。
        tag_id: 标签id，必填。
        mobile: 手机号，必填。
        relation: 与学生的关系，必填。
    """

    student_name: Required[str]
    tag_id: Required[str]
    mobile: Required[str]
    relation: Required[str]


class UpdateProductAlbumBody(TypedDict, total=False):
    """编辑商品图册的 JSON 业务字段.

    Attributes:
        product_id: 商品id，必填。
        description: 商品的名称、特色等;不超过300个字。
        price: 商品的价格，单位为分；最大不超过5万元。
        product_sn: 商品编码；不超过128个字节；只能输入数字和字母。
        attachments: 附件类型，仅支持image，最多不超过9个附件。
    """

    product_id: Required[str]
    description: str
    price: int
    product_sn: Annotated[str, max_utf8_bytes(128)]
    attachments: list[AlbumAttachment]


class PendingSubscriber(TypedDict):
    """Pending Subscriber 字段.

    Attributes:
        student_name: 学生姓名。
        mobile: 联系手机号码。
    """

    student_name: str
    mobile: str


class DelPendingSubsciberBody(TypedDict):
    """Del Pending Subsciber Body 字段.

    Attributes:
        pending_info: 需要导入的信息，最多支持一次导入1000条。
    """

    pending_info: list[PendingSubscriber]


def _check_contact_way(body: Mapping[str, Any]) -> None:
    """检查单人联系方式的成员数量.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    if body["type"] == 1 and len(body.get("user", ())) != 1:
        raise ValueError("A single-user contact link requires exactly one user")


def _check_intercept_range(body: Mapping[str, Any]) -> None:
    """检查拦截规则是否包含成员或部门.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    scope = body["applicable_range"]
    if not scope.get("user_list") and not scope.get("department_list"):
        raise ValueError("Provide users or departments for applicable_range")
