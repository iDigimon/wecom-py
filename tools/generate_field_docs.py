"""从请求模型的 Attributes 生成同步资源的关键字参数说明."""

import argparse
import ast
import inspect
import re
from importlib import import_module
from pathlib import Path
from typing import get_args, get_origin, get_type_hints

from typing_extensions import Required, Unpack, get_original_bases, is_typeddict

PACKAGE = Path(__file__).resolve().parents[1] / "src" / "wecom_py"


def descriptions(model: type) -> dict[str, str]:
    """读取模型及其父类的 Google 风格字段说明.

    Args:
        model: 声明关键字参数的 TypedDict。

    Returns:
        按 Python 字段名索引的说明，续行合并到对应字段。
    """
    result = {}
    for parent in get_original_bases(model):
        if is_typeddict(parent):
            result.update(descriptions(parent))
    section = (inspect.getdoc(model) or "").partition("\nAttributes:\n")[2]
    for name, text in re.findall(
        r"^    (\w+): ([^\n]+(?:\n        [^\n]+)*)", section.split("\n\n")[0], re.M
    ):
        result[name] = " ".join(line.strip() for line in text.splitlines())
    return result


def nested_help(annotation: object) -> str:
    """提示嵌套对象的协议键，复杂对象优先列出必填项.

    Args:
        annotation: 不含 Annotated 元数据的字段类型。

    Returns:
        常用键和列表元素提示，无固定对象结构时返回空字符串。
    """
    if get_origin(annotation) is Required:
        return nested_help(get_args(annotation)[0])
    if get_origin(annotation) is list:
        item = nested_help(get_args(annotation)[0])
        return "每项" + item if item else ""
    if not is_typeddict(annotation):
        return ""
    keys = list(get_type_hints(annotation))
    required = [key for key in keys if key in annotation.__required_keys__]
    if required:
        return f"须含 {'、'.join(required)}。"
    names = "、".join(keys[:3])
    more = " 等" if len(keys) > 3 else ""
    return f"可传 {names}{more}。"


def wrap_field(name: str, text: str) -> list[str]:
    """在中文标点后折行，避免拆开字段名、链接或代码示例.

    Args:
        name: 当前关键字名称。
        text: 字段的完整说明。

    Returns:
        适用于方法 Args 的条目，续行比字段名多缩进四格。
    """
    # The Args entry starts at column 13. Some IDEs show only the first line.
    lines = []
    prefix = f"    {name}: "
    line = prefix
    while len(line) + len(text) > 76:
        available = text[: 76 - len(line)]
        end = available.rfind("。")
        if end < 4:
            end = max(available.rfind(p) for p in "。，；、")
        if end < 4:
            break
        lines.append(line + text[: end + 1])
        text = text[end + 1 :].lstrip()
        line = "        "
    lines.append(line + text)
    return lines


def field_lines(model: type) -> list[str]:
    """按必填项优先、同组保持声明顺序的规则生成逐字段说明.

    Args:
        model: Unpack 指向的请求模型。

    Returns:
        可直接嵌入方法 Args 的源码行。

    Raises:
        ValueError: 模型缺少对应的属性说明。
    """
    docs = descriptions(model)
    fields = get_type_hints(model)
    required = model.__required_keys__
    header = f"**fields: {model.__name__} 定义的关键字参数。"
    if model.__optional_keys__:
        header += "除必填项和注明条件的字段外均可省略。"
    lines = [header]
    for name in sorted(fields, key=lambda key: key not in required):
        if not docs.get(name):
            raise ValueError(
                f"{model.__module__}.{model.__name__}.{name}: missing Attributes"
            )
        text = docs[name].removesuffix("，必填。").rstrip("。") + "。"
        if name in required:
            text = "必填。" + text
        nested = nested_help(fields[name])
        if nested and "例如 {" not in text and "例如 [{" not in text:
            text += nested
        text = text.replace("\\", "\\\\").replace('"""', '\\"\\"\\"')
        lines.extend(wrap_field(name, text))
    return lines


def render(path: Path) -> str:
    """只更新同步接口的 **fields 条目，保留方法说明、示例和实现.

    Args:
        path: 包内同步资源文件。

    Returns:
        补齐字段说明后的源码。

    Raises:
        ValueError: 找不到唯一的关键字参数条目。
    """
    source = path.read_text(encoding="utf-8")
    module = ".".join(path.relative_to(PACKAGE.parent).with_suffix("").parts)
    resource = import_module(module.removesuffix(".__init__"))
    lines = source.splitlines(keepends=True)
    for cls in reversed(ast.parse(source).body):
        if not isinstance(cls, ast.ClassDef):
            continue
        for method in reversed(cls.body):
            if not isinstance(method, ast.FunctionDef) or not method.args.kwarg:
                continue
            if method.args.kwarg.arg != "fields" or not ast.get_docstring(method):
                continue
            call = getattr(getattr(resource, cls.name), method.name)
            annotation = inspect.signature(call).parameters["fields"].annotation
            if get_origin(annotation) is not Unpack:
                continue
            (model,) = get_args(annotation)
            doc = method.body[0]
            start, end = doc.lineno - 1, doc.end_lineno
            block = "".join(lines[start:end])
            pattern = r"^( +)\*\*fields: [^\n]*(?:\n\1    [^\n]*)*"
            matches = list(re.finditer(pattern, block, re.M))
            if len(matches) != 1:
                raise ValueError(f"{path}:{method.lineno}: expected one **fields entry")
            (entry,) = matches
            replacement = "\n".join(entry[1] + line for line in field_lines(model))
            lines[start:end] = [
                block[: entry.start()] + replacement + block[entry.end() :]
            ]
    return "".join(lines)


def generate(check: bool = False) -> None:
    """同步字段文档或只读检查漂移.

    Args:
        check: 为真时仅报告需要重新生成的文件。

    Raises:
        SystemExit: 检查发现说明已过期。
    """
    changed = []
    for path in sorted((PACKAGE / "api").rglob("*.py")):
        updated = render(path)
        if updated != path.read_text(encoding="utf-8"):
            changed.append(str(path.relative_to(PACKAGE)))
            if not check:
                path.write_text(updated, encoding="utf-8")
    if check and changed:
        raise SystemExit(
            "Run tools/generate_field_docs.py to update " + ", ".join(changed)
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    generate(parser.parse_args().check)
