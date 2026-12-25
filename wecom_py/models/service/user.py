"""服务商登录与用户身份的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse, max_utf8_bytes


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

    user_type: Optional[StrictInt] = Field(
        None,
        alias="usertype",
        description="登录用户的类型：1.创建者 2.内部系统管理员 3.外部系统管理员 4.分级管理员 5.成员",
    )
    user_info: Optional[JSONObject] = Field(None, description="登录用户的信息")
    corp_info: Optional[JSONObject] = Field(None, description="授权方企业信息")
    agent: Optional[list[JSONObject]] = Field(
        None,
        description="该管理员在该提供商中能使用的应用列表，当登录用户为管理员时返回",
    )
    auth_info: Optional[JSONObject] = Field(
        None, description="该管理员拥有的通讯录权限，当登录用户为管理员时返回"
    )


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

    corp_id: Optional[str] = Field(
        None, alias="CorpId", description="用户所属企业的corpid"
    )
    user_id: Optional[str] = Field(
        None, alias="UserId", description="用户在企业内的UserID"
    )
    device_id: Optional[str] = Field(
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
