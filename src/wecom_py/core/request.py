"""Shared request fields and media types for WeCom APIs."""

from functools import wraps
from inspect import iscoroutinefunction
from io import TextIOBase
from typing import (
    Annotated,
    Any,
    Awaitable,
    BinaryIO,
    Callable,
    TypeVar,
    cast,
)

from pydantic import ConfigDict, PlainValidator, validate_call
from typing_extensions import ParamSpec

# Compile each public signature on first use. Preserve protocol types before signing.
validate_request = validate_call(
    config=ConfigDict(
        strict=True,
        hide_input_in_errors=True,
        arbitrary_types_allowed=True,
        defer_build=True,
    )
)


_Params = ParamSpec("_Params")
_Return = TypeVar("_Return")


def renamed_keywords(
    **aliases: str,
) -> Callable[[Callable[_Params, _Return]], Callable[_Params, _Return]]:
    """Accept former keyword names while exposing the current Python signature.

    Args:
        **aliases: 旧参数名到 Python 参数名的映射。

    Returns:
        可用于同步和异步方法的装饰器。
    """

    def decorate(method: Callable[_Params, _Return]) -> Callable[_Params, _Return]:
        """保留签名并适配协议关键字.

        Args:
            method: 待包装的资源方法。

        Returns:
            保留原始签名的调用函数。
        """

        @wraps(method)
        def call(*args, **kwargs):
            """校验重复关键字后调用原方法.

            Args:
                *args: 传递给底层调用的位置参数。
                **kwargs: 传递给底层调用的关键字参数。

            Returns:
                通过校验和结果处理后的业务数据。
            """
            for previous, current in aliases.items():
                if previous in kwargs:
                    if current in kwargs:
                        raise TypeError(f"Use only one of {current!r} and {previous!r}")
                    kwargs[current] = kwargs.pop(previous)
            return method(*args, **kwargs)

        if iscoroutinefunction(method):

            @wraps(method)
            async def async_call(*args, **kwargs):
                """等待完成关键字转换的调用.

                Args:
                    *args: 传递给底层调用的位置参数。
                    **kwargs: 传递给底层调用的关键字参数。

                Returns:
                    通过校验和结果处理后的业务数据。
                """
                return await cast(Awaitable[Any], call(*args, **kwargs))

            return cast(Callable[_Params, _Return], async_call)
        return call

    return decorate


def _readable_stream(value: Any) -> BinaryIO:
    """校验二进制流的可读性.

    Args:
        value: 待处理的值。

    Returns:
        原始二进制流。
    """
    if isinstance(value, TextIOBase) or not callable(getattr(value, "read", None)):
        raise ValueError("Expected a readable binary stream")
    return value


BinaryStream = Annotated[BinaryIO, PlainValidator(_readable_stream)]


def fields(**values: Any) -> dict[str, Any]:
    """Keep zero, false and empty collections when omitting optional fields.

    Args:
        **values: 待筛选的请求参数。

    Returns:
        省略 None 后的字段集合。
    """
    return {key: value for key, value in values.items() if value is not None}
