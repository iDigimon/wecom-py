"""Serialization of top-level WeCom TypedDict fields with explicit protocol aliases."""

from functools import lru_cache
from typing import Annotated, get_args, get_origin, get_type_hints

from pydantic import ConfigDict, TypeAdapter, ValidationError, with_config
from pydantic.fields import FieldInfo
from pydantic_core import PydanticCustomError
from typing_extensions import Required

from .core.models import JSONObject, validate_json_object


@lru_cache(maxsize=None)
def _wire_names(schema: type) -> dict[str, str]:
    """提取模型显式声明的协议别名.

    Args:
        schema: 声明业务字段及其协议别名的类型。

    Returns:
        Python 字段名到协议别名的映射。
    """
    names = {}
    for name, annotation in get_type_hints(schema, include_extras=True).items():
        if get_origin(annotation) is Required:
            (annotation,) = get_args(annotation)
        if get_origin(annotation) is Annotated:
            for metadata in get_args(annotation)[1:]:
                if isinstance(metadata, FieldInfo) and metadata.alias:
                    names[name] = metadata.alias
    return names


def wire_key(schema: type, name: str) -> str:
    """Return the protocol spelling of a declared Python field.

    Args:
        schema: 声明业务字段及其协议别名的类型。
        name: 字段或凭据名称。

    Returns:
        协议字段名，未声明别名时保留原名。
    """
    return _wire_names(schema).get(name, name)


@lru_cache(maxsize=None)
def _body_adapter(schema: type) -> TypeAdapter:
    """按请求结构缓存严格校验器.

    Args:
        schema: 声明业务字段及其协议别名的类型。

    Returns:
        对应字段结构的 Pydantic 校验器。
    """
    return TypeAdapter(with_config(ConfigDict(hide_input_in_errors=True))(schema))


def wire_body(
    schema: type, fields: JSONObject, *, required=(), any_of=()
) -> JSONObject:
    """Translate declared top-level keys and keep extra fields and nested data intact.

    Args:
        schema: 声明业务字段及其协议别名的类型。
        fields: 待校验的业务字段。
        required: 当前分支额外要求的字段。
        any_of: 必须至少提供一个值的候选字段。

    Returns:
        转换顶层别名并保留嵌套对象的 JSON 参数。
    """
    body = {}
    aliases = _wire_names(schema)
    for name, value in fields.items():
        key = aliases.get(name, name)
        if key in body and body[key] != value:
            raise ValueError(f"Values for {key} and its Python alias must match")
        body[key] = value
    errors = []
    for key in sorted(schema.__required_keys__.union(required)):
        wire_name = wire_key(schema, key)
        if wire_name not in body:
            errors.append({"type": "missing", "loc": (key,), "input": None})
        elif body[wire_name] is None:
            errors.append(
                {
                    "type": PydanticCustomError("null_field", "Field cannot be null"),
                    "loc": (key,),
                    "input": None,
                }
            )
    if any_of and all(body.get(wire_key(schema, key)) in (None, "") for key in any_of):
        errors.append(
            {
                "type": PydanticCustomError(
                    "missing_alternative",
                    "Provide at least one of {keys}",
                    {"keys": ", ".join(any_of)},
                ),
                "loc": (),
                "input": None,
            }
        )
    if errors:
        raise ValidationError.from_exception_data(
            schema.__name__, errors, hide_input=True
        )
    # Top-level aliases are resolved above. Nested dictionaries use protocol keys.
    _body_adapter(schema).validate_python(
        body, strict=True, by_alias=True, by_name=False
    )
    return validate_json_object(body)
