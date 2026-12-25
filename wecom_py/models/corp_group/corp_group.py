"""上下游企业通讯录与标识转换的数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import BaseResponse, JSONObject, RequestFields, StatusResponse


class ExternalUserIdToPendingIdBody(TypedDict, total=False):
    """external_userid查询pending_id的 JSON 业务字段.

    Attributes:
        chat_id: 群id，如果有传入该参数，则只检查群主是否在可见范围，同时会忽略在该群以外的external_userid。如果不传入该参数，则只检查客户跟进人是否在可见范围内。
        external_user_id: 上游或下游企业外部联系人id，最多同时查询100个，协议字段 external_userid，必填。
    """

    chat_id: str
    external_user_id: Required[Annotated[list[str], Field(alias="external_userid")]]


class ExternalUserIdToPendingIdResponse(StatusResponse):
    """external_userid查询pending_id的返回字段.

    Attributes:
        result: 转换结果。
    """

    result: Optional[list[JSONObject]] = Field(None, description="转换结果")


class ChainMember(RequestFields, total=False):
    """上下游联系人.

    Attributes:
        name: 姓名。
        identity_type: 身份类型。
        mobile: 手机号码。
        user_custom_id: 自定义成员编号。
    """

    name: str
    identity_type: int
    mobile: str
    user_custom_id: str


class ChainContact(RequestFields, total=False):
    """上下游企业和联系人.

    Attributes:
        corp_name: 企业名称。
        group_path: 分组路径。
        custom_id: 自定义企业编号。
        contact_info_list: 该企业的联系人。
    """

    corp_name: str
    group_path: str
    custom_id: str
    contact_info_list: list[ChainMember]


class GetCorpSharedChainListBody(TypedDict, total=False):
    """获取下级企业加入的上下游的 JSON 业务字段.

    Attributes:
        corp_id: 已加入企业id，协议字段 corpid。
    """

    corp_id: Annotated[str, Field(alias="corpid")]


class GetCorpSharedChainListResponse(StatusResponse):
    """获取下级企业加入的上下游的返回字段.

    Attributes:
        chains: 上下游列表。
    """

    chains: Optional[list[JSONObject]] = Field(None, description="上下游列表")


class GetResultResponse(StatusResponse):
    """获取异步任务结果的返回字段.

    Attributes:
        status: 任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成。
        result: 详细的处理结果。
    """

    status: Optional[StrictInt] = Field(
        None,
        description="任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成",
    )
    result: Optional[JSONObject] = Field(None, description="详细的处理结果")


class ImportChainContactBody(TypedDict, total=False):
    """批量导入上下游联系人的 JSON 业务字段.

    Attributes:
        chain_id: 上下游id。文件中的联系人将会被导入此上下游中，必填。
        contact_list: 上下游联系人列表。这些联系人将会被导入此上下游中，必填。
    """

    chain_id: Required[str]
    contact_list: Required[list[ChainContact]]


class ImportChainContactResponse(StatusResponse):
    """批量导入上下游联系人的返回字段.

    Attributes:
        job_id: 异步任务id，最大长度为64字节，协议字段 jobid。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节"
    )


class UnionIdToExternalUserIdBody(TypedDict, total=False):
    """将 unionid 转换为上下游已添加客户的 external_userid的 JSON 业务字段.

    Attributes:
        union_id: 微信客户的unionid，协议字段 unionid，必填。
        open_id: 微信客户的openid，协议字段 openid，必填。
        corp_id: 需要换取的企业corpid，不填则拉取所有企业，协议字段 corpid。
        mass_call_ticket: 数据初始化时使用的大批量调用票据，受获取和使用次数限制。
    """

    union_id: Required[Annotated[str, Field(alias="unionid")]]
    open_id: Required[Annotated[str, Field(alias="openid")]]
    corp_id: Annotated[str, Field(alias="corpid")]
    mass_call_ticket: str


class EnterpriseContact(BaseResponse):
    """上下游企业的外部联系人标识.

    Attributes:
        corp_id: 所属企业，协议字段 corpid。
        external_user_id: 该企业的客户标识，协议字段 external_userid。
    """

    corp_id: str = Field(alias="corpid")
    external_user_id: str = Field(alias="external_userid")


class UnionIdToExternalUserIdResponse(StatusResponse):
    """按企业返回同一微信用户对应的客户标识.

    Attributes:
        external_user_id_info: 客户标识列表，协议字段 external_userid_info。
    """

    external_user_id_info: Optional[list[EnterpriseContact]] = Field(
        None, alias="external_userid_info", description="按企业返回的客户标识列表"
    )


class UnionIdToPendingIdBody(TypedDict, total=False):
    """unionid查询pending_id的 JSON 业务字段.

    Attributes:
        union_id: 微信客户的unionid，协议字段 unionid，必填。
        open_id: 微信客户的openid，协议字段 openid，必填。
    """

    union_id: Required[Annotated[str, Field(alias="unionid")]]
    open_id: Required[Annotated[str, Field(alias="openid")]]


class UnionIdToPendingIdResponse(StatusResponse):
    """unionid查询pending_id的返回字段.

    Attributes:
        pending_id: unionid和openid对应的pending_id。
    """

    pending_id: Optional[str] = Field(
        None, description="unionid和openid对应的pending_id"
    )
