"""企业微信 ai_bot.topic 数据模型."""

from typing import Annotated, Any, Mapping, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import (
    BinaryFlag,
    JSONObject,
    RequestFields,
    max_utf8_bytes,
)
from ...core.models import StatusResponse as StatusResponse


class TopicMember(RequestFields, total=False):
    """频道中的成员或机器人.

    Attributes:
        type: 成员类型。
        userid: 企业成员 UserID。
        aibotid: 智能机器人标识。
    """

    type: int
    userid: str
    aibotid: str


class InlineFile(RequestFields, total=False):
    """帖子正文内嵌的文件.

    Attributes:
        placeholder: 正文中的占位名称。
        media_id: 上传文件后取得的素材标识。
    """

    placeholder: str
    media_id: str


class InlineMention(RequestFields, total=False):
    """帖子正文内提醒的成员.

    Attributes:
        placeholder: 正文中的占位名称。
        member: 被提醒的成员。
    """

    placeholder: str
    member: TopicMember


class TopicImage(RequestFields, total=False):
    """频道图片.

    Attributes:
        media_id: 上传图片后取得的素材标识。
    """

    media_id: str


class TopicFeedback(RequestFields, total=False):
    """频道消息反馈.

    Attributes:
        id: 用于关联反馈事件的标识。
    """

    id: str


class EditBody(TypedDict, total=False):
    """编辑帖子/评论的 JSON 业务字段.

    Attributes:
        topic_id: 频道ID，长度不超过 128 字节，必填。
        post_id: 帖子ID，必填。
        reply_id: 回复/评论ID。
        content: markdown格式内容，可内嵌文件/@人。长度不超过 20480 字节，必填。
        inline_file_list: content内嵌文件列表，不超过8个。
        inline_mention_list: content内嵌@人列表，不超过8个。
        image_list: 图片列表，不超过8个。
    """

    topic_id: Required[Annotated[str, max_utf8_bytes(128)]]
    post_id: Required[Annotated[str, max_utf8_bytes(128)]]
    reply_id: Annotated[str, max_utf8_bytes(128)]
    content: Required[str]
    inline_file_list: list[InlineFile]
    inline_mention_list: list[InlineMention]
    image_list: list[TopicImage]


class GetChatRecordBody(TypedDict, total=False):
    """获取聊天记录内容的 JSON 业务字段.

    Attributes:
        chat_record_id: 聊天记录ID，取自帖子详情中的 `inline_chat_record_list[].chat_record_id`，长度不超过 256 字节，必填。
        topic_id: 聊天记录所在的频道ID，长度不超过 128 字节，必填。
        post_id: 聊天记录所在的帖子ID，长度不超过 128 字节，必填。
    """

    chat_record_id: Required[Annotated[str, max_utf8_bytes(256)]]
    topic_id: Required[Annotated[str, max_utf8_bytes(128)]]
    post_id: Required[Annotated[str, max_utf8_bytes(128)]]


class GetChatRecordResponse(StatusResponse):
    """获取聊天记录内容的返回字段.

    Attributes:
        status: 内容状态：0-完整内容。
        msg_type: 消息类型，须与消息内容字段相匹配，协议字段 msgtype。
        merged_msg: 聊天记录内容。
    """

    status: Optional[int] = Field(None, description="内容状态：0-完整内容")
    msg_type: Optional[str] = Field(
        None, alias="msgtype", description="固定为 `merged_msg"
    )
    merged_msg: Optional[JSONObject] = Field(None, description="聊天记录内容")


class GetPostListBody(TypedDict, total=False):
    """获取指定的帖子列表和内容的 JSON 业务字段.

    Attributes:
        topic_id: 频道ID，长度不超过 128 字节，必填。
        post_id_list: 指定获取的帖子ID列表，不超过 50 个，单个ID长度不超过 128 字节。
        begin_time: 查询起始时间，单位为秒。
        cursor: 分页游标。
        end_time: 查询截止时间，单位为秒。
        limit: 每页记录数。
        sort_type: 查询结果的排序方式。
        type: 话题内容筛选类型。
    """

    topic_id: Required[Annotated[str, max_utf8_bytes(128)]]
    post_id_list: list[str]
    begin_time: int
    cursor: Annotated[str, max_utf8_bytes(256)]
    end_time: int
    limit: Annotated[int, Field(le=50)]
    sort_type: int
    type: int


class GetPostListResponse(StatusResponse):
    """获取指定的帖子列表和内容的返回字段.

    Attributes:
        post_list: 帖子详情列表。
        has_more: 是否有更多数据。
        next_cursor: 下一页的游标。
    """

    post_list: Optional[list[JSONObject]] = Field(None, description="帖子详情列表")
    has_more: Optional[bool] = Field(None, description="是否有更多数据")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class GetReplyListBody(TypedDict, total=False):
    """获取指定的评论列表和内容的 JSON 业务字段.

    Attributes:
        topic_id: 频道ID，长度不超过 128 字节，必填。
        post_id: 帖子ID，长度不超过 128 字节，必填。
        reply_id_list: 指定获取的评论ID列表，不超过 50 个，单个ID长度不超过 128 字节。
        begin_time: 查询起始时间，单位为秒。
        cursor: 分页游标。
        end_time: 查询截止时间，单位为秒。
        limit: 每页记录数。
        sort_type: 查询结果的排序方式。
        type: 话题内容筛选类型。
    """

    topic_id: Required[Annotated[str, max_utf8_bytes(128)]]
    post_id: Required[Annotated[str, max_utf8_bytes(128)]]
    reply_id_list: list[str]
    begin_time: int
    cursor: Annotated[str, max_utf8_bytes(256)]
    end_time: int
    limit: Annotated[int, Field(le=50)]
    sort_type: int
    type: int


class GetReplyListResponse(StatusResponse):
    """获取指定的评论列表和内容的返回字段.

    Attributes:
        reply_list: 评论/回复详情列表。
        has_more: 是否有更多数据。
        next_cursor: 下一页的游标。
    """

    reply_list: Optional[list[JSONObject]] = Field(
        None, description="评论/回复详情列表"
    )
    has_more: Optional[bool] = Field(None, description="是否有更多数据")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class GetSearchResultBody(TypedDict, total=False):
    """获取搜索结果详情的 JSON 业务字段.

    Attributes:
        job_id: 搜索任务 ID，获取搜索结果详情时需传入，协议字段 jobid，必填。
        topic_id: 要拉取详情的频道 ID，长度不超过 128 字节（从「搜索频道列表」返回的 `topic_list` 中获取），必填。
        cursor: 分页游标，首页为空，长度不超过 256 字节。
        limit: 分页大小，默认 20，最大 50。
    """

    job_id: Required[Annotated[str, Field(alias="jobid"), max_utf8_bytes(256)]]
    topic_id: Required[Annotated[str, max_utf8_bytes(128)]]
    cursor: Annotated[str, max_utf8_bytes(256)]
    limit: Annotated[int, Field(le=20)]


class GetSearchResultResponse(StatusResponse):
    """获取搜索结果详情的返回字段.

    Attributes:
        result_list: 命中的帖子列表。
        has_more: 是否有更多帖子。
        next_cursor: 下一页的游标。
    """

    result_list: Optional[list[JSONObject]] = Field(None, description="命中的帖子列表")
    has_more: Optional[bool] = Field(None, description="是否有更多帖子")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class GetTopicListBody(TypedDict, total=False):
    """获取频道列表的 JSON 业务字段.

    Attributes:
        type: 获取类型：0-指定`topic_id_list`获取（默认）；1-分页获取机器人已加入的所有频道。
        topic_id_list: 指定获取的频道ID列表，不超过100个，单个 ID 长度不超过 128 字节，`type`为 0 时有效。需为机器人已加入的频道，未加入的频道ID将被跳过。
        member_list: 成员列表。
        cursor: 分页游标，首页为空，长度不超过 256 字节，`type`为 1 时有效。
        limit: 分页大小，默认20，最大100，`type`为 1 时有效。
    """

    type: BinaryFlag
    topic_id_list: list[str]
    member_list: Annotated[list[TopicMember], Field(max_length=8)]
    cursor: Annotated[str, max_utf8_bytes(256)]
    limit: Annotated[int, Field(le=100)]


class GetTopicListResponse(StatusResponse):
    """获取频道列表的返回字段.

    Attributes:
        topic_list: 频道详情列表。
        has_more: 是否有更多数据，`type`为 1 时有效。
        next_cursor: 下一页的游标，`type`为 1 时有效。
    """

    topic_list: Optional[list[JSONObject]] = Field(None, description="频道详情列表")
    has_more: Optional[bool] = Field(
        None, description="是否有更多数据，`type`为 1 时有效"
    )
    next_cursor: Optional[str] = Field(
        None, description="下一页的游标，`type`为 1 时有效"
    )


class GetTopicMemberListBody(TypedDict, total=False):
    """获取频道成员列表的 JSON 业务字段.

    Attributes:
        topic_id: 频道 ID，长度不超过 128 字节，必填。
        cursor: 分页游标，首页为空，长度不超过 256 字节，`type`为 1 时有效。
        limit: 分页大小，默认20，最大100，`type`为 1 时有效。
    """

    topic_id: Required[Annotated[str, max_utf8_bytes(128)]]
    cursor: Annotated[str, max_utf8_bytes(256)]
    limit: Annotated[int, Field(le=200)]


class GetTopicMemberListResponse(StatusResponse):
    """获取频道成员列表的返回字段.

    Attributes:
        member_list: 成员列表。
        has_more: 是否有更多数据。
        next_cursor: 下一页的游标。
    """

    member_list: Optional[list[JSONObject]] = Field(None, description="成员列表")
    has_more: Optional[bool] = Field(None, description="是否有更多数据")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class PostEmojiBody(TypedDict, total=False):
    """贴表情/取消贴表情的 JSON 业务字段.

    Attributes:
        topic_id: 频道ID，长度不超过 128 字节，必填。
        post_id: 帖子ID，长度不超过 128 字节，必填。
        reply_id: 回复/评论ID。
        emoji_type: 表情类型，必填。
        action: 操作类型：0-取消贴表情 1-贴表情，必填。
    """

    topic_id: Required[Annotated[str, max_utf8_bytes(128)]]
    post_id: Required[Annotated[str, max_utf8_bytes(128)]]
    reply_id: Annotated[str, max_utf8_bytes(128)]
    emoji_type: Required[int]
    action: Required[BinaryFlag]


class RecallBody(TypedDict, total=False):
    """撤回帖子/评论的 JSON 业务字段.

    Attributes:
        topic_id: 频道ID，长度不超过 128 字节，必填。
        post_id: 帖子ID，必填。
        reply_id: 回复/评论ID。
    """

    topic_id: Required[Annotated[str, max_utf8_bytes(128)]]
    post_id: Required[Annotated[str, max_utf8_bytes(128)]]
    reply_id: Annotated[str, max_utf8_bytes(128)]


class SearchBody(TypedDict, total=False):
    """搜索频道列表的 JSON 业务字段.

    Attributes:
        keyword_list: 正文关键词，多个之间取「且」关系。最多不超过 8 个关键字，单个关键字长度不超过 32 字节，必填。
        topic_id_list: 限定搜索范围的频道 ID 列表，多个之间「或」关系，最多不超过 8 个，单个 ID 长度不超过 128 字节。不传则搜索机器人已加入的全部频道。
        topic_keyword_list: 频道名关键词，多个之间「且」关系，最多不超过 8 个关键字，单个关键字长度不超过 32 字节。用于按频道名称过滤搜索范围。
        creator_list: 限定发帖人，多个之间「或」关系，精确匹配，最多不超过 8 个。不传则不限定。
        member_list: 用于筛选的成员列表。
        begin_time: 起始时间（秒级时间戳）。
        end_time: 结束时间（秒级时间戳）。
        permission: 按频道公开状态筛选：0-仅公开频道，1-仅私有频道。不传则不限定。
        public_range: 按频道在「发现频道」中的公开范围筛选，传入时仅搜索公开频道。不可与 `permission` 为 1 同时传。
        cursor: 分页游标，首页为空，长度不超过 256 字节。
        limit: 分页大小，默认 20，最大 50。
    """

    keyword_list: Required[list[str]]
    topic_id_list: list[str]
    topic_keyword_list: list[str]
    creator_list: list[TopicMember]
    member_list: Annotated[list[TopicMember], Field(max_length=8)]
    begin_time: int
    end_time: int
    permission: BinaryFlag
    public_range: JSONObject
    cursor: Annotated[str, max_utf8_bytes(256)]
    limit: Annotated[int, Field(le=50)]


class SearchResponse(StatusResponse):
    """搜索频道列表的返回字段.

    Attributes:
        job_id: 搜索任务 ID，获取搜索结果详情时需传入，协议字段 jobid。
        topic_list: 命中的频道列表。
        has_more: 是否有更多频道。
        next_cursor: 下一页的游标。
    """

    job_id: Optional[str] = Field(
        None, alias="jobid", description="搜索任务 ID，获取搜索结果详情时需传入"
    )
    topic_list: Optional[list[JSONObject]] = Field(None, description="命中的频道列表")
    has_more: Optional[bool] = Field(None, description="是否有更多频道")
    next_cursor: Optional[str] = Field(None, description="下一页的游标")


class SendPostBody(TypedDict, total=False):
    """发送帖子的 JSON 业务字段.

    Attributes:
        topic_id: 频道ID，长度不超过 128 字节，必填。
        content: markdown格式内容，可内嵌文件/@人。长度不超过 20480 字节，必填。
        inline_file_list: content内嵌文件列表，不超过8个。
        inline_mention_list: content内嵌@人列表，不超过8个。
        image_list: 图片列表，不超过8个。
        feedback: 反馈配置。
    """

    topic_id: Required[Annotated[str, max_utf8_bytes(128)]]
    content: Required[str]
    inline_file_list: list[InlineFile]
    inline_mention_list: list[InlineMention]
    image_list: list[TopicImage]
    feedback: TopicFeedback


class SendPostResponse(StatusResponse):
    """发送帖子的返回字段.

    Attributes:
        post_id: 帖子ID。
    """

    post_id: Optional[str] = Field(None, description="帖子ID")


class SendReplyBody(TypedDict, total=False):
    """发送评论的 JSON 业务字段.

    Attributes:
        topic_id: 频道ID，长度不超过 128 字节，必填。
        post_id: 帖子ID，长度不超过 128 字节，必填。
        parent_reply_id: 回复某条评论ID，长度不超过 128 字节。空表示评论，非空则表示回复某条评论/回复。
        content: markdown格式内容，可内嵌文件/@人。长度不超过 20480 字节，必填。
        inline_file_list: content内嵌文件列表，不超过8个。
        inline_mention_list: content内嵌@人列表，不超过8个。
        image_list: 图片列表，不超过8个。
        feedback: 反馈配置。
    """

    topic_id: Required[Annotated[str, max_utf8_bytes(128)]]
    post_id: Required[Annotated[str, max_utf8_bytes(128)]]
    parent_reply_id: Annotated[str, max_utf8_bytes(128)]
    content: Required[str]
    inline_file_list: list[InlineFile]
    inline_mention_list: list[InlineMention]
    image_list: list[TopicImage]
    feedback: TopicFeedback


class SendReplyResponse(StatusResponse):
    """发送评论的返回字段.

    Attributes:
        reply_id: 回复/评论ID。
    """

    reply_id: Optional[str] = Field(None, description="回复/评论ID")


def _check_topic_members(body: Mapping[str, Any]) -> None:
    """按成员类型校验用户或机器人标识.

    Args:
        body: 完成类型检查的请求协议字段。

    Raises:
        ValueError: 业务字段不符合组合要求。
    """
    for member in body.get("member_list", ()):
        if member.get("type") == 0 and not member.get("userid"):
            raise ValueError("A user member requires userid")
        if member.get("type") == 1 and not member.get("aibotid"):
            raise ValueError("A bot member requires aibotid")
