"""Bind typed parsers to validated response bodies."""

from typing import Callable, TypeVar, Union

from .models import BaseResponse

ResultT = TypeVar("ResultT")
ResponseT = TypeVar("ResponseT", bound=BaseResponse)


def response_parser(model_class: type[ResponseT]) -> Callable[[object], ResponseT]:
    """Build a parser for a structured response.

    Args:
        model_class: Pydantic response model.

    Returns:
        Callable that validates the decoded object.
    """
    return model_class.model_validate


def media_response_parser(
    model_class: type[ResponseT],
) -> Callable[[object], Union[bytes, ResponseT]]:
    """Support JSON and binary variants of a download.

    Args:
        model_class: Response model for the JSON variant.

    Returns:
        Parser preserving raw bytes.
    """

    def parse(data: object) -> Union[bytes, ResponseT]:
        """Parse a single payload.

        Args:
            data: Decoded content.

        Returns:
            Raw bytes or the validated response.
        """
        return data if isinstance(data, bytes) else model_class.model_validate(data)

    return parse
