"""企业微信 cgi_bin 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import AccessTokenResponse as AccessTokenResponse
from ..core.models import JSONValue, RequestFields, StatusResponse


class SingleChat(RequestFields, total=False):
    """单聊目标.

    Attributes:
        userid: 必填。要进入会话的成员 UserID。
    """

    userid: Required[str]


class GetApiDomainIpResponse(StatusResponse):
    """获取企业微信接口IP段的返回字段.

    Attributes:
        ip_list: 企业微信服务器IP段。
    """

    ip_list: JSONValue = Field(None, description="企业微信服务器IP段")


class GetJsApiTicketResponse(StatusResponse):
    """获取企业的 JS-SDK 签名票据的返回字段.

    Attributes:
        ticket: 生成签名所需的 jsapi_ticket，最长为512字节。
        expires_in: 凭证的有效时间（秒）。
    """

    ticket: JSONValue = Field(
        None, description="生成签名所需的 jsapi_ticket，最长为512字节"
    )
    expires_in: JSONValue = Field(None, description="凭证的有效时间（秒）")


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

    launch_code: JSONValue = Field(
        None, description="唤起页面的code，5分钟内有效，只能消费一次"
    )


class GetCallbackIpResponse(StatusResponse):
    """获取企业微信回调服务器的 IP 段的返回字段.

    Attributes:
        ip_list: 企业微信服务器IP段。
    """

    ip_list: JSONValue = Field(None, description="企业微信服务器IP段")
