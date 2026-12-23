"""企业微信 service.auth 数据模型."""

from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, StatusResponse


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

    corp_id: JSONValue = Field(None, alias="corpid", description="用户所属企业的corpid")
    user_id: JSONValue = Field(None, alias="userid", description="成员UserID")
    name: JSONValue = Field(
        None,
        description="成员姓名，此字段从2019年12月30日起，对新创建第三方应用不再返回真实name，使用userid代替name返回，2020年6月30日起，对所有历史第三方应用不再返回，第三方页面需要通过通讯录展示组件来展示名字",
    )
    gender: JSONValue = Field(None, description="性别")
    avatar: JSONValue = Field(None, description="头像url")
    qr_code: JSONValue = Field(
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

    corp_id: JSONValue = Field(None, alias="corpid", description="用户所属企业的corpid")
    user_id: JSONValue = Field(
        None,
        alias="userid",
        description="用户在企业内的UserID，如果该企业与第三方应用没有授权关系时，返回密文UserId，有授权关系时，按照升级后的ID策略返回明文或密文",
    )
    user_ticket: JSONValue = Field(None, description="成员票据，最大为512字节")
    expires_in: JSONValue = Field(
        None, description="user_ticket的有效时间（秒），随user_ticket一起返回"
    )
    open_user_id: JSONValue = Field(None, alias="open_userid", description="全局唯一")
    user_doc_ticket: JSONValue = Field(
        None, description="搜索票据，可在数据专区用于召回文档片段"
    )
    open_id: Optional[str] = Field(
        None, alias="openid", description="非企业成员在本服务商的标识"
    )
