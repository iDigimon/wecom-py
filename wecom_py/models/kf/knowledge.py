"""企业微信 kf.knowledge 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields
from ...core.models import StatusResponse as StatusResponse


class KnowledgeText(RequestFields, total=False):
    """知识库文本.

    Attributes:
        content: 必填。问题或回答的正文。
    """

    content: Required[str]


class Question(RequestFields, total=False):
    """知识库问法.

    Attributes:
        text: 必填。问题内容。
    """

    text: Required[KnowledgeText]


class QuestionList(RequestFields, total=False):
    """相似问法集合.

    Attributes:
        items: 其他表述相同意图的问题。
    """

    items: list[Question]


class AnswerMedia(RequestFields, total=False):
    """知识库图片素材.

    Attributes:
        media_id: 图片素材标识。
    """

    media_id: str


class AnswerAttachment(RequestFields, total=False):
    """知识库回答的附件.

    Attributes:
        msgtype: 附件类型。
        image: 图片内容。
    """

    msgtype: str
    image: AnswerMedia


class Answer(RequestFields, total=False):
    """知识库回答.

    Attributes:
        text: 回答正文。
        attachments: 回答附带的素材。
    """

    text: KnowledgeText
    attachments: list[AnswerAttachment]


class AddGroupBody(TypedDict, total=False):
    """添加分组的 JSON 业务字段.

    Attributes:
        name: 分组名。不超过12个字，必填。
    """

    name: Required[str]


class AddGroupResponse(StatusResponse):
    """添加分组的返回字段.

    Attributes:
        group_id: 知识库分组标识。
    """

    group_id: Optional[str] = Field(None, description="知识库分组标识")


class AddIntentBody(TypedDict, total=False):
    """添加问答的 JSON 业务字段.

    Attributes:
        group_id: 分组ID，必填。
        question: 主问题，必填。
        similar_questions: 相似问题。
        answers: 回答列表。目前仅支持1个，必填。
    """

    group_id: Required[str]
    question: Required[Question]
    similar_questions: QuestionList
    answers: Required[list[Answer]]


class AddIntentResponse(StatusResponse):
    """添加问答的返回字段.

    Attributes:
        intent_id: 问答ID。
    """

    intent_id: Optional[str] = Field(None, description="问答ID")


class DelGroupBody(TypedDict, total=False):
    """删除分组的 JSON 业务字段.

    Attributes:
        group_id: 分组ID，必填。
    """

    group_id: Required[str]


class DelIntentBody(TypedDict, total=False):
    """删除问答的 JSON 业务字段.

    Attributes:
        intent_id: 问答ID，必填。
    """

    intent_id: Required[str]


class ListGroupBody(TypedDict, total=False):
    """获取分组列表的 JSON 业务字段.

    Attributes:
        cursor: 上一次调用时返回的`next_cursor`，第一次拉取可以不填。
        limit: 每次拉取的数据量，默认值500，最大值为1000。
        group_id: 分组ID。
    """

    cursor: str
    limit: Annotated[int, Field(ge=0, le=1000)]
    group_id: str


class ListGroupResponse(StatusResponse):
    """获取分组列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录。
        group_list: 分组列表。
        has_more: 是否还有下一页，1 表示有，0 表示无。
    """

    next_cursor: Optional[str] = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    group_list: Optional[list[JSONObject]] = Field(None, description="分组列表")
    has_more: Optional[int] = Field(
        None, description="是否还有下一页，1 表示有，0 表示无"
    )


class ListIntentBody(TypedDict, total=False):
    """获取问答列表的 JSON 业务字段.

    Attributes:
        cursor: 上一次调用时返回的`next_cursor`，第一次拉取可以不填。
        limit: 每次拉取的数据量，默认值500，最大值为1000。
        group_id: 分组ID。
        intent_id: 问答ID。
    """

    cursor: str
    limit: Annotated[int, Field(ge=0, le=1000)]
    group_id: str
    intent_id: str


class ListIntentResponse(StatusResponse):
    """获取问答列表的返回字段.

    Attributes:
        next_cursor: 分页游标，再下次请求时填写以获取之后分页的记录。
        has_more: 是否还有更多数据。
        intent_list: 问答摘要列表。
    """

    next_cursor: Optional[str] = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    has_more: Optional[int] = Field(None, description="是否还有更多数据")
    intent_list: Optional[list[JSONObject]] = Field(None, description="问答摘要列表")


class ModGroupBody(TypedDict, total=False):
    """修改分组的 JSON 业务字段.

    Attributes:
        group_id: 分组ID，必填。
        name: 分组名。不超过12个字，必填。
    """

    group_id: Required[str]
    name: Required[str]


class ModGroupResponse(StatusResponse):
    """修改分组的返回字段.

    Attributes:
        group_id: 知识库分组标识。
    """

    group_id: Optional[str] = Field(None, description="知识库分组标识")


class ModIntentBody(TypedDict, total=False):
    """修改问答的 JSON 业务字段.

    Attributes:
        intent_id: 问答ID，必填。
        question: 主问题。
        similar_questions: 相似问题。
        answers: 回答列表。目前仅支持1个。
    """

    intent_id: Required[str]
    question: Question
    similar_questions: QuestionList
    answers: list[Answer]


class ModIntentResponse(StatusResponse):
    """修改问答的返回字段.

    Attributes:
        intent_id: 知识库问答标识。
    """

    intent_id: Optional[str] = Field(None, description="知识库问答标识")
