"""Check Google sections against the actual declarations, including private ones."""

import ast
import inspect
import re
from pathlib import Path
from typing import get_args

import pytest

from wecom_py._field_names import wire_key
from wecom_py.api.message import MessageAPI
from wecom_py.api.webhook import WebhookAPI
from wecom_py.models.message import MessageType, SendBody

ROOT = Path(__file__).resolve().parents[1]
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)


def signatures(node):
    """List parameter names in call order.

    Args:
        node: Function declaration.

    Returns:
        Documented names including variadic prefixes.
    """
    args = node.args
    names = [a.arg for a in args.posonlyargs + args.args]
    if names and names[0] in ("self", "cls"):
        names.pop(0)
    if args.vararg:
        names.append("*" + args.vararg.arg)
    names.extend(a.arg for a in args.kwonlyargs)
    if args.kwarg:
        names.append("**" + args.kwarg.arg)
    return names


def local_nodes(node):
    """Visit statements without attributing nested returns to the caller.

    Args:
        node: Syntax node to traverse.

    Yields:
        Nodes within the current execution scope.
    """
    for child in ast.iter_child_nodes(node):
        if isinstance(child, (*FUNCTIONS, ast.Lambda, ast.ClassDef)):
            continue
        yield child
        yield from local_nodes(child)


def attributes(declaration):
    """Find properties, model fields and public instance attributes.

    Args:
        declaration: Class definition.

    Returns:
        Public attribute names declared by this class.
    """
    fields = set()
    for n in declaration.body:
        if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
            fields.add(n.target.id)
        if isinstance(n, ast.Assign):
            fields.update(t.id for t in n.targets if isinstance(t, ast.Name))
        if isinstance(n, FUNCTIONS):
            if any(ast.unparse(d) == "property" for d in n.decorator_list):
                fields.add(n.name)
            fields.update(
                a.attr
                for a in local_nodes(n)
                if isinstance(a, ast.Attribute)
                and isinstance(a.ctx, ast.Store)
                and isinstance(a.value, ast.Name)
                and a.value.id == "self"
            )
    return {name for name in fields if not name.startswith("_")}


def audit(node):
    """Check one declaration, beyond Ruff's Google convention.

    Args:
        node: Module, class or function.

    Raises:
        AssertionError: A required section or description is missing.
    """
    if isinstance(node, FUNCTIONS) and any(
        ast.unparse(d) in ("overload", "typing.overload") for d in node.decorator_list
    ):
        return
    doc = ast.get_docstring(node)
    assert doc and doc.splitlines()[0].endswith("."), "missing docstring or period"
    assert len(doc.splitlines()) == 1 or doc.splitlines()[1] == "", "missing blank line"
    assert not re.search(r"^:(param|type|returns?|rtype)\b", doc, re.M)
    sections = {}
    for name, body in re.findall(
        r"^(Args|Attributes|Returns|Yields|Raises):\n((?:    [^\n]+(?:\n|$))*)",
        doc,
        re.M,
    ):
        assert name not in sections and body.strip(), name
        entries = re.findall(r"^    ([*\w]+):\s+\S", body, re.M)
        sections[name] = entries
        if name in ("Returns", "Yields"):
            assert body.strip() not in ("返回协程", "返回协程。", "协程。", "...")
    if isinstance(node, ast.ClassDef):
        assert attributes(node) <= set(sections.get("Attributes", [])), "Attributes"
    if isinstance(node, FUNCTIONS):
        assert signatures(node) == sections.get("Args", []), "Args"
        scoped = list(local_nodes(node))
        if any(isinstance(n, (ast.Yield, ast.YieldFrom)) for n in scoped):
            assert "Yields" in sections
        elif (node.returns and ast.unparse(node.returns) != "None") or any(
            isinstance(n, ast.Return) and n.value and ast.unparse(n.value) != "None"
            for n in scoped
        ):
            assert "Returns" in sections


def test_docs():
    """Report all missing sections with the file and declaration location."""
    failures = []
    for folder in ("wecom_py", "tools", "tests", "examples", ".github/scripts"):
        for path in sorted((ROOT / folder).rglob("*.py")):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, (ast.Module, ast.ClassDef, *FUNCTIONS)):
                    try:
                        audit(node)
                    except AssertionError as exc:
                        failures.append(
                            f"{path.relative_to(ROOT)}:{getattr(node, 'lineno', 1)} {getattr(node, 'name', 'module')}: {exc}"
                        )
    assert not failures, "\n".join(failures)


@pytest.mark.parametrize(
    "source",
    [
        "def _hidden(): pass",
        "class Model:\n    x: int\n",
        'class Model:\n    """Model."""\n    x: int',
        'def f(x):\n    """Missing argument."""',
        'def f():\n    """Missing return."""\n    return 1',
        'async def f():\n    """Missing yield."""\n    yield 1',
        '"""Question?"""',
        '"""Bang!"""',
        '"""中文。"""',
        '"""Missing period"""',
        'def f():\n    """A.\\n\\nReturns:\\n    返回协程。"""\n    return 1',
    ],
)
def test_invalid_docs(source):
    """Reject a malformed example without importing it.

    Args:
        source: Invalid declaration as text.
    """
    tree = ast.parse(source)
    with pytest.raises(AssertionError):
        audit(tree if isinstance(tree.body[0], ast.Expr) else tree.body[0])


def test_message_parameter_help():
    """Keep conditions, aliases and concrete payload examples visible at the call."""
    doc = inspect.getdoc(MessageAPI.send)
    assert 'text: msg_type 为 "text" 时必填。' in doc
    assert '{"content": "你好"}' in doc
    assert "to_user、to_party、to_tag" in doc
    assert "单位为秒" in doc
    assert "协议字段 agentid" in doc
    assert "base64、md5" in inspect.getdoc(WebhookAPI.send)
    keys = {wire_key(SendBody, key): key for key in SendBody.__annotations__}
    for kind in get_args(MessageType):
        assert f'{keys[kind]}: msg_type 为 "{kind}" 时必填。' in doc
