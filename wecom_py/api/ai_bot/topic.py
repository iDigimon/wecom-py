"""企业微信 ai_bot.topic 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.ai_bot.topic import (
    EditBody,
    GetChatRecordBody,
    GetChatRecordResponse,
    GetPostListBody,
    GetPostListResponse,
    GetReplyListBody,
    GetReplyListResponse,
    GetSearchResultBody,
    GetSearchResultResponse,
    GetTopicListBody,
    GetTopicListResponse,
    GetTopicMemberListBody,
    GetTopicMemberListResponse,
    PostEmojiBody,
    RecallBody,
    SearchBody,
    SearchResponse,
    SendPostBody,
    SendPostResponse,
    SendReplyBody,
    SendReplyResponse,
    _check_topic_members,
)
from .. import WorkAPI


class TopicAPI(WorkAPI):
    """企业微信 ai_bot.topic 资源.

    Attributes:
        DOWNLOAD_HOSTS: 当前资源允许的下载域名规则。
    """

    DOWNLOAD_HOSTS = (
        *WorkAPI.DOWNLOAD_HOSTS,
        "ww-aibot-img-1258476243.cos.ap-guangzhou.myqcloud.com",
    )

    def _parse_chat_record(self, data: object) -> GetChatRecordResponse:
        """解析聊天记录并校验其中的附件地址.

        Args:
            data: 解码后的业务数据。

        Returns:
            通过附件安全检查的聊天记录。
        """
        record = response_parser(GetChatRecordResponse)(data)

        def check_messages(container):
            """递归检查混合消息和合并转发的附件.

            Args:
                container: 包含聊天记录的消息对象。
            """
            messages = container.get("msg_item")
            if not isinstance(messages, list):
                return
            for message in messages:
                if not isinstance(message, dict):
                    continue
                kind = message.get("msgtype")
                if not isinstance(kind, str):
                    continue
                content = message.get(kind)
                if isinstance(content, dict):
                    if kind in ("image", "file", "video"):
                        self._validate_download_url(content.get("url"))
                    elif kind in ("mixed", "merged_msg"):
                        check_messages(content)

        if record.merged_msg:
            check_messages(record.merged_msg)
        return record

    def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit.

        该接口用于编辑帖子/评论。

        https://developer.work.weixin.qq.com/document/path/101924

        Args:
            **fields: EditBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                topic_id: 必填。频道ID，长度不超过 128 字节。
                post_id: 必填。帖子ID。
                content: 必填。markdown格式内容，可内嵌文件/@人。长度不超过 20480 字节。
                reply_id: 回复/评论ID。
                inline_file_list: content内嵌文件列表，不超过8个。每项可传 placeholder、media_id。
                inline_mention_list: content内嵌@人列表，不超过8个。每项可传 placeholder、member。
                image_list: 图片列表，不超过8个。每项可传 media_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/edit",
            json=self._checked_body(EditBody, fields),
            credential="bot",
            result_processor=response_parser(StatusResponse),
        )

    def get_chat_record(
        self, **fields: Unpack[GetChatRecordBody]
    ) -> GetChatRecordResponse:
        """接口英文名：get_chat_record.

        该接口用于获取聊天记录内容。

        https://developer.work.weixin.qq.com/document/path/101959

        Args:
            **fields: GetChatRecordBody 定义的关键字参数。
                chat_record_id: 必填。聊天记录ID，
                    取自帖子详情中的 `inline_chat_record_list[].chat_record_id`，长度不超过 256 字节。
                topic_id: 必填。聊天记录所在的频道ID，长度不超过 128 字节。
                post_id: 必填。聊天记录所在的帖子ID，长度不超过 128 字节。

        Returns:
            GetChatRecordResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/get_chat_record",
            json=self._checked_body(GetChatRecordBody, fields),
            credential="bot",
            result_processor=self._parse_chat_record,
        )

    def get_post_list(self, **fields: Unpack[GetPostListBody]) -> GetPostListResponse:
        """接口英文名：get_post_list.

        该接口用于获取指定的帖子列表和内容。

        https://developer.work.weixin.qq.com/document/path/101913
        https://developer.work.weixin.qq.com/document/path/101922

        Args:
            **fields: GetPostListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                topic_id: 必填。频道ID，长度不超过 128 字节。
                post_id_list: 指定获取的帖子ID列表，不超过 50 个，单个ID长度不超过 128 字节。
                begin_time: 查询起始时间，单位为秒。
                cursor: 分页游标。
                end_time: 查询截止时间，单位为秒。
                limit: 每页记录数。
                sort_type: 查询结果的排序方式。
                type: 话题内容筛选类型。

        Returns:
            GetPostListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/get_post_list",
            json=self._checked_body(GetPostListBody, fields),
            credential="bot",
            result_processor=self._downloads(
                response_parser(GetPostListResponse), "download_url"
            ),
        )

    def get_reply_list(
        self, **fields: Unpack[GetReplyListBody]
    ) -> GetReplyListResponse:
        """接口英文名：get_reply_list.

        该接口用于获取指定的评论列表和内容。

        https://developer.work.weixin.qq.com/document/path/101913
        https://developer.work.weixin.qq.com/document/path/101922

        Args:
            **fields: GetReplyListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                topic_id: 必填。频道ID，长度不超过 128 字节。
                post_id: 必填。帖子ID，长度不超过 128 字节。
                reply_id_list: 指定获取的评论ID列表，不超过 50 个，单个ID长度不超过 128 字节。
                begin_time: 查询起始时间，单位为秒。
                cursor: 分页游标。
                end_time: 查询截止时间，单位为秒。
                limit: 每页记录数。
                sort_type: 查询结果的排序方式。
                type: 话题内容筛选类型。

        Returns:
            GetReplyListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/get_reply_list",
            json=self._checked_body(GetReplyListBody, fields),
            credential="bot",
            result_processor=self._downloads(
                response_parser(GetReplyListResponse), "download_url"
            ),
        )

    def get_search_result(
        self, **fields: Unpack[GetSearchResultBody]
    ) -> GetSearchResultResponse:
        """接口英文名：get_search_result.

        该接口用于获取搜索结果详情。

        https://developer.work.weixin.qq.com/document/path/101923

        Args:
            **fields: GetSearchResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                job_id: 必填。搜索任务 ID，获取搜索结果详情时需传入，协议字段 jobid。
                topic_id: 必填。要拉取详情的频道 ID，长度不超过 128 字节（从「搜索频道列表」返回的 `topic_list` 中获取）。
                cursor: 分页游标，首页为空，长度不超过 256 字节。
                limit: 分页大小，默认 20，最大 50。

        Returns:
            GetSearchResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/get_search_result",
            json=self._checked_body(GetSearchResultBody, fields),
            credential="bot",
            result_processor=response_parser(GetSearchResultResponse),
        )

    def get_topic_list(
        self, **fields: Unpack[GetTopicListBody]
    ) -> GetTopicListResponse:
        """接口英文名：get_topic_list.

        该接口用于获取频道列表。

        member_list 中 type 为 0 时须提供 userid，为 1 时须提供 aibotid。

        https://developer.work.weixin.qq.com/document/path/101925

        Args:
            **fields: GetTopicListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                type: 获取类型：0-指定`topic_id_list`获取（默认）；1-分页获取机器人已加入的所有频道。
                topic_id_list: 指定获取的频道ID列表，不超过100个，单个 ID 长度不超过 128 字节，`type`为 0 时有效。
                    需为机器人已加入的频道，未加入的频道ID将被跳过。
                member_list: 成员列表。每项可传 type、userid、aibotid。
                cursor: 分页游标，首页为空，长度不超过 256 字节，`type`为 1 时有效。
                limit: 分页大小，默认20，最大100，`type`为 1 时有效。

        Returns:
            GetTopicListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/get_topic_list",
            json=wire_body(
                GetTopicListBody,
                fields,
                check=_check_topic_members,
            ),
            credential="bot",
            result_processor=response_parser(GetTopicListResponse),
        )

    def get_topic_member_list(
        self, **fields: Unpack[GetTopicMemberListBody]
    ) -> GetTopicMemberListResponse:
        """接口英文名：get_topic_member_list.

        该接口用于获取频道成员列表。

        https://developer.work.weixin.qq.com/document/path/101925

        Args:
            **fields: GetTopicMemberListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                topic_id: 必填。频道 ID，长度不超过 128 字节。
                cursor: 分页游标，首页为空，长度不超过 256 字节，`type`为 1 时有效。
                limit: 分页大小，默认20，最大100，`type`为 1 时有效。

        Returns:
            GetTopicMemberListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/get_topic_member_list",
            json=self._checked_body(GetTopicMemberListBody, fields),
            credential="bot",
            result_processor=response_parser(GetTopicMemberListResponse),
        )

    def post_emoji(self, **fields: Unpack[PostEmojiBody]) -> StatusResponse:
        """接口英文名：post_emoji.

        该接口用于贴表情/取消贴表情。

        https://developer.work.weixin.qq.com/document/path/101915
        https://developer.work.weixin.qq.com/document/path/101924

        Args:
            **fields: PostEmojiBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                topic_id: 必填。频道ID，长度不超过 128 字节。
                post_id: 必填。帖子ID，长度不超过 128 字节。
                emoji_type: 必填。表情类型。
                action: 必填。操作类型：0-取消贴表情 1-贴表情。
                reply_id: 回复/评论ID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/post_emoji",
            json=self._checked_body(PostEmojiBody, fields),
            credential="bot",
            result_processor=response_parser(StatusResponse),
        )

    def recall(self, **fields: Unpack[RecallBody]) -> StatusResponse:
        """接口英文名：recall.

        该接口用于撤回帖子/评论。

        https://developer.work.weixin.qq.com/document/path/101924

        Args:
            **fields: RecallBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                topic_id: 必填。频道ID，长度不超过 128 字节。
                post_id: 必填。帖子ID。
                reply_id: 回复/评论ID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/recall",
            json=self._checked_body(RecallBody, fields),
            credential="bot",
            result_processor=response_parser(StatusResponse),
        )

    def search(self, **fields: Unpack[SearchBody]) -> SearchResponse:
        """接口英文名：search.

        该接口用于搜索频道列表。

        permission 为 1 时不能指定 public_range。member_list 中 type 为 0 时须提供 userid，为 1 时须提供 aibotid。

        https://developer.work.weixin.qq.com/document/path/101923

        Args:
            **fields: SearchBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                keyword_list: 必填。正文关键词，多个之间取「且」关系。最多不超过 8 个关键字，单个关键字长度不超过 32 字节。
                topic_id_list: 限定搜索范围的频道 ID 列表，多个之间「或」关系，最多不超过 8 个，单个 ID 长度不超过 128 字节。
                    不传则搜索机器人已加入的全部频道。
                topic_keyword_list: 频道名关键词，多个之间「且」关系，最多不超过 8 个关键字，单个关键字长度不超过 32 字节。
                    用于按频道名称过滤搜索范围。
                creator_list: 限定发帖人，多个之间「或」关系，精确匹配，最多不超过 8 个。不传则不限定。
                    每项可传 type、userid、aibotid。
                member_list: 用于筛选的成员列表。每项可传 type、userid、aibotid。
                begin_time: 起始时间（秒级时间戳）。
                end_time: 结束时间（秒级时间戳）。
                permission: 按频道公开状态筛选：0-仅公开频道，1-仅私有频道。不传则不限定。
                public_range: 按频道在「发现频道」中的公开范围筛选，传入时仅搜索公开频道。不可与 `permission` 为 1 同时传。
                cursor: 分页游标，首页为空，长度不超过 256 字节。
                limit: 分页大小，默认 20，最大 50。

        Returns:
            SearchResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        if fields.get("permission") == 1 and "public_range" in fields:
            raise ValueError("Private channel searches cannot include public_range")
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/search",
            json=self._checked_body(
                SearchBody,
                fields,
                check=_check_topic_members,
            ),
            credential="bot",
            result_processor=response_parser(SearchResponse),
        )

    def send_post(self, **fields: Unpack[SendPostBody]) -> SendPostResponse:
        """接口英文名：send_post.

        该接口用于发送帖子。

        https://developer.work.weixin.qq.com/document/path/101924

        Args:
            **fields: SendPostBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                topic_id: 必填。频道ID，长度不超过 128 字节。
                content: 必填。markdown格式内容，可内嵌文件/@人。长度不超过 20480 字节。
                inline_file_list: content内嵌文件列表，不超过8个。每项可传 placeholder、media_id。
                inline_mention_list: content内嵌@人列表，不超过8个。每项可传 placeholder、member。
                image_list: 图片列表，不超过8个。每项可传 media_id。
                feedback: 反馈配置。可传 id。

        Returns:
            SendPostResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/send_post",
            json=self._checked_body(SendPostBody, fields),
            credential="bot",
            result_processor=response_parser(SendPostResponse),
        )

    def send_reply(self, **fields: Unpack[SendReplyBody]) -> SendReplyResponse:
        """接口英文名：send_reply.

        该接口用于发送评论。

        https://developer.work.weixin.qq.com/document/path/101915
        https://developer.work.weixin.qq.com/document/path/101924

        Args:
            **fields: SendReplyBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                topic_id: 必填。频道ID，长度不超过 128 字节。
                post_id: 必填。帖子ID，长度不超过 128 字节。
                content: 必填。markdown格式内容，可内嵌文件/@人。长度不超过 20480 字节。
                parent_reply_id: 回复某条评论ID，长度不超过 128 字节。空表示评论，非空则表示回复某条评论/回复。
                inline_file_list: content内嵌文件列表，不超过8个。每项可传 placeholder、media_id。
                inline_mention_list: content内嵌@人列表，不超过8个。每项可传 placeholder、member。
                image_list: 图片列表，不超过8个。每项可传 media_id。
                feedback: 反馈配置。可传 id。

        Returns:
            SendReplyResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/send_reply",
            json=self._checked_body(SendReplyBody, fields),
            credential="bot",
            result_processor=response_parser(SendReplyResponse),
        )
