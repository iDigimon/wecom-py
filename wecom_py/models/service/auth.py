"""服务商与套件取证、应用授权及网页授权的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields, StatusResponse


class GetUserDetail3rdBody(TypedDict, total=False):
    """获取访问用户敏感信息的 JSON 业务字段.

    Attributes:
        user_ticket: 成员票据，必填。
    """

    user_ticket: Required[str]


class GetUserDetail3rdResponse(StatusResponse):
    """获取访问用户敏感信息的返回字段.

    Attributes:
        corp_id: 用户所属企业的corpid，协议字段 corpid。
        user_id: 成员标识，协议字段 userid。
        name: 成员姓名，此字段从2019年12月30日起，对新创建第三方应用不再返回真实name，使用userid代替name返回，2020年6月30日起，对所有历史第三方应用不再返回，第三方页面需要通过通讯录展示组件来展示。
        gender: 性别。
        avatar: 头像url。
        qr_code: 员工个人二维码（扫描可添加为外部联系人），仅在用户同意snsapi_privateinfo授权时返回。
    """

    corp_id: Optional[str] = Field(
        None, alias="corpid", description="用户所属企业的corpid"
    )
    user_id: Optional[str] = Field(None, alias="userid", description="成员UserID")
    name: Optional[str] = Field(
        None,
        description="成员姓名，此字段从2019年12月30日起，对新创建第三方应用不再返回真实name，使用userid代替name返回，2020年6月30日起，对所有历史第三方应用不再返回，第三方页面需要通过通讯录展示组件来展示名字",
    )
    gender: Optional[str] = Field(None, description="性别")
    avatar: Optional[str] = Field(None, description="头像url")
    qr_code: Optional[str] = Field(
        None,
        description="员工个人二维码（扫描可添加为外部联系人），仅在用户同意snsapi_privateinfo授权时返回",
    )


class GetUserInfo3rdResponse(StatusResponse):
    """获取访问用户身份的返回字段.

    Attributes:
        corp_id: 用户所属企业的corpid，协议字段 corpid。
        user_id: 成员标识，协议字段 userid。
        user_ticket: 成员票据，最大为512字节。
        expires_in: user_ticket的有效时间（秒），随user_ticket一起返回。
        open_user_id: 全局唯一，协议字段 open_userid。
        user_doc_ticket: 搜索票据，可在数据专区用于召回文档片段。
        open_id: 非企业成员在本服务商的标识，协议字段 openid。
    """

    corp_id: Optional[str] = Field(
        None, alias="corpid", description="用户所属企业的corpid"
    )
    user_id: Optional[str] = Field(
        None,
        alias="userid",
        description="用户在企业内的UserID，如果该企业与第三方应用没有授权关系时，返回密文UserId，有授权关系时，按照升级后的ID策略返回明文或密文",
    )
    user_ticket: Optional[str] = Field(None, description="成员票据，最大为512字节")
    expires_in: Optional[StrictInt] = Field(
        None, description="user_ticket的有效时间（秒），随user_ticket一起返回"
    )
    open_user_id: Optional[str] = Field(
        None, alias="open_userid", description="全局唯一"
    )
    user_doc_ticket: Optional[str] = Field(
        None, description="搜索票据，可在数据专区用于召回文档片段"
    )
    open_id: Optional[str] = Field(
        None, alias="openid", description="非企业成员在本服务商的标识"
    )


class SessionInfo(RequestFields, total=False):
    """第三方应用授权配置.

    Attributes:
        appid: 授权的应用标识列表。
        auth_type: 授权类型。
    """

    appid: list[int]
    auth_type: int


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

    result: Optional[list[JSONObject]] = Field(None, description="result")


class GetAuthInfoResponse(StatusResponse):
    """查询授权企业的应用授权信息的返回字段.

    Attributes:
        dealer_corp_info: 代理服务商企业信息。
        auth_corp_info: 授权方企业信息。
        auth_info: 授权信息。
    """

    dealer_corp_info: Optional[JSONObject] = Field(
        None, description="代理服务商企业信息"
    )
    auth_corp_info: Optional[JSONObject] = Field(None, description="授权方企业信息")
    auth_info: Optional[JSONObject] = Field(None, description="授权信息")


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

    qr_code_url: Optional[str] = Field(
        None,
        alias="qrcode_url",
        description="可用来生成二维码的授权url，需要开发者自行生成为二维码",
    )
    expires_in: Optional[StrictInt] = Field(None, description="有效期（秒）")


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

    access_token: Optional[str] = Field(
        None, description="授权方（企业）access_token,最长为512字节"
    )
    expires_in: Optional[StrictInt] = Field(
        None, description="授权方（企业）access_token超时时间（秒）"
    )
    permanent_code: Optional[str] = Field(
        None, description="企业微信永久授权码,最长为512字节"
    )
    dealer_corp_info: Optional[JSONObject] = Field(
        None, description="代理服务商企业信息"
    )
    auth_corp_info: Optional[JSONObject] = Field(None, description="授权方企业信息")
    auth_info: Optional[JSONObject] = Field(None, description="授权信息")
    auth_user_info: Optional[JSONObject] = Field(
        None, description="授权管理员的信息，可能不返回"
    )
    register_code_info: Optional[JSONObject] = Field(
        None, description="推广二维码安装相关信息，扫推广二维码安装时返回"
    )
    state: Optional[str] = Field(
        None, description="安装应用时，扫码或者授权链接中带的state值"
    )


class GetPreAuthCodeResponse(StatusResponse):
    """获取预授权码的返回字段.

    Attributes:
        pre_auth_code: 预授权码,最长为512字节。
        expires_in: 有效期（秒）。
    """

    pre_auth_code: Optional[str] = Field(None, description="预授权码,最长为512字节")
    expires_in: Optional[StrictInt] = Field(None, description="有效期（秒）")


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


class GetAuthInfoV2Response(StatusResponse):
    """查询授权企业的应用授权信息的返回字段.

    Attributes:
        dealer_corp_info: 代理服务商企业信息。
        auth_corp_info: 授权方企业信息。
        auth_info: 授权信息。
    """

    dealer_corp_info: Optional[JSONObject] = Field(
        None, description="代理服务商企业信息"
    )
    auth_corp_info: Optional[JSONObject] = Field(None, description="授权方企业信息")
    auth_info: Optional[JSONObject] = Field(None, description="授权信息")


class GetPermanentCodeV2Response(StatusResponse):
    """用临时授权码换取企业永久授权码及授权信息的返回字段.

    Attributes:
        permanent_code: 企业微信永久授权码,最长为512字节。
        auth_corp_info: 授权方企业信息。
        auth_user_info: 授权管理员的信息，可能不返回。
        register_code_info: 推广二维码安装相关信息，扫推广二维码安装时返回。
        state: 安装应用时，扫码或者授权链接中带的state值。
    """

    permanent_code: Optional[str] = Field(
        None, description="企业微信永久授权码,最长为512字节"
    )
    auth_corp_info: Optional[JSONObject] = Field(None, description="授权方企业信息")
    auth_user_info: Optional[JSONObject] = Field(
        None, description="授权管理员的信息，可能不返回"
    )
    register_code_info: Optional[JSONObject] = Field(
        None, description="推广二维码安装相关信息，扫推广二维码安装时返回"
    )
    state: Optional[str] = Field(
        None, description="安装应用时，扫码或者授权链接中带的state值"
    )
