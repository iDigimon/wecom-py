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
    """Report an application-level rejection."""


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
