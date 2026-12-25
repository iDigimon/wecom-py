"""Wire decoding for WeCom JSON and file responses."""

from .exceptions import WorkSystemError
from .models.media import MediaDownload


class ResponseDecoder:
    """识别 JSON、附件和分块响应."""

    @staticmethod
    def json(response):
        """从响应中读取 JSON.

        Args:
            response: HTTPX 响应。

        Returns:
            响应中的 JSON 内容。
        """
        return response.json()

    @staticmethod
    def download(response):
        """识别文件与 WeCom 错误包.

        Args:
            response: HTTPX 响应。

        Returns:
            文件原始字节或 JSON 消息。
        """
        if not response.is_success:
            return response.json()
        content = response.content
        if not content:
            raise WorkSystemError("WeCom returned an empty download")
        # A temporary file can itself be text, JSON, or CSV. A JSON envelope
        # without a filename can instead be an error or a QR-code URL.
        disposition = response.headers.get("Content-Disposition", "")
        is_attachment = disposition.partition(";")[0].strip().lower() == "attachment"
        if response.status_code != 206 and not is_attachment:
            if content.removeprefix(b"\xef\xbb\xbf").lstrip().startswith(b"{"):
                try:
                    value = response.json()
                except ValueError:
                    pass
                else:
                    if isinstance(value, dict) and (
                        "errcode" in value or "qrcode" in value
                    ):
                        return value
        return content

    @staticmethod
    def qr_code(response):
        """将二维码响应中的 JSON 与图片分开，保留业务拒绝的原始错误码.

        Args:
            response: 应用二维码接口的 HTTP 响应。

        Returns:
            待校验的响应对象或非空图片字节。

        Raises:
            WorkSystemError: 响应为空或返回了不支持的媒体类型。
        """
        content = response.content
        mime = response.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
        if (
            not response.is_success
            or mime == "application/json"
            or content.removeprefix(b"\xef\xbb\xbf").lstrip().startswith((b"{", b"["))
        ):
            return response.json()
        if not content or (
            mime
            and not mime.startswith("image/")
            and mime != "application/octet-stream"
        ):
            raise WorkSystemError(
                "Unexpected WeCom QR image", status_code=response.status_code
            )
        return content

    def media(self, response):
        """包装素材内容和 HTTP 元数据.

        Args:
            response: HTTPX 响应。

        Returns:
            素材下载对象或服务端 JSON。
        """
        data = self.download(response)
        if isinstance(data, bytes):
            return MediaDownload(data, response.status_code, response.headers)
        return data
