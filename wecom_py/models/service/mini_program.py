"""企业微信 service.mini_program 数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import StatusResponse


class JsCodeToSessionResponse(StatusResponse):
    """用小程序临时登录码换取用户身份和会话密钥的返回字段.

    Attributes:
        corp_id: 用户所属企业的corpid，协议字段 corpid。
        user_id: 成员标识，协议字段 userid。
        session_key: 会话密钥。
        open_user_id: 全局唯一，协议字段 open_userid。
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
    open_user_id: Optional[str] = Field(
        None, alias="open_userid", description="全局唯一"
    )
