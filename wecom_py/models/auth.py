"""企业微信 auth 数据模型."""

from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import StatusResponse


class GetTfaInfoBody(TypedDict, total=False):
    """获取用户二次验证信息的 JSON 业务字段.

    Attributes:
        code: 用户进入二次验证页面时，企业微信颁发的code`每次成员授权带上的code将不一样，code只能使用一次，5分钟未被使用自动过期`，必填。
    """

    code: Required[str]


class GetTfaInfoResponse(StatusResponse):
    """获取用户二次验证信息的返回字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        tfa_code: 二次验证授权码，开发者可以调用通过二次验证接口，解锁企业微信终端。
    """

    user_id: Optional[str] = Field(None, alias="userid", description="成员UserID")
    tfa_code: Optional[str] = Field(
        None,
        description="二次验证授权码，开发者可以调用通过二次验证接口，解锁企业微信终端",
    )


class GetUserDetailBody(TypedDict, total=False):
    """获取访问用户敏感信息的 JSON 业务字段.

    Attributes:
        user_ticket: 成员票据，必填。
    """

    user_ticket: Required[str]


class GetUserDetailResponse(StatusResponse):
    """获取访问用户敏感信息的返回字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        gender: 性别。
        avatar: 头像url。
        qr_code: 员工个人二维码（扫描可添加为外部联系人），仅在用户同意snsapi_privateinfo授权时返回。
        mobile: 手机，仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取。
        email: 邮箱，仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取。
        biz_mail: 企业邮箱，仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取。
        address: 仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取。
    """

    user_id: Optional[str] = Field(None, alias="userid", description="成员UserID")
    gender: Optional[str] = Field(None, description="性别")
    avatar: Optional[str] = Field(None, description="头像url")
    qr_code: Optional[str] = Field(
        None,
        description="员工个人二维码（扫描可添加为外部联系人），仅在用户同意snsapi_privateinfo授权时返回",
    )
    mobile: Optional[str] = Field(
        None,
        description="手机，仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取",
    )
    email: Optional[str] = Field(
        None,
        description="邮箱，仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取",
    )
    biz_mail: Optional[str] = Field(
        None,
        description="企业邮箱，仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取",
    )
    address: Optional[str] = Field(
        None, description="仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取"
    )


class GetUserInfoResponse(StatusResponse):
    """获取访问用户身份的返回字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        user_ticket: 成员票据，最大为512字节，有效期为1800s。
        user_doc_ticket: 文档检索票据，可在数据专区用于召回文档片段，有效期30天。
        open_id: 非企业成员在本企业的标识，协议字段 openid。
        external_user_id: 外部联系人 ID，协议字段 external_userid。
        parent_user_id: 家校通讯录中的家长标识，协议字段 parent_userid。
    """

    user_id: Optional[str] = Field(None, alias="userid", description="成员UserID")
    user_ticket: Optional[str] = Field(
        None, description="成员票据，最大为512字节，有效期为1800s"
    )
    user_doc_ticket: Optional[str] = Field(
        None, description="文档检索票据，可在数据专区用于召回文档片段，有效期30天"
    )
    open_id: Optional[str] = Field(
        None, alias="openid", description="非企业成员在本企业的标识"
    )
    external_user_id: Optional[str] = Field(
        None, alias="external_userid", description="外部联系人 ID"
    )
    parent_user_id: Optional[str] = Field(
        None, alias="parent_userid", description="家校通讯录中的家长标识"
    )
