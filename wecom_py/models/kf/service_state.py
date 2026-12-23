"""企业微信 kf.service_state 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import StatusResponse


class GetBody(TypedDict, total=False):
    """获取会话状态的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        external_user_id: 微信客户的external_userid，协议字段 external_userid，必填。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]


class GetResponse(StatusResponse):
    """获取会话状态的返回字段.

    Attributes:
        service_state: 当前的会话状态，状态定义参考概述中的表格。
        servicer_user_id: 接待人员的userid，协议字段 servicer_userid。
    """

    service_state: Optional[int] = Field(
        None, description="当前的会话状态，状态定义参考概述中的表格"
    )
    servicer_user_id: Optional[str] = Field(
        None, alias="servicer_userid", description="接待人员的userid"
    )


class TransBody(TypedDict, total=False):
    """变更会话状态的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        external_user_id: 微信客户的external_userid，协议字段 external_userid，必填。
        service_state: 当前的会话状态，状态定义参考概述中的表格，必填。
        servicer_user_id: 接待人员的userid。第三方应用为密文userid，即open_userid。仅当state=3时有效，协议字段 servicer_userid。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    service_state: Required[int]
    servicer_user_id: Annotated[str, Field(alias="servicer_userid")]


class TransResponse(StatusResponse):
    """变更会话状态的返回字段.

    Attributes:
        msg_code: 用于发送响应事件消息的code，将会话初次变更为service_state为2和3时，返回回复语code，service_state为4时，返回结束语code。
    """

    msg_code: Optional[str] = Field(
        None,
        description="用于发送响应事件消息的code，将会话初次变更为service_state为2和3时，返回回复语code，service_state为4时，返回结束语code",
    )
