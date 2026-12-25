"""企业微信 ai_bot.ai_bot 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.ai_bot.ai_bot import (
    GetCompatSyncResponse,
    ResponseBody,
    SetCompatSyncBody,
    UploadMediaChunkBody,
    UploadMediaFinishBody,
    UploadMediaFinishResponse,
    UploadMediaInitBody,
    UploadMediaInitResponse,
)
from ...models.credentials import BotTokenResponse
from ...models.query import ResponseCodeParams
from .. import WorkAPI


class AiBotAPI(WorkAPI):
    """企业微信 ai_bot.ai_bot 资源."""

    def get_compat_sync(self) -> GetCompatSyncResponse:
        """接口英文名：get_compat_sync.

        该接口用于查询群聊同步开关。

        https://developer.work.weixin.qq.com/document/path/101948

        Returns:
            GetCompatSyncResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/aibot/get_compat_sync",
            allow_retry=True,
            credential="bot",
            result_processor=response_parser(GetCompatSyncResponse),
        )

    def get_token(self) -> BotTokenResponse:
        """接口英文名：get_token.

        该接口用于获取调用凭证。

        https://developer.work.weixin.qq.com/document/path/101910

        Returns:
            BotTokenResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        client = self.client._require_role("bot")
        return self._request(
            "POST",
            "/cgi-bin/aibot/get_token",
            identities=("bot",),
            json=client._bot_signature(),
            credential=None,
            result_processor=response_parser(BotTokenResponse),
        )

    def reply(
        self, *, response_code: str, **fields: Unpack[ResponseBody]
    ) -> StatusResponse:
        """接口英文名：response.

        该接口用于使用响应码主动回复机器人消息。

        须提供消息类型和对应内容。

        https://developer.work.weixin.qq.com/document/path/101138

        Args:
            response_code: 机器人收到消息时取得的响应码，用于回复该消息。
            **fields: ResponseBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                msg_type: 必填。消息类型，须与消息内容字段相匹配，协议字段 msgtype。
                markdown: msg_type 为 "markdown" 时必填。Markdown 正文。须含 content。
                template_card: msg_type 为 "template_card" 时必填。模板卡片。须含 card_type。
                to_ai_assistant: 仅智能助理场景传入。嵌套键按智能助理回复协议填写。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/response",
            token_param="response_code",
            identities=("bot",),
            params=ResponseCodeParams(response_code=response_code).to_payload(),
            json=self._checked_body(ResponseBody, fields, content_key="msg_type"),
            credential=None,
            result_processor=response_parser(StatusResponse),
        )

    def set_compat_sync(self, **fields: Unpack[SetCompatSyncBody]) -> StatusResponse:
        """接口英文名：set_compat_sync.

        该接口用于修改群聊同步开关。

        https://developer.work.weixin.qq.com/document/path/101948

        Args:
            **fields: SetCompatSyncBody 定义的关键字参数。
                stop_compat_from_channel: 必填。`true`：停止「群聊通道」同步；`false`：恢复「群聊通道」同步。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/set_compat_sync",
            json=self._checked_body(SetCompatSyncBody, fields),
            credential="bot",
            result_processor=response_parser(StatusResponse),
        )

    def upload_media_chunk(
        self, **fields: Unpack[UploadMediaChunkBody]
    ) -> StatusResponse:
        """接口英文名：upload_media_chunk.

        该接口用于上传分片。

        https://developer.work.weixin.qq.com/document/path/101917

        Args:
            **fields: UploadMediaChunkBody 定义的关键字参数。
                upload_id: 必填。本次上传操作的 ID，用于后续分片上传和完成上传。
                chunk_index: 必填。分片序号，从 0 开始。
                base64_data: 必填。分片内容经过 Base64 编码后的数据，编码前单个分片不超过 512KB。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/upload_media_chunk",
            json=self._checked_body(UploadMediaChunkBody, fields),
            credential="bot",
            result_processor=response_parser(StatusResponse),
        )

    def upload_media_finish(
        self, **fields: Unpack[UploadMediaFinishBody]
    ) -> UploadMediaFinishResponse:
        """接口英文名：upload_media_finish.

        该接口用于完成上传。

        https://developer.work.weixin.qq.com/document/path/101917

        Args:
            **fields: UploadMediaFinishBody 定义的关键字参数。
                upload_id: 必填。本次上传操作的 ID，用于后续分片上传和完成上传。

        Returns:
            UploadMediaFinishResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/upload_media_finish",
            json=self._checked_body(UploadMediaFinishBody, fields),
            credential="bot",
            result_processor=response_parser(UploadMediaFinishResponse),
        )

    def upload_media_init(
        self, **fields: Unpack[UploadMediaInitBody]
    ) -> UploadMediaInitResponse:
        """接口英文名：upload_media_init.

        该接口用于上传初始化。

        https://developer.work.weixin.qq.com/document/path/101917

        Args:
            **fields: UploadMediaInitBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                type: 必填。文件类型：`file`（普通文件）/ `image`（图片）/ `voice`（语音）/ `video`（视频）。
                file_name: 必填。文件名，不超过 256 字节，协议字段 filename。
                total_size: 必填。文件总大小（字节）。图片不超过 10MB，语音不超过 2MB，视频不超过 10MB，普通文件不超过 20MB。
                total_chunks: 必填。分片数量，不超过 100 个。
                md5: 文件 MD5，服务端合并后校验完整性。

        Returns:
            UploadMediaInitResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/upload_media_init",
            json=self._checked_body(UploadMediaInitBody, fields),
            credential="bot",
            result_processor=response_parser(UploadMediaInitResponse),
        )
