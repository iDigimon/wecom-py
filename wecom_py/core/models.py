"""Shared data validation and wire serialization for WeCom."""

from datetime import date
from typing import Annotated, Literal, Optional, TypeVar, Union

from pydantic import (
    AfterValidator,
    BaseModel,
    BeforeValidator,
    ConfigDict,
    Field,
    JsonValue,
    StrictInt,
    TypeAdapter,
    with_config,
)
from typing_extensions import TypedDict

JSONValue = JsonValue
JSONObject = dict[str, JSONValue]

# Literal[0, 1] alone also matches False, True and integral floats in Pydantic.
_Choice = TypeVar("_Choice", bound=int)
IntOption = Annotated[_Choice, BeforeValidator(TypeAdapter(StrictInt).validate_python)]
BinaryFlag = IntOption[Literal[0, 1]]
UInt32 = Annotated[int, Field(ge=0, le=2**32 - 1)]
UInt64 = Annotated[int, Field(ge=0, le=2**64 - 1)]

validate_json_object = TypeAdapter(
    JSONObject,
    config=ConfigDict(strict=True, allow_inf_nan=False, hide_input_in_errors=True),
).validate_python


@with_config(ConfigDict(extra="allow", strict=True))
class RequestFields(TypedDict, total=False):
    """Declare typed members of an extensible nested object."""


def max_utf8_bytes(limit: int) -> AfterValidator:
    """Constrain encoded size without changing the input text.

    Args:
        limit: Maximum number of UTF-8 bytes.

    Returns:
        A validator for an annotated string.
    """

    def validate(value: str) -> str:
        """Validate a single string.

        Args:
            value: Original string.

        Returns:
            Unchanged string within the byte budget.
        """
        if len(value.encode("utf-8")) > limit:
            raise ValueError(f"Expected at most {limit} UTF-8 bytes")
        return value

    return AfterValidator(validate)


def _date(value: str) -> str:
    """Check that a calendar date exists.

    Args:
        value: ISO date.

    Returns:
        Original protocol date.
    """
    date.fromisoformat(value)
    return value


ISODateString = Annotated[
    str, Field(pattern=r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$"), AfterValidator(_date)
]


class BaseRequest(BaseModel):
    """Validate model fields strictly and serialize their protocol aliases.

    Attributes:
        model_config: Validation and field naming rules.
    """

    model_config = ConfigDict(
        validate_by_name=True,
        strict=True,
        extra="forbid",
        allow_inf_nan=False,
        hide_input_in_errors=True,
        defer_build=True,
    )

    def to_payload(self) -> JSONObject:
        """Export query or body fields.

        Returns:
            Aliased JSON data with absent optional values omitted.
        """
        return self.model_dump(mode="json", by_alias=True, exclude_none=True)


class BaseResponse(BaseModel):
    """Preserve unknown response fields.

    Attributes:
        model_config: Protocol aliases and extension handling.
    """

    model_config = ConfigDict(
        validate_by_name=True,
        extra="allow",
        hide_input_in_errors=True,
        serialize_by_alias=True,
        defer_build=True,
    )


class StatusResponse(BaseResponse):
    """Represent the common status envelope.

    Attributes:
        err_code: Business status from errcode, zero on success.
        err_msg: Service explanation from errmsg.
    """

    err_code: Optional[Union[int, str]] = Field(None, alias="errcode")
    err_msg: Optional[str] = Field(None, alias="errmsg")


class AccessTokenResponse(BaseResponse):
    """Represent an enterprise credential.

    Attributes:
        access_token: Token issued to the application.
        expires_in: Lifetime in seconds.
    """

    access_token: str = Field(min_length=1, strict=True)
    expires_in: int = Field(gt=0, strict=True)
