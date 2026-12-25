"""个人聊天窗口的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import RequestFields, StatusResponse


class SingleChat(RequestFields, total=False):
    """单聊目标.

    Attributes:
        userid: 必填。要进入会话的成员 UserID。
    """

    userid: Required[str]


class GetLaunchCodeBody(TypedDict, total=False):
    """打开个人聊天窗口schema的 JSON 业务字段.

    Attributes:
        operator_user_id: 当前操作者的userid，协议字段 operator_userid，必填。
        single_chat: 参数数据结构体，必填。
    """

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    single_chat: Required[SingleChat]


class GetLaunchCodeResponse(StatusResponse):
    """打开个人聊天窗口schema的返回字段.

    Attributes:
        launch_code: 唤起页面的code，5分钟内有效，只能消费一次。
    """

    launch_code: Optional[str] = Field(
        None, description="唤起页面的code，5分钟内有效，只能消费一次"
    )
