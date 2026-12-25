"""WeCom API resources."""

from typing import Any, Callable, Optional

from .._field_names import extension_body, wire_body
from .._media import Upload as Upload
from .._media import multipart_media
from ..core.api import Resource, trusted_download_url
from ..core.responses import ResultT


class WorkAPI(Resource):
    """企业微信资源共享的请求和下载策略.

    Attributes:
        BASE_URL: 企业微信主 API 地址。
        DOWNLOAD_HOSTS: 允许的附件下载主机。
        DOWNLOAD_SUBDOMAINS: 允许下级域名的后缀。
    """

    BASE_URL = "https://qyapi.weixin.qq.com/"
    DOWNLOAD_HOSTS = (
        "work.weixin.qq.com",
        "qyapi.weixin.qq.com",
    )
    DOWNLOAD_SUBDOMAINS = (
        "weixin.qq.com",
        "weiyun.com",
        "qpic.cn",
        "meeting.tencent.com",
        "meeting.qq.com",
    )

    def _request(
        self,
        method: str,
        path: str,
        *,
        credential: Optional[str] = "corp",
        result_processor: Callable[[Any], ResultT],
        **options,
    ) -> ResultT:
        """按指定凭据类型发送资源请求.

        Args:
            method: HTTP 动词。
            path: 以单个斜线开头的相对路径。
            credential: 本次操作声明的凭据种类，传 None 时不注入默认令牌。
            result_processor: 通过协议检查后调用一次的响应解析器。
            **options: 传输层选项与调用参数。

        Returns:
            通过校验和结果处理后的业务数据。
        """
        return super()._request(
            method,
            path,
            credential=credential,
            result_processor=result_processor,
            **options,
        )

    _checked_body = staticmethod(wire_body)
    _extension_body = staticmethod(extension_body)

    def _upload(
        self,
        path: str,
        *,
        media: Upload,
        result_processor: Callable[[Any], ResultT],
        **options,
    ) -> ResultT:
        """上传单个企业微信文件.

        Args:
            path: 以单个斜线开头的相对路径。
            media: 文件字节、二进制流或带文件名的元组。
            result_processor: 通过协议检查后使用的结果处理器。
            **options: 传输层选项与调用参数。

        Returns:
            通过校验和结果处理后的业务数据。
        """
        return self._request(
            "POST",
            path,
            **multipart_media(media),
            result_processor=result_processor,
            **options,
        )

    def _validate_download_url(self, value: object) -> None:
        """检查下载地址是否属于允许的主机.

        Args:
            value: 待处理的值。
        """
        if value not in (None, "") and not trusted_download_url(
            value, self.DOWNLOAD_HOSTS, self.DOWNLOAD_SUBDOMAINS
        ):
            raise self.client.system_error("Unexpected WeCom download URL")

    def _downloads(
        self, parser: Callable[[object], ResultT], *keys: str
    ) -> Callable[[object], ResultT]:
        """为结果处理器附加下载链接检查.

        Args:
            parser: 通过链接校验后调用的解析器。
            *keys: 需要校验下载链接的字段名。

        Returns:
            组合校验和业务解析的函数。
        """

        def validate(value):
            """递归检查选定的下载字段.

            Args:
                value: 待处理的值。
            """
            if isinstance(value, list):
                for item in value:
                    validate(item)
            elif isinstance(value, dict):
                for name, item in value.items():
                    if name in keys:
                        self._validate_download_url(item)
                    else:
                        validate(item)

        def process(data: object) -> ResultT:
            """在解析业务模型前校验下载地址.

            Args:
                data: 解码后的业务数据。

            Returns:
                通过校验和结果处理后的业务数据。
            """
            validate(data)
            return parser(data)

        return process
