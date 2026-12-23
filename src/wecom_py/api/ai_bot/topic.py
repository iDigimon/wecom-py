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
            **fields: EditBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 topic_id、post_id、content。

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
            **fields: GetChatRecordBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 chat_record_id、topic_id、post_id。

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

        Args:
            **fields: GetPostListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 topic_id。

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

        Args:
            **fields: GetReplyListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 topic_id、post_id。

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
            **fields: GetSearchResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 job_id、topic_id。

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

        https://developer.work.weixin.qq.com/document/path/101925

        Args:
            **fields: GetTopicListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetTopicListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/get_topic_list",
            json=wire_body(GetTopicListBody, fields),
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
            **fields: GetTopicMemberListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 topic_id。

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

        Args:
            **fields: PostEmojiBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 topic_id、post_id、emoji_type、action。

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
            **fields: RecallBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 topic_id、post_id。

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

        https://developer.work.weixin.qq.com/document/path/101923

        Args:
            **fields: SearchBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 keyword_list。

        Returns:
            SearchResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/topic/search",
            json=self._checked_body(SearchBody, fields),
            credential="bot",
            result_processor=response_parser(SearchResponse),
        )

    def send_post(self, **fields: Unpack[SendPostBody]) -> SendPostResponse:
        """接口英文名：send_post.

        该接口用于发送帖子。

        https://developer.work.weixin.qq.com/document/path/101924

        Args:
            **fields: SendPostBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 topic_id、content。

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

        Args:
            **fields: SendReplyBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 topic_id、post_id、content。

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
