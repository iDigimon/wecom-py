"""受限的 XML 和 JSON 回调解析，保留重复节点的值和原始顺序."""

import json
import re
from typing import Any, Union
from xml.etree.ElementTree import Element, ParseError, SubElement, tostring

from defusedxml import ElementTree
from defusedxml.common import DefusedXmlException

from wecom_py.exceptions import CallbackFormatError

from ._crypto import MAX_BYTES

Body = Union[str, bytes]
Fields = dict[str, Any]


def as_bytes(body: Body) -> bytes:
    """将 UTF-8 正文转换为有长度限制的字节.

    Args:
        body: 请求体或回复明文。

    Returns:
        非空报文。
    """
    if isinstance(body, str):
        body = body.encode("utf-8")
    if not isinstance(body, bytes) or not body or len(body) > MAX_BYTES:
        raise CallbackFormatError("Invalid callback body size")
    return body


def _xml(node: Element, depth: int) -> Any:
    """将同名兄弟节点收集成列表.

    Args:
        node: 当前节点。
        depth: 当前深度。

    Returns:
        文本或按原字段名组织的对象。
    """
    if depth > 32 or node.attrib or "}" in node.tag:
        raise ValueError
    if not len(node):
        return node.text or ""
    if (node.text or "").strip():
        raise ValueError
    fields: Fields = {}
    for child in node:
        if (child.tail or "").strip():
            raise ValueError
        value = _xml(child, depth + 1)
        name = child.tag
        if name in fields:
            if not isinstance(fields[name], list):
                fields[name] = [fields[name]]
            fields[name].append(value)
        else:
            fields[name] = value
    return fields


def _pairs(pairs: list[tuple[str, Any]]) -> Fields:
    """拒绝 JSON 对象的重复键.

    Args:
        pairs: 对象的键值对。

    Returns:
        无重复键的对象。
    """
    values = dict(pairs)
    if len(values) != len(pairs):
        raise ValueError
    return values


def _check_json(value: Any, depth: int = 0) -> None:
    """限制 JSON 层数并拒绝非标准数值.

    Args:
        value: 当前值。
        depth: 当前层数。
    """
    if (
        depth > 32
        or isinstance(value, float)
        and not (-float("inf") < value < float("inf"))
    ):
        raise ValueError
    if isinstance(value, (dict, list)):
        for item in value.values() if isinstance(value, dict) else value:
            _check_json(item, depth + 1)


def parse(body: Body, *, json_body: bool = False) -> Fields:
    """按端点固定的报文格式解析对象.

    Args:
        body: 外层请求体或解密后的明文。
        json_body: 是否使用型号票据的 JSON 协议。

    Returns:
        保留协议拼写的对象。

    Raises:
        CallbackFormatError: 非法格式、危险 XML 或报文超限。
    """
    try:
        data = as_bytes(body).decode("utf-8")
        if json_body:
            result = json.loads(data, object_pairs_hook=_pairs)
            _check_json(result)
        else:
            root = ElementTree.fromstring(
                data, forbid_dtd=True, forbid_entities=True, forbid_external=True
            )
            if root.tag != "xml":
                raise ValueError
            result = _xml(root, 0)
        if not isinstance(result, dict) or not result:
            raise ValueError
        return result
    except (ValueError, ParseError, DefusedXmlException, RecursionError, OverflowError):
        raise CallbackFormatError("Invalid callback body") from None


def _append(node: Element, fields: Fields) -> None:
    """序列化被动回复的嵌套结构和重复节点.

    Args:
        node: 父节点。
        fields: 按协议拼写的字段。
    """
    for key, value in fields.items():
        if not re.fullmatch("[A-Za-z_][A-Za-z_0-9]*", key):
            raise CallbackFormatError("Invalid reply field")
        for part in value if isinstance(value, list) else [value]:
            child = SubElement(node, key)
            if isinstance(part, dict):
                _append(child, part)
            else:
                child.text = str(part).lower() if isinstance(part, bool) else str(part)
                if re.search(
                    r"[^\x09\x0a\x0d\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]",
                    child.text,
                ):
                    raise CallbackFormatError("Invalid XML text")


def xml_bytes(fields: Fields) -> bytes:
    """用 XML 转义规则生成回复.

    Args:
        fields: 按协议名称组织的字段。

    Returns:
        UTF-8 编码的 XML。
    """
    node = Element("xml")
    _append(node, fields)
    return tostring(node, encoding="utf-8")
