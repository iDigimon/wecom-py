"""企业微信 we_doc.smart_sheet.group_chat 数据模型."""

from typing import Annotated, Optional

from pydantic import Field, StrictBool
from typing_extensions import Required, TypedDict

from ....core.models import StatusResponse as StatusResponse


class GetBody(TypedDict, total=False):
    """获取群聊会话的 JSON 业务字段.

    Attributes:
        doc_id: 智能表格ID。需为当前应用创建的智能表格，协议字段 docid，必填。
        chat_id: 群聊ID，需为智能表自动规则创建群聊ID，必填。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    chat_id: Required[str]


class GetResponse(StatusResponse):
    """获取群聊会话的返回字段.

    Attributes:
        name: 群聊名称。
        owner: 群主。
        user_list: 群成员列表，仅返回当前企业成员列表。
    """

    name: Optional[str] = Field(None, description="群聊名称")
    owner: Optional[str] = Field(None, description="群主")
    user_list: Optional[list[str]] = Field(
        None, description="群成员列表，仅返回当前企业成员列表"
    )


class ListBody(TypedDict, total=False):
    """获取群聊列表的 JSON 业务字段.

    Attributes:
        doc_id: 智能表格ID。需为当前应用创建的智能表格，协议字段 docid，必填。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
        limit: 每页记录数。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    cursor: str
    limit: Annotated[int, Field(le=200)]


class ListResponse(StatusResponse):
    """获取群聊列表的返回字段.

    Attributes:
        has_more: 是否还有更多数据未获取。
        next_cursor: 下一次请求的cursor值。
        chat_id_list: 符合条件的群聊chatid列表。
    """

    has_more: Optional[StrictBool] = Field(None, description="是否还有更多数据未获取")
    next_cursor: Optional[str] = Field(None, description="下一次请求的cursor值")
    chat_id_list: Optional[list[str]] = Field(
        None, description="符合条件的群聊chatid列表"
    )


class UpdateBody(TypedDict, total=False):
    """修改群聊会话的 JSON 业务字段.

    Attributes:
        doc_id: 智能表格ID。需为当前应用创建的智能表格，协议字段 docid，必填。
        chat_id: 群聊ID，需为对应智能表自动规则创建群聊的ID，必填。
        owner: 新群主的id。若不需更新，请忽略此参数。del_user_list包含群主时本字段必填。
        add_user_list: 添加成员的id列表，一次最多传入500人。
        del_user_list: 踢出成员的id列表，一次最多传入500人。
    """

    doc_id: Required[Annotated[str, Field(alias="docid")]]
    chat_id: Required[str]
    owner: str
    add_user_list: Annotated[list[str], Field(max_length=500)]
    del_user_list: Annotated[list[str], Field(max_length=500)]
