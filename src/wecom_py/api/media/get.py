"""企业微信 media.get 接口."""

from ...models.query import MediaIdParams
from .. import WorkAPI


class GetAPI(WorkAPI):
    """企业微信 media.get 资源."""

    def js_sdk(self, *, media_id: str) -> bytes:
        """接口英文名：jssdk.

        该接口用于获取高清语音素材。

        https://developer.work.weixin.qq.com/document/path/90255

        Args:
            media_id: 微信为待下载素材分配的媒体 ID。

        Returns:
            下载文件的原始字节。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/media/get/jssdk",
            params=MediaIdParams(media_id=media_id).to_payload(),
            allow_binary=True,
            response_decoder=self.client.response_decoder.media,
            result_processor=self.client.result_processor.media_content,
        )
