"""企业微信标识转换与升级的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ..core.models import (
    BaseResponse,
    BinaryFlag,
    IntOption,
    JSONObject,
    StatusResponse,
)


class ExternalUserIdMapping(BaseResponse):
    """客户或客户群成员的标识转换结果.

    Attributes:
        external_user_id: 原外部联系人标识，协议字段 external_userid。
        new_external_user_id: 新标识，协议字段 new_external_userid。
    """

    external_user_id: str = Field(alias="external_userid")
    new_external_user_id: str = Field(alias="new_external_userid")


class ExternalUserIdToPendingIdBody(TypedDict, total=False):
    """external_userid查询pending_id的 JSON 业务字段.

    Attributes:
        chat_id: 群id，如果有传入该参数，则只检查群主是否在可见范围，同时会忽略在该群以外的external_userid。如果不传入该参数，则只检查客户跟进人是否在可见范围内。
        external_user_id: 该授权企业的外部联系人ID，协议字段 external_userid，必填。
    """

    chat_id: str
    external_user_id: Required[Annotated[list[str], Field(alias="external_userid")]]


class PendingIdMapping(BaseResponse):
    """客户标识对应的临时标识.

    Attributes:
        external_user_id: 该企业的外部联系人ID，协议字段 external_userid。
        pending_id: 该微信账号还未成为企业客户时，unionid_to_external_userid接口返回的临时外部联系人ID。
    """

    external_user_id: Optional[str] = Field(
        None, alias="external_userid", description="该企业的外部联系人ID"
    )
    pending_id: Optional[str] = Field(
        None,
        description="该微信账号还未成为企业客户时，unionid_to_external_userid接口返回的临时外部联系人ID",
    )


class ExternalUserIdToPendingIdResponse(StatusResponse):
    """external_userid查询pending_id的返回字段.

    Attributes:
        result: 逐个客户的标识转换结果。
    """

    result: Optional[list[PendingIdMapping]] = Field(
        None, description="逐个客户的标识转换结果"
    )


class ApplyToUpgradeChatIdBody(TypedDict, total=False):
    """申请群ID的升级的 JSON 业务字段.

    Attributes:
        upgrade_time: 完成升级的时间戳。不得设置早于当前时间或7天之后的时间，必填。
    """

    upgrade_time: Required[int]


class ChatIdBody(TypedDict, total=False):
    """客户群 ID 转换的 JSON 业务字段.

    Attributes:
        chat_id_list: 需要转换的群ID列表，最多输入100个，必填。
    """

    chat_id_list: Required[Annotated[list[str], Field(max_length=100)]]


class ChatIdResponse(StatusResponse):
    """客户群 ID 转换的返回字段.

    Attributes:
        items: 转换结果。
        invalid_chat_id_list: 无法转换的群ID，包含不合法的群ID以及群主不在应用可见范围内的群ID。
    """

    items: Optional[list[JSONObject]] = Field(None, description="转换结果")
    invalid_chat_id_list: Optional[list[str]] = Field(
        None,
        description="无法转换的群ID，包含不合法的群ID以及群主不在应用可见范围内的群ID",
    )


class ConvertTmpExternalUserIdBody(TypedDict, total=False):
    """tmp_external_userid的转换的 JSON 业务字段.

    Attributes:
        business_type: 业务类型。1-会议 2-收集表 3-智能表，必填。
        user_type: 转换的目标用户类型。1-客户 2-企业互联 3-上下游 4-互联企业（圈子），必填。
        tmp_external_user_id_list: 外部用户临时id，最多不超过100个，协议字段 tmp_external_userid_list，必填。
    """

    business_type: Required[IntOption[Literal[1, 2, 3]]]
    user_type: Required[IntOption[Literal[1, 2, 3, 4]]]
    tmp_external_user_id_list: Required[
        Annotated[list[str], Field(alias="tmp_external_userid_list", max_length=100)]
    ]


class ConvertTmpExternalUserIdResponse(StatusResponse):
    """tmp_external_userid的转换的返回字段.

    Attributes:
        results: 转换成功的结果列表。
        invalid_tmp_external_user_id_list: 无法转换的tmp_external_userid，协议字段 invalid_tmp_external_userid_list。
    """

    results: Optional[list[JSONObject]] = Field(None, description="转换成功的结果列表")
    invalid_tmp_external_user_id_list: Optional[list[str]] = Field(
        None,
        alias="invalid_tmp_external_userid_list",
        description="无法转换的tmp_external_userid",
    )


class ExternalTagIdBody(TypedDict, total=False):
    """客户标签ID的转换的 JSON 业务字段.

    Attributes:
        external_tag_id_list: 企业主体下的客户标签ID或标签组ID列表，最多不超过1000个，协议字段 external_tagid_list，必填。
    """

    external_tag_id_list: Required[
        Annotated[list[str], Field(alias="external_tagid_list", max_length=1000)]
    ]


class TagIdMapping(BaseResponse):
    """客户标签或标签组的新旧标识.

    Attributes:
        external_tag_id: 企业侧客户标签标识，协议字段 external_tagid。
        open_external_tag_id: 开放标识体系下的客户标签标识，协议字段 open_external_tagid。
    """

    external_tag_id: Optional[str] = Field(
        None, alias="external_tagid", description="external_tagid"
    )
    open_external_tag_id: Optional[str] = Field(
        None, alias="open_external_tagid", description="open_external_tagid"
    )


class ExternalTagIdResponse(StatusResponse):
    """客户标签ID的转换的返回字段.

    Attributes:
        items: 客户标签及标签组的转换结果。
        invalid_external_tag_id_list: 无法转换的标签标识列表，协议字段 invalid_external_tagid_list。
    """

    items: Optional[list[TagIdMapping]] = Field(
        None, description="客户标签及标签组的转换结果"
    )
    invalid_external_tag_id_list: Optional[list[str]] = Field(
        None, alias="invalid_external_tagid_list", description="无法转换的标签标识列表"
    )


class OpenKfIdBody(TypedDict, total=False):
    """微信客服ID的转换的 JSON 业务字段.

    Attributes:
        open_kf_id_list: 微信客服ID列表，最多不超过1000个，协议字段 open_kfid_list，必填。
    """

    open_kf_id_list: Required[
        Annotated[list[str], Field(alias="open_kfid_list", max_length=1000)]
    ]


class CustomerServiceIdMapping(BaseResponse):
    """客服账号的新旧标识.

    Attributes:
        open_kf_id: 客服账号标识，协议字段 open_kfid。
        new_open_kf_id: 转换后的客服账号标识，协议字段 new_open_kfid。
    """

    open_kf_id: Optional[str] = Field(None, alias="open_kfid", description="open_kfid")
    new_open_kf_id: Optional[str] = Field(
        None, alias="new_open_kfid", description="new_open_kfid"
    )


class OpenKfIdResponse(StatusResponse):
    """微信客服ID的转换的返回字段.

    Attributes:
        items: 客服账号标识的转换结果。
        invalid_open_kf_id_list: 无法转换的客服账号列表，协议字段 invalid_open_kfid_list。
    """

    items: Optional[list[CustomerServiceIdMapping]] = Field(
        None, description="客服账号标识的转换结果"
    )
    invalid_open_kf_id_list: Optional[list[str]] = Field(
        None, alias="invalid_open_kfid_list", description="无法转换的客服账号列表"
    )


class UnionIdToExternalUserIdBody(TypedDict, total=False):
    """unionid转换为第三方external_userid的 JSON 业务字段.

    Attributes:
        union_id: 微信客户的unionid，协议字段 unionid，必填。
        open_id: 微信客户的openid，协议字段 openid，必填。
        subject_type: 小程序或公众号的主体类型：0表示主体名称是企业的 (默认)，1表示主体名称是服务商的。
        mass_call_ticket: 批量调用的临时票据。
    """

    union_id: Required[Annotated[str, Field(alias="unionid")]]
    open_id: Required[Annotated[str, Field(alias="openid")]]
    subject_type: BinaryFlag
    mass_call_ticket: str


class UnionIdToExternalUserIdResponse(StatusResponse):
    """unionid转换为第三方external_userid的返回字段.

    Attributes:
        external_user_id: 客户标识，协议字段 external_userid。
        pending_id: 待转换的客户标识。
    """

    external_user_id: Optional[str] = Field(
        None, alias="external_userid", description="客户标识"
    )
    pending_id: Optional[str] = Field(None, description="待转换的客户标识")
