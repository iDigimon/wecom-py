"""企业微信 service.batch 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONValue, StatusResponse


class GetResultResponse(StatusResponse):
    """获取异步任务结果的返回字段.

    Attributes:
        status: 任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成。
        type: 操作类型，字节串，目前有：contact_id_translate。
        result: 详细的处理结果。
    """

    status: JSONValue = Field(
        None,
        description="任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成",
    )
    type: JSONValue = Field(
        None, description="操作类型，字节串，目前有：contact_id_translate"
    )
    result: JSONValue = Field(None, description="详细的处理结果")


class UserIdToOpenUserIdBody(TypedDict, total=False):
    """批量将成员 userid 转为服务商的 open_userid的 JSON 业务字段.

    Attributes:
        open_user_id_list: 该服务商主体下的密文userid，协议字段 open_userid_list，必填。
        source_bot_id: 企业智能机器人ID，协议字段 source_botid，必填。
    """

    open_user_id_list: Required[
        Annotated[list[str], Field(alias="open_userid_list", max_length=1000)]
    ]
    source_bot_id: Required[Annotated[str, Field(alias="source_botid")]]


class UserIdToOpenUserIdResponse(StatusResponse):
    """批量将成员 userid 转为服务商的 open_userid的返回字段.

    Attributes:
        items: ID转换结果。
        open_corp_id: 智能机器人所在企业ID，协议字段 open_corpid。
        invalid_open_user_id_list: 无法转换的open_userid列表，协议字段 invalid_open_userid_list。
    """

    items: JSONValue = Field(None, description="ID转换结果")
    open_corp_id: JSONValue = Field(
        None, alias="open_corpid", description="智能机器人所在企业ID"
    )
    invalid_open_user_id_list: JSONValue = Field(
        None, alias="invalid_open_userid_list", description="无法转换的open_userid列表"
    )
