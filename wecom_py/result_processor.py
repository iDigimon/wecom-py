"""企业微信素材下载结果转换."""

from .models.media.media import MediaDownload


class ResultProcessor:
    """提取协议校验后的素材与内容.

    Attributes:
        system_error: 系统级异常类型。
    """

    def __init__(self, system_error):
        """初始化当前实例的配置和状态.

        Args:
            system_error: 系统级异常类型。
        """
        self.system_error = system_error

    def media_download(self, data: object) -> MediaDownload:
        """提取包含状态码和响应头的下载结果.

        Args:
            data: 解码后的业务数据。

        Returns:
            素材、状态码和响应头。
        """
        if not isinstance(data, MediaDownload):
            raise self.system_error("Expected a WeCom media download")
        return data

    def media_content(self, data: object) -> bytes:
        """提取素材原始内容.

        Args:
            data: 解码后的业务数据。

        Returns:
            文件原始字节。
        """
        return self.media_download(data).content


__all__ = ["ResultProcessor"]
