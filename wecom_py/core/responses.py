"""Bind typed parsers to validated response bodies."""

from typing import Callable, TypeVar, Union

from .models import BaseResponse

ResultT = TypeVar("ResultT")
ResponseT = TypeVar("ResponseT", bound=BaseResponse)


def _preserve_extensions(result: BaseResponse, data: object) -> None:
    """清除与扩展同名但实际未返回的协议字段标记.

    Args:
        result: 已按协议别名校验的响应或其嵌套模型。
        data: 对应的原始 JSON 对象。
    """
    if not isinstance(data, dict):
        return
    fields = type(result).model_fields
    # Pydantic 将扩展键也计入 fields_set。例如只有 user_id 的响应会
    # 额外导出 userid=None。显式返回 userid 时（包括 null）必须保留。
    for key in result.model_extra or ():
        field = fields.get(key)
        if field and field.alias and field.alias not in data:
            result.model_fields_set.discard(key)
    for key in result.model_fields_set:
        if key not in fields:
            continue
        value = getattr(result, key)
        if isinstance(value, BaseResponse):
            _preserve_extensions(value, data.get(fields[key].alias or key))
        elif isinstance(value, list):
            original = data.get(fields[key].alias or key)
            if isinstance(original, list):
                for item, raw in zip(value, original):
                    if isinstance(item, BaseResponse):
                        _preserve_extensions(item, raw)


def response_parser(model_class: type[ResponseT]) -> Callable[[object], ResponseT]:
    """Build a parser for a structured response.

    Args:
        model_class: Pydantic response model.

    Returns:
        Callable that validates the decoded object.
    """

    def parse(data: object) -> ResponseT:
        """Bind only wire names, including inside nested response models.

        Args:
            data: Decoded business payload.

        Returns:
            Validated response with original extension keys.
        """
        result = model_class.model_validate(data, by_alias=True, by_name=False)
        _preserve_extensions(result, data)
        return result

    return parse


def media_response_parser(
    model_class: type[ResponseT],
) -> Callable[[object], Union[bytes, ResponseT]]:
    """Support JSON and binary variants of a download.

    Args:
        model_class: Response model for the JSON variant.

    Returns:
        Parser preserving raw bytes.
    """
    parse_json = response_parser(model_class)

    def parse(data: object) -> Union[bytes, ResponseT]:
        """Parse a single payload.

        Args:
            data: Decoded content.

        Returns:
            Raw bytes or the validated response.
        """
        return data if isinstance(data, bytes) else parse_json(data)

    return parse
