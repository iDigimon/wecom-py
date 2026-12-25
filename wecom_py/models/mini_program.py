"""企业微信 mini_program 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import StatusResponse


class JsCodeToSessionResponse(StatusResponse):
    """用小程序临时登录码换取用户身份和会话密钥的返回字段.

    Attributes:
        corp_id: 用户所属企业的corpid，协议字段 corpid。
        user_id: 成员标识，协议字段 userid。
        session_key: 会话密钥。
    """

    corp_id: Optional[str] = Field(
        None, alias="corpid", description="用户所属企业的corpid"
    )
    user_id: Optional[str] = Field(
        None,
        alias="userid",
        description="用户在企业内的UserID，对应管理端的账号，企业内唯一",
    )
    session_key: Optional[str] = Field(None, description="会话密钥")


class TransferSessionBody(TypedDict, total=False):
    """获取下级/下游企业小程序session的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填。
        session_key: 用 code2Session 获取的上级或上游企业会话密钥，最多 64 字节，必填。
    """

    user_id: Required[Annotated[str, Field(alias="userid")]]
    session_key: Required[str]


class TransferSessionResponse(StatusResponse):
    """获取下级/下游企业小程序session的返回字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        session_key: 属于下级/下游企业的会话密钥。
    """

    user_id: Optional[str] = Field(
        None, alias="userid", description="下级/下游企业用户的ID"
    )
    session_key: Optional[str] = Field(None, description="属于下级/下游企业的会话密钥")
