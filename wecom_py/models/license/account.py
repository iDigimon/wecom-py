"""接口许可账号与激活码的数据模型."""

from typing import Annotated, Literal, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
)


class AccountActivation(RequestFields, total=False):
    """成员账号激活信息.

    Attributes:
        active_code: 必填。账号激活码。
        userid: 必填。待激活成员的 UserID。
    """

    active_code: Required[str]
    userid: Required[str]


class SharedCode(RequestFields, total=False):
    """共享激活码.

    Attributes:
        active_code: 必填。要共享的账号激活码。
    """

    active_code: Required[str]


class LicenseTransfer(RequestFields, total=False):
    """账号许可转移关系.

    Attributes:
        handover_userid: 必填。原持有成员的 UserID。
        takeover_userid: 必填。接收成员的 UserID。
    """

    handover_userid: Required[str]
    takeover_userid: Required[str]


class ActiveAccountBody(TypedDict, total=False):
    """激活账号的 JSON 业务字段.

    Attributes:
        active_code: 账号激活码，必填。
        corp_id: 激活码所属企业corpid，协议字段 corpid，必填。
        user_id: 成员标识，协议字段 userid，必填。
    """

    active_code: Required[str]
    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class ActiveAccountByTypeBody(TypedDict, total=False):
    """指定账号类型激活的 JSON 业务字段.

    Attributes:
        type: 账号类型。1：基础账号 2：互通账号，必填。
        corp_id: 激活码所属企业corpid，协议字段 corpid，必填。
        user_id: 成员标识，协议字段 userid，必填。
    """

    type: Required[IntOption[Literal[1, 2]]]
    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class BatchActiveAccountBody(TypedDict, total=False):
    """批量激活账号的 JSON 业务字段.

    Attributes:
        corp_id: 激活码所属企业corpid，协议字段 corpid，必填。
        active_list: 需要激活的账号列表，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    active_list: Required[list[AccountActivation]]


class BatchActiveAccountResponse(StatusResponse):
    """批量激活账号的返回字段.

    Attributes:
        active_result: 激活结果列表。
    """

    active_result: Optional[list[JSONObject]] = Field(None, description="激活结果列表")


class BatchGetActiveInfoByCodeBody(TypedDict, total=False):
    """批量获取激活码详情的 JSON 业务字段.

    Attributes:
        corp_id: 要查询的企业的corpid，协议字段 corpid，必填。
        active_code_list: 激活码列表，最多不超过1000个，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    active_code_list: Required[Annotated[list[str], Field(max_length=1000)]]


class BatchGetActiveInfoByCodeResponse(StatusResponse):
    """批量获取激活码详情的返回字段.

    Attributes:
        active_info_list: 账号码信息列表。
        invalid_active_code_list: 无效的激活码列表。
    """

    active_info_list: Optional[list[JSONObject]] = Field(
        None, description="账号码信息列表"
    )
    invalid_active_code_list: Optional[list[str]] = Field(
        None, description="无效的激活码列表"
    )


class BatchShareActiveCodeBody(TypedDict, total=False):
    """分配激活码给下游/下级企业的 JSON 业务字段.

    Attributes:
        from_corp_id: 上游/上级企业corpid，协议字段 from_corpid，必填。
        to_corp_id: 下游/下级企业corpid，协议字段 to_corpid，必填。
        share_list: 分配的接口许可列表。每次分配激活码不可超过1000个，且每次分配给下游/下级企业的激活码数不可超过上下游/企业互联通讯录中该下游企业人数的2倍，必填。
        corp_link_type: 分配场景，0 表示上下游，1 表示企业互联，默认 0。
    """

    from_corp_id: Required[Annotated[str, Field(alias="from_corpid")]]
    to_corp_id: Required[Annotated[str, Field(alias="to_corpid")]]
    share_list: Required[list[SharedCode]]
    corp_link_type: BinaryFlag


class BatchShareActiveCodeResponse(StatusResponse):
    """分配激活码给下游/下级企业的返回字段.

    Attributes:
        share_result: 分配结果，仅分配失败的会返回。
    """

    share_result: Optional[list[JSONObject]] = Field(
        None, description="分配结果，仅分配失败的会返回"
    )


class BatchTransferLicenseBody(TypedDict, total=False):
    """账号继承的 JSON 业务字段.

    Attributes:
        corp_id: 待绑定激活的成员所属企业corpid，协议字段 corpid，必填。
        transfer_list: 继承信息列表，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    transfer_list: Required[list[LicenseTransfer]]


class BatchTransferLicenseResponse(StatusResponse):
    """账号继承的返回字段.

    Attributes:
        transfer_result: 各项许可转移结果。
    """

    transfer_result: Optional[list[JSONObject]] = Field(
        None, description="transfer_result"
    )


class GetActiveInfoByCodeBody(TypedDict, total=False):
    """获取激活码详情的 JSON 业务字段.

    Attributes:
        corp_id: 要查询的企业的corpid，协议字段 corpid，必填。
        active_code: 激活码，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    active_code: Required[str]


class GetActiveInfoByCodeResponse(StatusResponse):
    """获取激活码详情的返回字段.

    Attributes:
        active_info: 账号码信息。
    """

    active_info: Optional[JSONObject] = Field(None, description="账号码信息")


class GetActiveInfoByUserBody(TypedDict, total=False):
    """获取成员的激活详情的 JSON 业务字段.

    Attributes:
        corp_id: 企业corpid，协议字段 corpid，必填。
        user_id: 成员标识，协议字段 userid，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    user_id: Required[Annotated[str, Field(alias="userid")]]


class GetActiveInfoByUserResponse(StatusResponse):
    """获取成员的激活详情的返回字段.

    Attributes:
        active_status: 账号激活状态。
        active_info_list: 账号列表，同一个userid同类账号最多只能有一个。
    """

    active_status: Optional[StrictInt] = Field(None, description="账号激活状态")
    active_info_list: Optional[list[JSONObject]] = Field(
        None, description="账号列表，同一个userid同类账号最多只能有一个"
    )


class ListActivedAccountBody(TypedDict, total=False):
    """获取企业的账号列表的 JSON 业务字段.

    Attributes:
        corp_id: 企业corpid。若为上下游场景，为上游企业corpid，协议字段 corpid，必填。
        limit: 返回的最大记录数，整型，最大值1000，默认值500。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    limit: Annotated[int, Field(le=1000)]
    cursor: str


class ListActivedAccountResponse(StatusResponse):
    """获取企业的账号列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
        has_more: 是否结束。
        account_list: 已激活成员列表，已激活过期的也会返回。
    """

    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    has_more: Optional[StrictInt] = Field(None, description="是否结束")
    account_list: Optional[list[JSONObject]] = Field(
        None, description="已激活成员列表，已激活过期的也会返回"
    )
