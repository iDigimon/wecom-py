"""服务商通讯录与标识转换的数据模型."""

from typing import Annotated, Any, Literal, Mapping, Optional

from pydantic import Field, StrictBool, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    IntOption,
    JSONObject,
    RequestFields,
    StatusResponse,
)


class GetResultResponse(StatusResponse):
    """获取异步任务结果的返回字段.

    Attributes:
        status: 任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成。
        type: 操作类型，字节串，目前有：contact_id_translate。
        result: 详细的处理结果。
    """

    status: Optional[StrictInt] = Field(
        None,
        description="任务状态，整型，1表示任务开始，2表示任务进行中，3表示任务已完成",
    )
    type: Optional[str] = Field(
        None, description="操作类型，字节串，目前有：contact_id_translate"
    )
    result: Optional[JSONObject] = Field(None, description="详细的处理结果")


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

    items: Optional[list[JSONObject]] = Field(None, description="ID转换结果")
    open_corp_id: Optional[str] = Field(
        None, alias="open_corpid", description="智能机器人所在企业ID"
    )
    invalid_open_user_id_list: Optional[list[str]] = Field(
        None, alias="invalid_open_userid_list", description="无法转换的open_userid列表"
    )


class ContactQuery(RequestFields, total=False):
    """批量通讯录搜索中的一个查询.

    Attributes:
        query_word: 搜索关键字。
        query_type: 搜索类型。
        query_range: 范围。
        limit: 最大返回条数。
        full_match_field: 完全匹配的字段。
        cursor: 上页返回的游标。
    """

    query_word: str
    query_type: int
    query_range: int
    limit: int
    full_match_field: int
    cursor: str


class ContactSort(RequestFields, total=False):
    """通讯录排序项.

    Attributes:
        sort_field: 排序字段。
        sort_type: 排序方向。
    """

    sort_field: int
    sort_type: int


class BatchSearchBody(TypedDict, total=False):
    """通讯录批量搜索的 JSON 业务字段.

    Attributes:
        auth_corp_id: 查询的企业corpid，协议字段 auth_corpid，必填。
        agent_id: 企业应用标识，协议字段 agentid。
        query_request_list: 搜索请求列表,每次搜索列表数量不超过50，必填。
    """

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    agent_id: Annotated[int, Field(alias="agentid")]
    query_request_list: Required[list[ContactQuery]]


class BatchSearchResponse(StatusResponse):
    """通讯录批量搜索的返回字段.

    Attributes:
        query_result_list: 搜索结果列表。
    """

    query_result_list: Optional[list[JSONObject]] = Field(
        None, description="搜索结果列表"
    )


class IdTranslateBody(TypedDict, total=False):
    """异步通讯录id转译的 JSON 业务字段.

    Attributes:
        auth_corp_id: 授权企业corpid，协议字段 auth_corpid，必填。
        media_id_list: 需要转译的文件的media_id列表，只支持后缀名为xls/xlsx、doc/docx、csv、txt的文件。csv/txt 必须为 UTF-8 编码，不超过20个文件，必填。
        output_file_name: 转换结果文件名。
        output_file_format: 转换结果文件格式。
    """

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    media_id_list: Required[Annotated[list[str], Field(max_length=20)]]
    output_file_name: str
    output_file_format: str


class IdTranslateResponse(StatusResponse):
    """异步通讯录id转译的返回字段.

    Attributes:
        job_id: 异步任务id，最大长度为64字节，协议字段 jobid。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节"
    )


class SearchBody(TypedDict, total=False):
    """通讯录单个搜索的 JSON 业务字段.

    Attributes:
        auth_corp_id: 查询的企业corpid，协议字段 auth_corpid，必填。
        query_word: 搜索关键词。当查询用户时应为用户名称、名称拼音或者英文名；当查询部门时应为部门名称或者部门名称拼音。最长64个utf8字，必填。
        query_type: 查询类型 1：查询用户，返回用户userid列表 2：查询部门，返回部门id列表。 不填该字段或者填0代表同时查询部门跟用户。
        query_range: 查询范围，仅查询类型包含用户时有效。 0：只查询在职用户 1：同时查询在职和离职用户（离职用户仅当离职前有激活企业微信才可以被搜到）。
        agent_id: 企业应用标识，协议字段 agentid。
        limit: 查询返回的最大数量，默认为50，最多为200，查询返回的数量可能小于limit指定的值。limit会分别控制在职数据和离职数据的数量。
        full_match_field: 精确匹配的字段，1 匹配用户名称或部门名称，2 匹配用户英文名。省略时模糊匹配。
        cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
    """

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    query_word: Required[str]
    query_type: IntOption[Literal[0, 1, 2]]
    query_range: BinaryFlag
    agent_id: Annotated[int, Field(alias="agentid")]
    limit: Annotated[int, Field(le=200)]
    full_match_field: IntOption[Literal[1, 2]]
    cursor: str


class SearchResponse(StatusResponse):
    """通讯录单个搜索的返回字段.

    Attributes:
        query_result: 查询结果。
        is_last: 根据该字段判断是否是最后一页，若为false，开发者需要使用limit+cursor继续调用。
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空。
    """

    query_result: Optional[JSONObject] = Field(None, description="查询结果")
    is_last: Optional[StrictBool] = Field(
        None,
        description="根据该字段判断是否是最后一页，若为false，开发者需要使用limit+cursor继续调用",
    )
    next_cursor: Optional[str] = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )


class SortBody(TypedDict, total=False):
    """通讯录userid排序的 JSON 业务字段.

    Attributes:
        auth_corp_id: 查询的企业corpid，协议字段 auth_corpid，必填。
        user_id_list: 要排序的userid列表，最多支持1000个，协议字段 useridlist，必填。
        sort_options: 排序选项列表。如果指定多个，将根据优先级排序。如示例参数，先根据姓名拼音降序排列，如果姓名拼音相同，再根据别名升序排列。
    """

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    user_id_list: Required[
        Annotated[list[str], Field(alias="useridlist", max_length=1000)]
    ]
    sort_options: list[ContactSort]


class SortResponse(StatusResponse):
    """通讯录userid排序的返回字段.

    Attributes:
        user_id_list: 排序后的userid列表，协议字段 useridlist。
    """

    user_id_list: Optional[list[str]] = Field(
        None, alias="useridlist", description="排序后的userid列表"
    )


def _check_output_file(body: Mapping[str, Any]) -> None:
    """检查多文件转译请求的输出文件名.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    if len(body["media_id_list"]) > 1 and not body.get("output_file_name"):
        raise ValueError("Multiple files require output_file_name")


class CorpIdToOpenCorpIdBody(TypedDict, total=False):
    """corpid转换的 JSON 业务字段.

    Attributes:
        corp_id: 待获取的企业ID，协议字段 corpid，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]


class CorpIdToOpenCorpIdResponse(StatusResponse):
    """corpid转换的返回字段.

    Attributes:
        open_corp_id: 转换后的加密企业标识，协议字段 open_corpid。
    """

    open_corp_id: Optional[str] = Field(
        None, alias="open_corpid", description="转换后的加密企业标识"
    )


class FinishOpenIdMigrationBody(TypedDict, total=False):
    """代开发应用设置迁移完成的 JSON 业务字段.

    Attributes:
        corp_id: 待获取的企业ID，协议字段 corpid，必填。
        agent_id: 企业应用标识，协议字段 agentid。
        open_id_type: id类型：1-userid与corpid; 3-external_userid及external_tagid，协议字段 openid_type，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
    agent_id: Annotated[int, Field(alias="agentid")]
    open_id_type: Required[Annotated[list[int], Field(alias="openid_type")]]
