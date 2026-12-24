"""企业微信 service.service 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import AccessTokenResponse as AccessTokenResponse
from ...core.models import (
    BinaryFlag,
    IntOption,
    JSONObject,
    JSONValue,
    RequestFields,
    max_utf8_bytes,
)
from ...core.models import StatusResponse as StatusResponse
from ..credentials import (
    ProviderTokenResponse as ProviderTokenResponse,
)
from ..credentials import (
    SuiteTokenResponse as SuiteTokenResponse,
)


class SessionInfo(RequestFields, total=False):
    """第三方应用授权配置.

    Attributes:
        appid: 授权的应用标识列表。
        auth_type: 授权类型。
    """

    appid: list[int]
    auth_type: int


class AddDeviceBody(TypedDict, total=False):
    """添加设备实例的 JSON 业务字段.

    Attributes:
        model_id: 设备的型号id，在服务商管理端添加设备型号之后，可以查看型号id，必填。
        device_sn: 硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同，必填。
    """

    model_id: Required[str]
    device_sn: Required[Annotated[str, max_utf8_bytes(128)]]


class AddDeviceResponse(StatusResponse):
    """添加设备实例的返回字段.

    Attributes:
        device_info: 硬件设备信息。
    """

    device_info: JSONValue = Field(None, description="device_info")


class BatchAuthBody(TypedDict, total=False):
    """安装第三方应用的 JSON 业务字段.

    Attributes:
        auth_app: 每项为一个待安装的第三方应用授权对象，嵌套键使用协议原名，必填。
    """

    auth_app: Required[list[JSONObject]]


class BatchAuthResponse(StatusResponse):
    """安装第三方应用的返回字段.

    Attributes:
        result: 各处理对象对应的执行结果。
    """

    result: JSONValue = Field(None, description="result")


class CorpIdToOpenCorpIdBody(TypedDict, total=False):
    """corpid转换的 JSON 业务字段.

    Attributes:
        corp_id: 待获取的企业ID，协议字段 corpid，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]


class CorpIdToOpenCorpIdResponse(StatusResponse):
    """corpid转换的返回字段.

    Attributes:
        open_corp_id: 转换后的加密企业标识，协议字段 open_corpid。
    """

    open_corp_id: Optional[str] = Field(
        None, alias="open_corpid", description="转换后的加密企业标识"
    )


class DelDeviceBody(TypedDict, total=False):
    """删除设备实例的 JSON 业务字段.

    Attributes:
        device_sn: 硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同，必填。
    """

    device_sn: Required[Annotated[str, max_utf8_bytes(128)]]


class FetchDeviceLogBody(TypedDict, total=False):
    """上传设备日志的 JSON 业务字段.

    Attributes:
        device_sn: 硬件序列号，只能包含数字和大小写字母，长度最大为128字节，必填。
        hint: 提示参数，企业微信后台会将此参数透传给设备，设备可根据此参数来决定要上传哪部分日志，服务商可根据实际业务需求来使用此参数，最长为128字节。
    """

    device_sn: Required[Annotated[str, max_utf8_bytes(128)]]
    hint: Annotated[str, max_utf8_bytes(128)]


class FinishOpenIdMigrationBody(TypedDict, total=False):
    """代开发应用设置迁移完成的 JSON 业务字段.

    Attributes:
        corp_id: 待获取的企业ID，协议字段 corpid，必填。
        agent_id: 企业应用标识，协议字段 agentid。
        open_id_type: id类型：1-userid与corpid; 3-external_userid及external_tagid，协议字段 openid_type，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    agent_id: Annotated[int, Field(alias="agentid")]
    open_id_type: Required[Annotated[list[int], Field(alias="openid_type")]]


class GetAccountBalanceResponse(StatusResponse):
    """充值账户余额查询的返回字段.

    Attributes:
        balance: 充值账户余额，单位为分。
    """

    balance: JSONValue = Field(None, description="充值账户余额，单位为分")


class GetAdminListBody(TypedDict, total=False):
    """获取应用的管理员列表的 JSON 业务字段.

    Attributes:
        auth_corp_id: 授权方corpid，协议字段 auth_corpid，必填。
        agent_id: 企业应用标识，协议字段 agentid，必填。
    """

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    agent_id: Required[Annotated[int, Field(alias="agentid")]]


class GetAdminListResponse(StatusResponse):
    """获取应用的管理员列表的返回字段.

    Attributes:
        admin: 应用的管理员列表（不包括外部管理员），成员授权模式下，不返回管理员。
    """

    admin: JSONValue = Field(
        None,
        description="应用的管理员列表（不包括外部管理员），成员授权模式下，不返回管理员",
    )


class GetAppQrCodeBody(TypedDict, total=False):
    """获取应用二维码的 JSON 业务字段.

    Attributes:
        app_id: 第三方应用id，单应用不需要该参数，多应用旧套件才需要传该参数。若不传默认为1，协议字段 appid。
        state: state值，用于区分不同的安装渠道，可以填写a-zA-Z0-9，长度不可超过32个字节，默认为空。扫应用带参二维码授权安装后，接口会返回该state值。
        style: 应用二维码样式。
        result_type: 结果返回方式，默认为返回二维码图片buffer。1：二维码图片buffer，2：二维码图片url。
    """

    app_id: Annotated[int, Field(alias="appid")]
    state: str
    style: int
    result_type: IntOption[Literal[1, 2]]


class GetAuthInfoResponse(StatusResponse):
    """查询授权企业的应用授权信息的返回字段.

    Attributes:
        dealer_corp_info: 代理服务商企业信息。
        auth_corp_info: 授权方企业信息。
        auth_info: 授权信息。
    """

    dealer_corp_info: JSONValue = Field(None, description="代理服务商企业信息")
    auth_corp_info: JSONValue = Field(None, description="授权方企业信息")
    auth_info: JSONValue = Field(None, description="授权信息")


class GetCustomizedAuthUrlBody(TypedDict, total=False):
    """获取带参授权链接的 JSON 业务字段.

    Attributes:
        state: state值，可以填写a-zA-Z0-9，长度不可超过32个字节。当扫带参二维码授权代开发模版时，接口会返回该state值，必填。
        template_id_list: 代开发自建应用模版ID列表，数量不能超过9个，协议字段 templateid_list，必填。
    """

    state: Required[str]
    template_id_list: Required[
        Annotated[list[str], Field(alias="templateid_list", max_length=9)]
    ]


class GetCustomizedAuthUrlResponse(StatusResponse):
    """获取带参授权链接的返回字段.

    Attributes:
        qr_code_url: 可用来生成二维码的授权url，需要开发者自行生成为二维码，协议字段 qrcode_url。
        expires_in: 有效期（秒）。
    """

    qr_code_url: JSONValue = Field(
        None,
        alias="qrcode_url",
        description="可用来生成二维码的授权url，需要开发者自行生成为二维码",
    )
    expires_in: JSONValue = Field(None, description="有效期（秒）")


class GetDeviceAuthInfoBody(TypedDict, total=False):
    """查询设备绑定信息的 JSON 业务字段.

    Attributes:
        device_sn: 硬件序列号，必填。
    """

    device_sn: Required[str]


class GetDeviceAuthInfoResponse(StatusResponse):
    """查询设备绑定信息的返回字段.

    Attributes:
        auth_corp_info: 授权企业信息。
        device_info: 硬件设备信息。
    """

    auth_corp_info: JSONValue = Field(None, description="auth_corp_info")
    device_info: JSONValue = Field(None, description="device_info")


class GetLoginInfoBody(TypedDict, total=False):
    """获取登录服务商网站的用户信息的 JSON 业务字段.

    Attributes:
        auth_code: oauth2.0授权企业微信管理员登录产生的code，最长为512字节。只能使用一次，5分钟未被使用自动过期，必填。
    """

    auth_code: Required[Annotated[str, max_utf8_bytes(512)]]


class GetLoginInfoResponse(StatusResponse):
    """获取登录服务商网站的用户信息的返回字段.

    Attributes:
        user_type: 登录用户的类型：1.创建者 2.内部系统管理员 3.外部系统管理员 4.分级管理员 5.成员，协议字段 usertype。
        user_info: 登录用户的信息。
        corp_info: 授权方企业信息。
        agent: 该管理员在该提供商中能使用的应用列表，当登录用户为管理员时返回。
        auth_info: 该管理员拥有的通讯录权限，当登录用户为管理员时返回。
    """

    user_type: JSONValue = Field(
        None,
        alias="usertype",
        description="登录用户的类型：1.创建者 2.内部系统管理员 3.外部系统管理员 4.分级管理员 5.成员",
    )
    user_info: JSONValue = Field(None, description="登录用户的信息")
    corp_info: JSONValue = Field(None, description="授权方企业信息")
    agent: JSONValue = Field(
        None,
        description="该管理员在该提供商中能使用的应用列表，当登录用户为管理员时返回",
    )
    auth_info: JSONValue = Field(
        None, description="该管理员拥有的通讯录权限，当登录用户为管理员时返回"
    )


class GetOrderBody(TypedDict, total=False):
    """获取订单详情的 JSON 业务字段.

    Attributes:
        order_id: 订单号，协议字段 orderid，必填。
    """

    order_id: Required[Annotated[str, Field(alias="orderid")]]


class GetOrderListBody(TypedDict, total=False):
    """获取订单列表的 JSON 业务字段.

    Attributes:
        start_time: 起始时间，UNIX时间戳，必填。
        end_time: 终止时间，UNIX时间戳，必填。
        test_mode: 指定拉取正式或测试授权的订单。默认值为0，其中 0-正式授权，1-测试授权。
    """

    start_time: Required[int]
    end_time: Required[int]
    test_mode: BinaryFlag


class GetOrderListResponse(StatusResponse):
    """获取订单列表的返回字段.

    Attributes:
        order_list: 订单列表。
    """

    order_list: JSONValue = Field(None, description="订单列表")


class GetOrderResponse(StatusResponse):
    """获取订单详情的返回字段.

    Attributes:
        order_id: 订单号，协议字段 orderid。
        order_status: 订单状态。
        order_type: 订单类型。
        paid_corp_id: 客户企业的corpid，协议字段 paid_corpid。
        operator_id: 下单操作人员userid。
        suite_id: 应用id，协议字段 suiteid。
        app_id: 套件应用id（仅旧套件有该字段），协议字段 appid。
        edition_id: 购买版本ID。
        edition_name: 购买版本名字。
        price: 应付价格，单位分。
        user_count: 购买的人数。
        order_period: 购买的时长，单位为天。
        order_time: 下单时间（UNIX时间戳）。
        paid_time: 付款时间（UNIX时间戳）。
        begin_time: 购买生效期的开始时间（UNIX时间戳）。
        end_time: 购买生效期的结束时间（UNIX时间戳）。
        order_from: 下单来源。
        operator_corp_id: 下单方corpid，协议字段 operator_corpid。
        service_share_amount: 服务商分成金额，单位分。
        platform_share_amount: 平台分成金额，单位分。
        dealer_share_amount: 代理商分成金额，单位分。
        dealer_corp_info: 渠道商信息（仅当有渠道商报备后才会有此字段）。
    """

    order_id: JSONValue = Field(None, alias="orderid", description="订单号")
    order_status: JSONValue = Field(None, description="订单状态")
    order_type: JSONValue = Field(None, description="订单类型")
    paid_corp_id: JSONValue = Field(
        None, alias="paid_corpid", description="客户企业的corpid"
    )
    operator_id: JSONValue = Field(None, description="下单操作人员userid")
    suite_id: JSONValue = Field(None, alias="suiteid", description="应用id")
    app_id: JSONValue = Field(
        None, alias="appid", description="套件应用id（仅旧套件有该字段）"
    )
    edition_id: JSONValue = Field(None, description="购买版本ID")
    edition_name: JSONValue = Field(None, description="购买版本名字")
    price: JSONValue = Field(None, description="应付价格，单位分")
    user_count: JSONValue = Field(None, description="购买的人数")
    order_period: JSONValue = Field(None, description="购买的时长，单位为天")
    order_time: JSONValue = Field(None, description="下单时间（UNIX时间戳）")
    paid_time: JSONValue = Field(None, description="付款时间（UNIX时间戳）")
    begin_time: JSONValue = Field(
        None, description="购买生效期的开始时间（UNIX时间戳）"
    )
    end_time: JSONValue = Field(None, description="购买生效期的结束时间（UNIX时间戳）")
    order_from: JSONValue = Field(None, description="下单来源")
    operator_corp_id: JSONValue = Field(
        None, alias="operator_corpid", description="下单方corpid"
    )
    service_share_amount: JSONValue = Field(None, description="服务商分成金额，单位分")
    platform_share_amount: JSONValue = Field(None, description="平台分成金额，单位分")
    dealer_share_amount: JSONValue = Field(None, description="代理商分成金额，单位分")
    dealer_corp_info: JSONValue = Field(
        None, description="渠道商信息（仅当有渠道商报备后才会有此字段）"
    )


class GetPermanentCodeResponse(StatusResponse):
    """获取企业永久授权码的返回字段.

    Attributes:
        access_token: 授权方（企业）access_token,最长为512字节。
        expires_in: 授权方（企业）access_token超时时间（秒）。
        permanent_code: 企业微信永久授权码,最长为512字节。
        dealer_corp_info: 代理服务商企业信息。
        auth_corp_info: 授权方企业信息。
        auth_info: 授权信息。
        auth_user_info: 授权管理员的信息，可能不返回。
        register_code_info: 推广二维码安装相关信息，扫推广二维码安装时返回。
        state: 安装应用时，扫码或者授权链接中带的state值。
    """

    access_token: JSONValue = Field(
        None, description="授权方（企业）access_token,最长为512字节"
    )
    expires_in: JSONValue = Field(
        None, description="授权方（企业）access_token超时时间（秒）"
    )
    permanent_code: JSONValue = Field(
        None, description="企业微信永久授权码,最长为512字节"
    )
    dealer_corp_info: JSONValue = Field(None, description="代理服务商企业信息")
    auth_corp_info: JSONValue = Field(None, description="授权方企业信息")
    auth_info: JSONValue = Field(None, description="授权信息")
    auth_user_info: JSONValue = Field(None, description="授权管理员的信息，可能不返回")
    register_code_info: JSONValue = Field(
        None, description="推广二维码安装相关信息，扫推广二维码安装时返回"
    )
    state: JSONValue = Field(
        None, description="安装应用时，扫码或者授权链接中带的state值"
    )


class GetPreAuthCodeResponse(StatusResponse):
    """获取预授权码的返回字段.

    Attributes:
        pre_auth_code: 预授权码,最长为512字节。
        expires_in: 有效期（秒）。
    """

    pre_auth_code: JSONValue = Field(None, description="预授权码,最长为512字节")
    expires_in: JSONValue = Field(None, description="有效期（秒）")


class GetRegisterCodeBody(TypedDict, total=False):
    """获取注册码的 JSON 业务字段.

    Attributes:
        template_id: 推广包ID，最长为128个字节。在“-应用管理-推广二维码”，创建的推广码详情可查看，必填。
        corp_name: 企业名称。
        admin_name: 管理员姓名。
        admin_mobile: 管理员手机号。
        state: 用户自定义的状态值。只支持英文字母和数字，最长为128字节。若指定该参数， 接口 及 会相应返回该字段值。
        follow_user: 跟进人的userid，必须是服务商所在企业的成员。若配置该值，则由该注册码创建的企业，在服务商管理后台，该企业的报备记录会自动标注跟进人员为指定成员。
    """

    template_id: Required[Annotated[str, max_utf8_bytes(128)]]
    corp_name: str
    admin_name: str
    admin_mobile: str
    state: Annotated[str, max_utf8_bytes(128)]
    follow_user: str


class GetRegisterCodeResponse(StatusResponse):
    """获取注册码的返回字段.

    Attributes:
        register_code: 注册码，只能消费一次。
        expires_in: register_code有效期，生成链接需要在有效期内点击跳转。
    """

    register_code: JSONValue = Field(None, description="注册码，只能消费一次")
    expires_in: JSONValue = Field(
        None, description="register_code有效期，生成链接需要在有效期内点击跳转"
    )


class GetRegisterInfoBody(TypedDict, total=False):
    """查询注册状态的 JSON 业务字段.

    Attributes:
        register_code: 查询的注册码，register_code生成后的查询有效期为24小时。仅支持 或者返回的register_code调用，必填。
    """

    register_code: Required[str]


class GetRegisterInfoResponse(StatusResponse):
    """查询注册状态的返回字段.

    Attributes:
        corp_id: 企业的corpid，协议字段 corpid。
        contact_sync: 通讯录迁移的凭证信息。
        auth_user_info: 授权管理员的信息。
        state: 用户自定义的状态值，参数值由接口 获取注册码 指定。
        template_id: 推广包ID。
    """

    corp_id: JSONValue = Field(None, alias="corpid", description="企业的corpid")
    contact_sync: JSONValue = Field(None, description="通讯录迁移的凭证信息")
    auth_user_info: JSONValue = Field(None, description="授权管理员的信息")
    state: JSONValue = Field(
        None, description="用户自定义的状态值，参数值由接口 获取注册码 指定"
    )
    template_id: JSONValue = Field(None, description="推广包ID")


class GetUserInfo3rdResponse(StatusResponse):
    """获取访问用户身份的返回字段.

    Attributes:
        corp_id: 用户所属企业的corpid，协议字段 CorpId。
        user_id: 成员标识，协议字段 UserId。
        device_id: 手机设备号(由企业微信在安装时随机生成，删除重装会改变，升级不受影响)，协议字段 DeviceId。
        external_user_id: 客户标识，协议字段 external_userid。
        parents: 家长在各学校的身份信息。
        open_id: 非企业成员对当前服务商的唯一标识，协议字段 OpenId。
    """

    corp_id: JSONValue = Field(None, alias="CorpId", description="用户所属企业的corpid")
    user_id: JSONValue = Field(None, alias="UserId", description="用户在企业内的UserID")
    device_id: JSONValue = Field(
        None,
        alias="DeviceId",
        description="手机设备号(由企业微信在安装时随机生成，删除重装会改变，升级不受影响)",
    )
    external_user_id: Optional[str] = Field(
        None, alias="external_userid", description="客户标识"
    )
    parents: Optional[list[JSONObject]] = Field(
        None, description="家长在各学校的身份信息"
    )
    open_id: Optional[str] = Field(
        None, alias="OpenId", description="非企业成员对当前服务商的唯一标识"
    )


class ListDeviceBody(TypedDict, total=False):
    """获取设备列表的 JSON 业务字段.

    Attributes:
        offset: 用于分页拉取数据，表示偏移量。
        limit: 用于分页拉取数据，表示请求的数据条数。
    """

    offset: int
    limit: int


class ListDeviceResponse(StatusResponse):
    """获取设备列表的返回字段.

    Attributes:
        device_list: 设备信息列表。
    """

    device_list: JSONValue = Field(None, description="设备信息列表")


class ProlongTryBody(TypedDict, total=False):
    """延长试用期的 JSON 业务字段.

    Attributes:
        buyer_corp_id: 购买方corpid，协议字段 buyer_corpid，必填。
        prolong_days: 延长天数，必填。
        app_id: 仅旧套件需要填此参数，协议字段 appid。
    """

    buyer_corp_id: Required[Annotated[str, Field(alias="buyer_corpid")]]
    prolong_days: Required[int]
    app_id: Annotated[int, Field(alias="appid")]


class ProlongTryResponse(StatusResponse):
    """延长试用期的返回字段.

    Attributes:
        try_end_time: 延长后的试用到期时间（UNIX时间戳）。
    """

    try_end_time: JSONValue = Field(
        None, description="延长后的试用到期时间（UNIX时间戳）"
    )


class ResetSecretNoBody(TypedDict, total=False):
    """重置设备SecretNo的 JSON 业务字段.

    Attributes:
        device_sn: 硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同，必填。
    """

    device_sn: Required[Annotated[str, max_utf8_bytes(128)]]


class SetPrinterSupportStateBody(TypedDict, total=False):
    """设置打印机支持状态的 JSON 业务字段.

    Attributes:
        device_sn: 硬件序列号，只能包含数字和大小写字母，长度最大为128字节，不可与之前已导入的相同，必填。
        not_supported_printer: 是否支持打印机，1：不支持，0：支持，必填。
    """

    device_sn: Required[Annotated[str, max_utf8_bytes(128)]]
    not_supported_printer: Required[bool]


class SetSchoolConfigBody(TypedDict, total=False):
    """设置企业相关配置的 JSON 业务字段.

    Attributes:
        follow_type: 是否可以扫码填写资料加入 2：关闭 1：打开。
        auto_subscribe: 家长是否静默关注，默认为false。
        close_hongbao_invite: 是否关闭邀请红包，默认为false。
        chat_create_mode: 班级群创建方式，目前支持“自动创建”或“手动创建”两种方式，取值范围： 0：自动创建，1：手动创建， 默认为0。
        manual_edit: 是否允许手工编辑通讯录，默认为false。
    """

    follow_type: IntOption[Literal[1, 2]]
    auto_subscribe: bool
    close_hongbao_invite: bool
    chat_create_mode: BinaryFlag
    manual_edit: bool


class SetSessionInfoBody(TypedDict, total=False):
    """设置授权配置的 JSON 业务字段.

    Attributes:
        pre_auth_code: 预授权码，必填。
        session_info: 本次授权过程中需要用到的会话信息，必填。
    """

    pre_auth_code: Required[str]
    session_info: Required[SessionInfo]


class GetPermanentCodeRequestBody(TypedDict):
    """Get Permanent Code Request Body 字段.

    Attributes:
        auth_code: ，会在授权成功时附加在redirect_uri中跳转回第三方服务商网站，或通过回调推送给服务商。长度为64至512个字节，最短长度 1。
    """

    auth_code: Annotated[str, Field(min_length=1)]


class GetAppQrCodeRequestBody(GetAppQrCodeBody):
    """Get App Qr Code Request Body 字段.

    Attributes:
        suite_id: 第三方应用id（即ww或wx开头的suiteid）。
    """

    suite_id: str
