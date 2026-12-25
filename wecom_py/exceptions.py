"""Public exceptions for WeCom calls."""

from typing import Optional, Union


class WorkError(Exception):
    """Describe a failed WeCom operation without disclosing request URLs.

    Attributes:
        code: Business error code, when supplied.
        message: Service explanation or transport diagnostic.
        status_code: HTTP status if a response arrived.
        retryable: Whether a safe operation may be retried.
    """

    retryable = False

    def __init__(
        self,
        message: str,
        *,
        code: Optional[Union[int, str]] = None,
        status_code: Optional[int] = None,
    ):
        """Record the failure.

        Args:
            message: Safe description.
            code: Business code.
            status_code: HTTP response status.
        """
        super().__init__(message if code is None else f"WeCom error {code}: {message}")
        self.message = message
        self.code = code
        self.status_code = status_code


class WorkAPIError(WorkError):
    """Report an application-level rejection.

    Attributes:
        credential_discard_failed: True if the store failed to discard a rejected
            credential. The rejected version may still be cached.
    """

    credential_discard_failed = False


class WorkTransportError(WorkError):
    """Group networking and protocol failures."""


class WorkNetworkError(WorkTransportError):
    """Report a transient HTTP transport failure.

    Attributes:
        retryable: Allows a retry if the resource permits it.
    """

    retryable = True


class WorkSystemError(WorkTransportError):
    """Report a service failure or invalid response."""


class CallbackError(WorkError):
    """企业微信回调处理错误，不含报文和凭据."""


class CallbackConfigError(CallbackError, ValueError):
    """回调缺少有效的密钥、身份或存储配置."""


class CallbackSignatureError(CallbackError):
    """回调签名无效."""


class CallbackDecryptError(CallbackError):
    """回调密文或解密后的数据包无效."""


class CallbackIdentityError(CallbackError):
    """回调接收方与已绑定身份不一致."""


class CallbackFormatError(CallbackError):
    """回调结构、字段或被动回复不符合协议."""


class TicketError(CallbackError):
    """票据缺失、过期、冲突或存储访问失败."""
