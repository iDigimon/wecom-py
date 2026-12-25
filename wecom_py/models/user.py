"""企业通讯录成员的数据模型."""

from typing import Annotated, Generic, Literal, Optional, Union

from pydantic import AfterValidator, Field, StrictBool, StrictInt
from typing_extensions import Required, TypedDict, TypeVar

from ..core.models import (
    BaseResponse,
    BinaryFlag,
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
    max_utf8_bytes,
)


class InviteBody(TypedDict, total=False):
    """邀请成员的 JSON 业务字段.

    Attributes:
        user: 成员ID列表, 最多支持1000个。
        party: 部门ID列表，最多支持100个。
        tag: 标签ID列表，最多支持100个。
    """

    user: Annotated[list[str], Field(max_length=1000)]
    party: Annotated[list[int], Field(max_length=100)]
    tag: Annotated[list[int], Field(max_length=100)]


class InviteResponse(StatusResponse):
    """邀请成员的返回字段.

    Attributes:
        invalid_user: 非法成员列表，协议字段 invaliduser。
        invalid_party: 非法部门列表，协议字段 invalidparty。
        invalid_tag: 非法标签列表，协议字段 invalidtag。
    """

    invalid_user: Optional[list[str]] = Field(
        None, alias="invaliduser", description="非法成员列表"
    )
    invalid_party: Optional[list[StrictInt]] = Field(
        None, alias="invalidparty", description="非法部门列表"
    )
    invalid_tag: Optional[list[StrictInt]] = Field(
        None, alias="invalidtag", description="非法标签列表"
    )


class OpenUserIdToUserIdBody(TypedDict, total=False):
    """将服务商或机器人的密文成员 ID 转为企业 userid的 JSON 业务字段.

    Attributes:
        open_user_id_list: open_userid列表，最多不超过1000个。必须是source_agentid对应的应用所获取，协议字段 open_userid_list，必填。
        source_agent_id: 企业授权的代开发自建应用或第三方应用的agentid，协议字段 source_agentid。
    """

    open_user_id_list: Required[
        Annotated[list[str], Field(alias="open_userid_list", max_length=1000)]
    ]
    source_agent_id: Annotated[int, Field(alias="source_agentid")]


class OpenUserIdToUserIdResponse(StatusResponse):
    """将服务商或机器人的密文成员 ID 转为企业 userid的返回字段.

    Attributes:
        user_id_list: 明文userid，协议字段 userid_list。
        invalid_open_user_id_list: 不合法的open_userid列表，协议字段 invalid_open_userid_list。
    """

    user_id_list: Optional[list[JSONObject]] = Field(
        None, alias="userid_list", description="明文userid"
    )
    invalid_open_user_id_list: Optional[list[str]] = Field(
        None, alias="invalid_open_userid_list", description="不合法的open_userid列表"
    )


class UserIdToOpenUserIdBody(TypedDict, total=False):
    """将企业 userid 转为服务商的 open_userid的 JSON 业务字段.

    Attributes:
        user_id_list: 获取到的成员ID列表，最多不超过1000个，协议字段 userid_list，必填。
    """

    user_id_list: Required[
        Annotated[list[str], Field(alias="userid_list", max_length=1000)]
    ]


class UserIdToOpenUserIdResponse(StatusResponse):
    """将企业 userid 转为服务商的 open_userid的返回字段.

    Attributes:
        open_user_id_list: 该服务商第三方应用下的成员ID，协议字段 open_userid_list。
        invalid_user_id_list: 转换失败的userid列表，协议字段 invalid_userid_list。
    """

    open_user_id_list: Optional[list[JSONObject]] = Field(
        None, alias="open_userid_list", description="该服务商第三方应用下的成员ID"
    )
    invalid_user_id_list: Optional[list[str]] = Field(
        None, alias="invalid_userid_list", description="转换失败的userid列表"
    )


class ProfileText(RequestFields, total=False):
    """成员文本属性.

    Attributes:
        value: 必填。属性值。
    """

    value: Required[str]


class ProfileLink(RequestFields, total=False):
    """成员网页属性.

    Attributes:
        url: 必填。跳转地址。
        title: 显示标题。
    """

    url: Required[str]
    title: str


class ProfileMiniProgram(RequestFields, total=False):
    """成员小程序属性.

    Attributes:
        appid: 必填。小程序标识。
        pagepath: 页面路径。
        title: 显示标题。
    """

    appid: Required[str]
    pagepath: str
    title: str


class ProfileAttribute(RequestFields, total=False):
    """自定义资料项.

    Attributes:
        type: 0 文本，1 网页，2 小程序。
        name: 属性名称。
        text: 文本属性。
        web: 网页属性。
        miniprogram: 对外资料中的小程序属性。
    """

    type: IntOption[Literal[0, 1, 2]]
    name: str
    text: ProfileText
    web: ProfileLink
    miniprogram: ProfileMiniProgram


class ExtendedAttributes(RequestFields, total=False):
    """企业内部扩展资料.

    Attributes:
        attrs: 必填。管理后台预先定义的扩展属性列表。
    """

    attrs: Required[list[ProfileAttribute]]


class WechatChannels(RequestFields, total=False):
    """对外展示的视频号.

    Attributes:
        nickname: 视频号昵称。
    """

    nickname: str


class ExternalProfile(RequestFields, total=False):
    """成员对外展示的资料.

    Attributes:
        external_corp_name: 对外显示的企业名称。
        wechat_channels: 视频号信息。
        external_attr: 对外属性列表。
    """

    external_corp_name: str
    wechat_channels: WechatChannels
    external_attr: list[ProfileAttribute]


class MailAliases(RequestFields, total=False):
    """企业邮箱别名.

    Attributes:
        item: 成员的邮箱别名列表。
    """

    item: list[str]


class CheckMemberAuthBody(TypedDict, total=False):
    """查询成员用户是否已授权的 JSON 业务字段.

    Attributes:
        open_user_id: 企业成员的open_userid。全局唯一，对于同一个服务商不同的应用open_userid是相同的；同一用户，对于不同服务商open_userid是不同的，协议字段 open_userid。
    """

    open_user_id: Annotated[str, Field(alias="open_userid")]


class CheckMemberAuthResponse(StatusResponse):
    """查询成员用户是否已授权的返回字段.

    Attributes:
        is_member_auth: 成员授权模式下，该成员已授权。
    """

    is_member_auth: Optional[Union[StrictBool, StrictInt]] = Field(
        None, description="成员授权模式下，该成员已授权"
    )


class ConvertToOpenIdResponse(StatusResponse):
    """userid转openid的返回字段.

    Attributes:
        open_id: 企业微信成员userid对应的openid，协议字段 openid。
    """

    open_id: Optional[str] = Field(
        None, alias="openid", description="企业微信成员userid对应的openid"
    )


class ConvertToUserIdResponse(StatusResponse):
    """openid转userid的返回字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
    """

    user_id: Optional[str] = Field(
        None, alias="userid", description="该openid在企业微信对应的成员userid"
    )


class CreateBody(TypedDict, total=False):
    """创建成员的 JSON 业务字段.

    Attributes:
        alias: 成员别名。长度1~64个utf8字符。
        mobile: 企业内唯一的手机号。与 email 至少提供一项，境外号码须带国际区号。
        department: 成员所属部门id列表，不超过100个。当不填写department或id为0时，成员会放在其他（待设置部门）下，当填写的部门不存在时，会在其他（待设置部门）下新建对应部门。
        order: 部门内的排序值，默认为0，成员次序以创建时间从小到大排列。个数必须和参数department的个数一致，数值越大排序越前面。有效的值范围是[0, 2^32)。
        position: 职务信息。长度为0~128个字符。
        gender: 性别。1表示男性，2表示女性。
        email: 企业内唯一的有效邮箱地址，6 至 64 字节，与 mobile 至少提供一项。
        biz_mail: 如果企业已开通腾讯企业邮（企业微信邮箱），设置该值可创建企业邮箱账号。长度6~64个字节，且为有效的企业邮箱格式。企业内必须唯一。未填写则系统会为用户生成默认企业邮箱（由系统生成的邮箱可修改一次）。
        is_leader_in_dept: 个数必须和参数department的个数一致，表示在所在的部门内是否为部门负责人。1表示为部门负责人，0表示非部门负责人。审批应用可用此标识确定上级审批人。
        direct_leader: 直属上级UserID，设置范围为企业内成员，可以设置最多1个上级。
        enable: 启用/禁用成员。1表示启用成员，0表示禁用成员。
        avatar_media_id: 成员头像的mediaid，通过接口上传图片获得的mediaid，协议字段 avatar_mediaid。
        telephone: 座机。32字节以内，由纯数字、“-”、“+”或“,”组成。
        address: 地址。长度最大128个字符。
        main_department: 成员主部门的 ID。
        ext_attr: 后台已配置的扩展属性，协议字段 extattr。
        to_invite: 是否邀请该成员使用企业微信（将通过微信服务通知或短信或邮件下发邀请，每天自动下发一次，最多持续3个工作日），默认值为true。
        external_position: 对外职务，如果设置了该值，则以此作为对外展示的职务，否则以position来展示。长度12个汉字内。
        external_profile: 对外展示的公司名称、视频号及自定义属性。
    """

    alias: Optional[Annotated[str, Field(max_length=64)]]
    mobile: Optional[str]
    department: Annotated[list[int], Field(max_length=100)]
    order: list[int]
    position: Optional[Annotated[str, Field(max_length=128)]]
    gender: Optional[Literal["1", "2"]]
    email: Optional[Annotated[str, max_utf8_bytes(64)]]
    biz_mail: Optional[Annotated[str, max_utf8_bytes(64)]]
    is_leader_in_dept: list[int]
    direct_leader: Annotated[list[str], Field(max_length=1)]
    enable: Optional[BinaryFlag]
    avatar_media_id: Annotated[Optional[str], Field(alias="avatar_mediaid")]
    telephone: Optional[str]
    address: Optional[Annotated[str, Field(max_length=128)]]
    main_department: Optional[int]
    ext_attr: Annotated[ExtendedAttributes, Field(alias="extattr")]
    to_invite: Optional[bool]
    external_position: Optional[str]
    external_profile: ExternalProfile


class CreateResponse(StatusResponse):
    """创建成员的返回字段.

    Attributes:
        created_department_list: 因填写不存在的部门，新增的部门列表。
    """

    created_department_list: Optional[JSONObject] = Field(
        None, description="因填写不存在的部门，新增的部门列表"
    )


class GetResponse(StatusResponse):
    """读取成员的返回字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        name: 成员名称。
        department: 成员所属部门id列表，仅返回该应用有查看权限的部门id。
        order: 部门内的排序值，默认为0。
        position: 职务信息。
        mobile: 手机号码，代开发自建应用需要管理员授权且成员oauth2授权获取。
        gender: 性别。
        email: 邮箱，代开发自建应用需要管理员授权且成员oauth2授权获取。
        biz_mail: 企业邮箱，代开发自建应用需要管理员授权且成员oauth2授权获取。
        is_leader_in_dept: 表示在所在的部门内是否为部门负责人，数量与department一致。
        direct_leader: 直属上级UserID，返回在应用可见范围内的直属上级列表，最多有1个直属上级。
        avatar: 头像url。
        thumb_avatar: 头像缩略图url。
        telephone: 座机。
        alias: 别名。
        address: 地址。
        open_user_id: 全局唯一，协议字段 open_userid。
        main_department: 主部门，仅当应用对主部门有查看权限时返回。
        ext_attr: 扩展属性，字段详见成员扩展属性，协议字段 extattr。
        status: 激活状态: 1=已激活，2=已禁用，4=未激活，5=退出企业。
        qr_code: 员工个人二维码，扫描可添加为外部联系人(注意返回的是一个url，可在浏览器上打开该url以展示二维码)。
        external_position: 对外职务，如果设置了该值，则以此作为对外展示的职务，否则以position来展示。
        external_profile: 成员对外属性，字段详情见对外属性。
    """

    user_id: Optional[str] = Field(None, alias="userid", description="成员UserID")
    name: Optional[str] = Field(None, description="成员名称")
    department: Optional[list[StrictInt]] = Field(
        None, description="成员所属部门id列表，仅返回该应用有查看权限的部门id"
    )
    order: Optional[list[StrictInt]] = Field(
        None, description="部门内的排序值，默认为0"
    )
    position: Optional[str] = Field(None, description="职务信息")
    mobile: Optional[str] = Field(
        None, description="手机号码，代开发自建应用需要管理员授权且成员oauth2授权获取"
    )
    gender: Optional[str] = Field(None, description="性别")
    email: Optional[str] = Field(
        None, description="邮箱，代开发自建应用需要管理员授权且成员oauth2授权获取"
    )
    biz_mail: Optional[str] = Field(
        None, description="企业邮箱，代开发自建应用需要管理员授权且成员oauth2授权获取"
    )
    is_leader_in_dept: Optional[list[StrictInt]] = Field(
        None, description="表示在所在的部门内是否为部门负责人，数量与department一致"
    )
    direct_leader: Optional[list[str]] = Field(
        None,
        description="直属上级UserID，返回在应用可见范围内的直属上级列表，最多有1个直属上级",
    )
    avatar: Optional[str] = Field(None, description="头像url")
    thumb_avatar: Optional[str] = Field(None, description="头像缩略图url")
    telephone: Optional[str] = Field(None, description="座机")
    alias: Optional[str] = Field(None, description="别名")
    address: Optional[str] = Field(None, description="地址")
    open_user_id: Optional[str] = Field(
        None, alias="open_userid", description="全局唯一"
    )
    main_department: Optional[StrictInt] = Field(
        None, description="主部门，仅当应用对主部门有查看权限时返回"
    )
    ext_attr: Optional[JSONObject] = Field(
        None, alias="extattr", description="扩展属性，字段详见成员扩展属性"
    )
    status: Optional[StrictInt] = Field(
        None, description="激活状态: 1=已激活，2=已禁用，4=未激活，5=退出企业"
    )
    qr_code: Optional[str] = Field(
        None,
        description="员工个人二维码，扫描可添加为外部联系人(注意返回的是一个url，可在浏览器上打开该url以展示二维码)",
    )
    external_position: Optional[str] = Field(
        None,
        description="对外职务，如果设置了该值，则以此作为对外展示的职务，否则以position来展示",
    )
    external_profile: Optional[JSONObject] = Field(
        None, description="成员对外属性，字段详情见对外属性"
    )


class GetUserIdByEmailBody(TypedDict, total=False):
    """邮箱获取userid的 JSON 业务字段.

    Attributes:
        email: 用于查找成员的邮箱地址。默认按企业邮箱查询，必填。
        email_type: 邮箱类型：1-企业邮箱（默认）；2-个人邮箱。
    """

    email: Required[str]
    email_type: IntOption[Literal[1, 2]]


class GetUserIdByEmailResponse(StatusResponse):
    """邮箱获取userid的返回字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
    """

    user_id: Optional[str] = Field(None, alias="userid", description="成员UserID")


def _check_mobile_length(value: str) -> str:
    """按协议字节数校验用于查询成员的手机号.

    Args:
        value: 调用方填写的手机号码。

    Returns:
        未经改写的原始手机号码。

    Raises:
        ValueError: 手机号的 UTF-8 长度不在 5 至 32 字节之间。
    """
    if not 5 <= len(value.encode("utf-8")) <= 32:
        raise ValueError("Expected a mobile number of 5 to 32 UTF-8 bytes")
    return value


class GetUserIdBody(TypedDict, total=False):
    """手机号获取userid的 JSON 业务字段.

    Attributes:
        mobile: 用户在企业微信通讯录中的手机号码。长度为5~32个字节，必填。
    """

    mobile: Required[Annotated[str, AfterValidator(_check_mobile_length)]]


class GetUserIdResponse(StatusResponse):
    """手机号获取userid的返回字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
    """

    user_id: Optional[str] = Field(None, alias="userid", description="成员UserID")


class GetUserInfoResponse(StatusResponse):
    """通过授权码获取企业成员身份的返回字段.

    Attributes:
        user_id: 成员标识，协议字段 UserId。
    """

    user_id: Optional[str] = Field(None, alias="UserId", description="成员UserID")


class ListIdBody(TypedDict, total=False):
    """获取成员ID列表的 JSON 业务字段.

    Attributes:
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用不填。
        limit: 分页，预期请求的数据量，取值范围 1 ~ 10000。
    """

    cursor: str
    limit: Annotated[int, Field(le=10000, ge=1)]


class DepartmentUser(BaseResponse):
    """通过通讯录同步凭据读取的成员与部门关系.

    Attributes:
        user_id: 企业内成员标识，协议字段 userid。
        department: 该条关系对应的部门 ID。
    """

    user_id: str = Field(alias="userid", min_length=1)
    department: int = Field(strict=True)


class AuthorizedDepartmentUser(BaseResponse):
    """第三方应用通过通讯录编辑授权读取的成员与部门关系.

    Attributes:
        open_user_id: 授权成员标识，协议字段 open_userid。
        department: 该条关系对应的部门 ID。
    """

    open_user_id: str = Field(alias="open_userid", min_length=1)
    department: int = Field(strict=True)


_Relation = TypeVar(
    "_Relation",
    covariant=True,
    bound=Union[DepartmentUser, AuthorizedDepartmentUser],
    default=Union[DepartmentUser, AuthorizedDepartmentUser],
)


class ListIdResponse(StatusResponse, Generic[_Relation]):
    """获取成员与部门关系的一页结果.

    Attributes:
        next_cursor: 分页游标，下次请求时填写以获取之后分页的记录。
        dept_user: 每条记录表示一个部门归属，同一成员可以出现多次。
    """

    next_cursor: Optional[str] = Field(
        None, description="分页游标，下次请求时填写以获取之后分页的记录"
    )
    # 使用 JSON 数组的原生校验器，避免 Sequence 的包装器丢失按别名校验的设置。
    dept_user: list[_Relation]


class ContactListIdResponse(ListIdResponse[DepartmentUser]):
    """通讯录同步凭据返回的成员与部门关系."""


class AuthorizedListIdResponse(ListIdResponse[AuthorizedDepartmentUser]):
    """第三方授权企业返回的成员与部门关系."""


class ListMemberAuthBody(TypedDict, total=False):
    """获取成员授权列表的 JSON 业务字段.

    Attributes:
        cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。
        limit: 每次拉取的数据量，默认值和最大值都为1000。
    """

    cursor: str
    limit: Annotated[int, Field(le=1000)]


class ListMemberAuthResponse(StatusResponse):
    """获取成员授权列表的返回字段.

    Attributes:
        next_cursor: 当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页。
        member_auth_list: 成员授权列表。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="当前数据最后一个key值，如果下次调用带上该值则从该key值往后拉，用于实现分页拉取，返回空字符串代表已经是最后一页",
    )
    member_auth_list: Optional[list[JSONObject]] = Field(
        None, description="成员授权列表"
    )


class ListResponse(StatusResponse):
    """获取部门成员详情的返回字段.

    Attributes:
        user_list: 成员列表，协议字段 userlist。
    """

    user_list: Optional[list[JSONObject]] = Field(
        None, alias="userlist", description="成员列表"
    )


class ListSelectedTicketUserBody(TypedDict, total=False):
    """获取选人ticket对应的用户的 JSON 业务字段.

    Attributes:
        selected_ticket: 选人组件返回的临时票据，必填。
    """

    selected_ticket: Required[str]


class ListSelectedTicketUserResponse(StatusResponse):
    """获取选人ticket对应的用户的返回字段.

    Attributes:
        operator_open_user_id: 选人用户的open_userid，协议字段 operator_open_userid。
        open_user_id_list: 此次选人操作中，在应用可见范围内的open_userid列表，协议字段 open_userid_list。
        unauth_open_user_id_list: 此次选人操作中，不在应用可见范围内的open_userid列表，协议字段 unauth_open_userid_list。
        total: 用户选择的总人数。
    """

    operator_open_user_id: Optional[str] = Field(
        None, alias="operator_open_userid", description="选人用户的open_userid"
    )
    open_user_id_list: Optional[list[str]] = Field(
        None,
        alias="open_userid_list",
        description="此次选人操作中，在应用可见范围内的open_userid列表",
    )
    unauth_open_user_id_list: Optional[list[str]] = Field(
        None,
        alias="unauth_open_userid_list",
        description="此次选人操作中，不在应用可见范围内的open_userid列表",
    )
    total: Optional[StrictInt] = Field(None, description="用户选择的总人数")


class SimpleListResponse(StatusResponse):
    """获取部门成员的返回字段.

    Attributes:
        user_list: 成员列表，协议字段 userlist。
    """

    user_list: Optional[list[JSONObject]] = Field(
        None, alias="userlist", description="成员列表"
    )


class TfaSuccBody(TypedDict, total=False):
    """使用二次验证的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        tfa_code: 接口返回的tfa_code`tfa_code五分钟内有效且只能使用一次`，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    tfa_code: Required[str]


class UpdateBody(TypedDict, total=False):
    """更新成员的 JSON 业务字段.

    Attributes:
        name: 成员名称。长度为1~64个utf8字符。
        department: 成员所属部门id列表，不超过100个。
        order: 部门内的排序值，默认为0。当有传入department时有效。数量必须和department一致，数值越大排序越前面。有效的值范围是[0, 2^32)。
        position: 职务信息。长度为0~128个utf8字符。
        mobile: 手机号码。企业内必须唯一。若成员已激活企业微信，则需成员自行修改（此情况下该参数被忽略，但不会报错） ，中国大陆手机号码可省略“+86”，其他国家或地区必须要带上国际码。
        gender: 性别。1表示男性，2表示女性。
        email: 邮箱。可填写企业已有的邮箱账号，方便同事获取成员的邮箱账号以发邮件。长度6~64个字节，且为有效的email格式。企业内必须唯一。境外成员可用此邮箱登录企业微信。
        biz_mail: 如果企业已开通腾讯企业邮（企业微信邮箱），设置该值可创建企业邮箱账号。长度6~63个字节，且为有效的企业邮箱格式。企业内必须唯一。未填写则系统会为用户生成默认企业邮箱（由系统生成的邮箱可修改一次）。
        biz_mail_alias: 企业邮箱别名。长度6~63个字节，且为有效的企业邮箱格式。企业内必须唯一，最多可设置5个别名。更新时为覆盖式更新。传空结构或传空数组会清空当前企业邮箱别名。
        is_leader_in_dept: 部门负责人字段，个数必须和department一致，表示在所在的部门内是否为负责人。0-否，1-是。
        direct_leader: 直属上级，可以设置企业范围内成员为直属上级，最多设置1个。
        enable: 启用/禁用成员。1表示启用成员，0表示禁用成员。
        avatar_media_id: 成员头像的mediaid，通过接口上传图片获得的mediaid，协议字段 avatar_mediaid。
        telephone: 座机。由1-32位的纯数字、“-”、“+”或“,”组成。
        alias: 别名。长度为1-64个utf8字符。
        address: 地址。长度最大128个字符。
        main_department: 成员主部门的 ID。
        ext_attr: 后台已配置的扩展属性，协议字段 extattr。
        external_position: 对外职务，如果设置了该值，则以此作为对外展示的职务，否则以position来展示。不超过12个汉字。
        external_profile: 对外展示的公司名称、视频号及自定义属性。
    """

    name: Annotated[str, Field(min_length=1, max_length=64)]
    department: Annotated[list[int], Field(max_length=100)]
    order: list[int]
    position: Optional[Annotated[str, Field(max_length=128)]]
    mobile: Optional[str]
    gender: Optional[Literal["1", "2"]]
    email: Optional[Annotated[str, max_utf8_bytes(64)]]
    biz_mail: Optional[Annotated[str, max_utf8_bytes(63)]]
    biz_mail_alias: MailAliases
    is_leader_in_dept: list[int]
    direct_leader: Annotated[list[str], Field(max_length=1)]
    enable: Optional[BinaryFlag]
    avatar_media_id: Annotated[Optional[str], Field(alias="avatar_mediaid")]
    telephone: Optional[str]
    alias: Optional[Annotated[str, Field(max_length=64)]]
    address: Optional[Annotated[str, Field(max_length=128)]]
    main_department: Optional[int]
    ext_attr: Annotated[ExtendedAttributes, Field(alias="extattr")]
    external_position: Optional[str]
    external_profile: ExternalProfile


class BatchDeleteRequestBody(TypedDict):
    """Batch Delete Request Body 字段.

    Attributes:
        user_id_list: 成员UserID列表。对应管理端的账号。最多支持200个。若存在无效UserID，直接返回错误，协议字段 useridlist，最短长度 1。
    """

    user_id_list: Annotated[
        list[str], Field(alias="useridlist", min_length=1, max_length=200)
    ]


class ConvertToOpenIdRequestBody(TypedDict):
    """Convert To Open Id Request Body 字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，最短长度 1。
    """

    user_id: Annotated[str, Field(alias="userid", min_length=1)]


class ConvertToUserIdRequestBody(TypedDict):
    """Convert To User Id Request Body 字段.

    Attributes:
        open_id: 企业微信成员userid对应的openid，协议字段 openid，最短长度 1。
    """

    open_id: Annotated[str, Field(alias="openid", min_length=1)]


class CreateRequestBody(CreateBody):
    """Create Request Body 字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，最短长度 1。
        name: 成员名称。长度为1~64个utf8字符，最短长度 1。
    """

    user_id: Annotated[str, Field(alias="userid", min_length=1), max_utf8_bytes(64)]
    name: Annotated[str, Field(min_length=1, max_length=64)]


class UpdateRequestBody(UpdateBody):
    """Update Request Body 字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，最短长度 1。
    """

    user_id: Annotated[str, Field(alias="userid", min_length=1), max_utf8_bytes(64)]
