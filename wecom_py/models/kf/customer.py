"""企业微信 kf.customer 数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, IntOption, JSONObject, RequestFields
from ...core.models import StatusResponse as StatusResponse


class ServiceMember(RequestFields, total=False):
    """推荐的服务成员.

    Attributes:
        userid: 接待成员 UserID。
        wording: 推荐文案。
    """

    userid: str
    wording: str


class ServiceGroup(RequestFields, total=False):
    """推荐的客户群.

    Attributes:
        chat_id: 客户群标识。
        wording: 推荐文案。
    """

    chat_id: str
    wording: str


class BatchGetBody(TypedDict, total=False):
    """获取客户基础信息的 JSON 业务字段.

    Attributes:
        external_user_id_list: external_userid列表可填充个数：1 ~ 100。超过100个需分批调用，协议字段 external_userid_list，必填。
        need_enter_session_context: 是否需要返回客户48小时内最后一次进入会话的上下文信息。0-不返回 1-返回。默认不返回。
    """

    external_user_id_list: Required[
        Annotated[list[str], Field(alias="external_userid_list")]
    ]
    need_enter_session_context: BinaryFlag


class BatchGetResponse(StatusResponse):
    """获取客户基础信息的返回字段.

    Attributes:
        customer_list: 返回结果。
        invalid_external_user_id: 无法查询的外部联系人标识，协议字段 invalid_external_userid。
    """

    customer_list: Optional[list[JSONObject]] = Field(None, description="返回结果")
    invalid_external_user_id: Optional[list[str]] = Field(
        None, alias="invalid_external_userid", description="invalid_external_userid"
    )


class CancelUpgradeServiceBody(TypedDict, total=False):
    """为客户取消推荐的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        external_user_id: 微信客户的external_userid，协议字段 external_userid，必填。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]


class GetUpgradeServiceConfigResponse(StatusResponse):
    """获取配置的专员与客户群的返回字段.

    Attributes:
        member_range: 专员服务配置范围。
        group_chat_range: 客户群配置范围，协议字段 groupchat_range。
    """

    member_range: Optional[JSONObject] = Field(None, description="专员服务配置范围")
    group_chat_range: Optional[JSONObject] = Field(
        None, alias="groupchat_range", description="客户群配置范围"
    )


class UpgradeServiceBody(TypedDict, total=False):
    """为客户升级为专员或客户群服务的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        external_user_id: 微信客户的external_userid，协议字段 external_userid，必填。
        type: 表示是升级到专员服务还是客户群服务。1:专员服务。2:客户群服务，必填。
        member: 推荐的服务专员，type等于1时有效。
        group_chat: 推荐的客户群，type等于2时有效，协议字段 groupchat。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    external_user_id: Required[Annotated[str, Field(alias="external_userid")]]
    type: Required[IntOption[Literal[1, 2]]]
    member: ServiceMember
    group_chat: Annotated[ServiceGroup, Field(alias="groupchat")]
