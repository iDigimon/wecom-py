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
        self.client._require_role("bot")
        return self._request(
            "POST",
            "/cgi-bin/aibot/get_token",
            json=self.client._bot_signature(),
            credential=None,
            result_processor=response_parser(BotTokenResponse),
        )

    def response(
        self, *, response_code: str, **fields: Unpack[ResponseBody]
    ) -> StatusResponse:
        """接口英文名：response.

        该接口用于使用响应码主动回复机器人消息。

        https://developer.work.weixin.qq.com/document/path/101138

        Args:
            response_code: 机器人收到消息时取得的响应码，用于回复该消息。
            **fields: ResponseBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/aibot/response",
            params=ResponseCodeParams(response_code=response_code).to_payload(),
            json=self._checked_body(ResponseBody, fields),
            credential=None,
            result_processor=response_parser(StatusResponse),
        )

    def set_compat_sync(self, **fields: Unpack[SetCompatSyncBody]) -> StatusResponse:
        """接口英文名：set_compat_sync.

        该接口用于修改群聊同步开关。

        https://developer.work.weixin.qq.com/document/path/101948

        Args:
            **fields: SetCompatSyncBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 stop_compat_from_channel。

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
            **fields: UploadMediaChunkBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 upload_id、chunk_index、base64_data。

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
            **fields: UploadMediaFinishBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 upload_id。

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
            **fields: UploadMediaInitBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 type、file_name、total_size、total_chunks。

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
