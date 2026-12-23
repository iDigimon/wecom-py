"""Constrain WeCom requests and returned download locations."""

from typing import TYPE_CHECKING, Any, Callable, Collection, cast

import httpx

from .responses import ResultT

if TYPE_CHECKING:
    from .._session import WorkSession


def trusted_download_url(
    value: object, hosts: Collection[str], subdomains: Collection[str]
) -> bool:
    """Match a complete HTTPS host or a subdomain on a DNS label boundary.

    Args:
        value: Link supplied by WeCom.
        hosts: Exact hosts.
        subdomains: Suffixes for which child hosts are allowed.

    Returns:
        Whether the link satisfies the resource's policy.
    """
    if not isinstance(value, str) or any(
        c.isspace() or ord(c) < 32 or c == "\\" for c in value
    ):
        return False
    try:
        url = httpx.URL(value)
    except (ValueError, httpx.InvalidURL):
        return False
    return bool(
        url.scheme == "https"
        and url.host
        and (url.host in hosts or any(url.host.endswith("." + s) for s in subdomains))
        and url.port is None
        and not url.userinfo
        and not url.fragment
    )


class Resource:
    """Bind an explicit resource to its caller.

    Attributes:
        BASE_URL: Only permitted API origin.
        client: Calling application or provider.
    """

    BASE_URL = "https://qyapi.weixin.qq.com/"

    def __init__(self, client: "WorkSession"):
        """Bind a caller without opening a connection.

        Args:
            client: Calling identity.
        """
        self.client = client

    @classmethod
    def _url(cls, path: str) -> httpx.URL:
        """Resolve a single rooted path.

        Args:
            path: API path relative to the declared host.

        Returns:
            URL on the configured origin.
        """
        if (
            not path.startswith("/")
            or path.startswith("//")
            or "#" in path
            or "\\" in path
            or any(ord(c) < 32 for c in path)
        ):
            raise ValueError("Expected a single rooted WeCom path")
        return httpx.URL(cls.BASE_URL.rstrip("/") + path)

    def _request(
        self,
        method: str,
        path: str,
        *,
        result_processor: Callable[[Any], ResultT],
        **options,
    ) -> ResultT:
        """Dispatch the synchronous request.

        Args:
            method: HTTP method.
            path: Relative path.
            result_processor: Parser determining the type of the validated response.
            **options: Resource policies and HTTP arguments.

        Returns:
            Validated result.
        """
        return cast(
            ResultT,
            self.client.request(
                method,
                path,
                api=type(self),
                result_processor=result_processor,
                **options,
            ),
        )

    async def _arequest(
        self,
        method: str,
        path: str,
        *,
        result_processor: Callable[[Any], ResultT],
        **options,
    ) -> ResultT:
        """Dispatch without blocking the event loop.

        Args:
            method: HTTP method.
            path: Relative path.
            result_processor: Parser determining the type of the validated response.
            **options: Resource policies and HTTP arguments.

        Returns:
            Validated result.
        """
        return cast(
            ResultT,
            await self.client.arequest(
                method,
                path,
                api=type(self),
                result_processor=result_processor,
                **options,
            ),
        )
