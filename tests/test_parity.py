"""Check the public surface without using docstrings for discovery."""

import ast
import inspect
import json
import re
import subprocess
import sys
from importlib import import_module
from pathlib import Path
from typing import get_args, get_origin, get_type_hints

import pytest
from typing_extensions import Unpack

from wecom_py import Client, ProviderClient, ThirdPartyClient
from wecom_py.models.pay_tool import OrderIdBody

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "wecom_py"


def discover(folder):
    """Collect every public resource declaration, including overload signatures.

    Args:
        folder: Synchronous or asynchronous resource tree.

    Returns:
        Map of corresponding resource names to AST definitions.
    """
    result = {}
    for path in sorted(folder.rglob("*.py")):
        module = ".".join(path.relative_to(folder).with_suffix("").parts).removesuffix(
            ".__init__"
        )
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for cls in tree.body:
            if not isinstance(cls, ast.ClassDef):
                continue
            for node in cls.body:
                if isinstance(
                    node, (ast.FunctionDef, ast.AsyncFunctionDef)
                ) and not node.name.startswith("_"):
                    key = f"api.{module}.{cls.name}.{node.name}"
                    result.setdefault(key, []).append(node)
    return result


def check_header(doc, name):
    """Enforce exact protocol spelling and the Chinese purpose line.

    Args:
        doc: Cleaned endpoint docstring.
        name: Inventory protocol name.
    """
    assert doc and doc.startswith(f"接口英文名：{name}.\n\n该接口用于")


@pytest.mark.parametrize(
    "bad",
    [
        "",
        "接口英文名：get\n\n该接口用于测试。",
        "接口英文名：GET.\n\n该接口用于测试。",
        "接口英文名：get.\n\n用途。",
    ],
)
def test_invalid_header(bad):
    """Prove that malformed or missing headers fail.

    Args:
        bad: An intentionally invalid example.
    """
    with pytest.raises(AssertionError):
        check_header(bad, "get")


def check_fields(doc, model):
    """Check the **fields entry independently of the documentation generator.

    Args:
        doc: Cleaned public method docstring.
        model: TypedDict used in the Unpack annotation.

    Raises:
        AssertionError: A field is absent, duplicated, stale or marked incorrectly.
    """
    args = doc.partition("\nArgs:\n")[2].split("\n\n", 1)[0]
    header, _, entries = args.partition("    **fields: ")[2].partition("\n")
    assert header.startswith(model.__name__ + " ")
    items = re.findall(r"^        (\w+): (\S[^\n]*)", entries, re.M)
    assert len(items) == len(dict(items))
    assert set(dict(items)) == set(get_type_hints(model))
    for name, text in items:
        assert text.startswith("必填。") == (name in model.__required_keys__), name
        assert text.removeprefix("必填。").strip(" 。"), name


@pytest.mark.parametrize(
    ("before", "after"),
    [
        ("nonce_str: 随机串。", ""),
        ("ts: 时间戳。", "ts: 时间戳。\n        ts: 重复。"),
        ("ts: 时间戳。", "timestamp: 时间戳。"),
        ("必填。订单号。", "订单号。"),
        ("必填。订单号。", "必填。"),
        ("ts: 时间戳。", "ts: 必填。时间戳。"),
        ("OrderIdBody", "OtherBody"),
    ],
)
def test_invalid_fields(before, after):
    """Catch documentation drift including inherited optional arguments.

    Args:
        before: Original description.
        after: Broken replacement.
    """
    doc = """Example.

Args:
    **fields: OrderIdBody 定义的关键字参数。
        order_id: 必填。订单号。
        nonce_str: 随机串。
        ts: 时间戳。
"""
    check_fields(doc, OrderIdBody)
    with pytest.raises(AssertionError):
        check_fields(doc.replace(before, after), OrderIdBody)


def test_resources():
    """Verify complete API parity and public metadata independently of routing."""
    sync = discover(SOURCE / "api")
    aio = discover(SOURCE / "aio_api")
    rows = [
        json.loads(s)
        for s in (ROOT / "tests/fixtures/contracts.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
    ]
    inventory = {r["resource"]: r for r in rows}
    assert len(inventory) == len(rows)
    assert set(sync) == set(aio) == set(inventory)
    for key, methods in sync.items():
        row = inventory[key]
        assert len(methods) == len(aio[key])
        for left, right in zip(methods, aio[key]):
            assert isinstance(left, ast.FunctionDef) and isinstance(
                right, ast.AsyncFunctionDef
            )
            assert ast.dump(left.args) == ast.dump(right.args)
            assert ast.dump(left.returns) == ast.dump(right.returns)
            assert ast.get_docstring(left) == ast.get_docstring(right)
        doc = ast.get_docstring(methods[-1])
        check_header(doc, row["official_name"])
        assert row["source_url"] in doc
        assert row["conditions"] in doc
        assert ast.unparse(methods[-1].returns) == row["response"]
        module, cls, method = key.rsplit(".", 2)
        subject = module.rsplit(".", 1)[-1]
        assert cls == "".join(word.capitalize() for word in subject.split("_")) + "API"
        assert not re.fullmatch(r"get|list|batch|cgi_bin|v\d+", subject), key
        assert method not in {"token", "quota", "statistic"}, key
        resource = getattr(import_module("wecom_py." + module), cls)
        counterpart = getattr(import_module("wecom_py.aio_" + module), cls)
        a = getattr(resource, method)
        b = getattr(counterpart, method)
        assert not inspect.iscoroutinefunction(a) and inspect.iscoroutinefunction(b)
        assert inspect.signature(a) == inspect.signature(b)
        assert inspect.getdoc(a) == inspect.getdoc(b) == doc
        assert inspect.getdoc(resource) == inspect.getdoc(counterpart)
        fields = inspect.signature(a).parameters.get("fields")
        if fields and get_origin(fields.annotation) is Unpack:
            (model,) = get_args(fields.annotation)
            check_fields(doc, model)


def test_index_sources():
    """Verify every HTTP row against its contract and runtime implementation."""
    records = {
        row["resource"].removeprefix("api."): row
        for row in map(
            json.loads,
            (ROOT / "tests/fixtures/contracts.jsonl")
            .read_text(encoding="utf-8")
            .splitlines(),
        )
    }
    index = (ROOT / "API.md").read_text(encoding="utf-8")
    roles = {"self-built": "自建", "customized": "代开发", "third-party": "第三方"}
    section = ""
    for line in index.splitlines():
        if line.startswith(("### ", "#### ")):
            section = line.split(maxsplit=1)[1]
        if not re.search(r"`(?:GET|POST) /cgi-bin/", line):
            continue
        docs, resource, auth, denied, result, request = line[2:-2].split(" | ")
        name = resource.split("`")[1]
        row = records.pop(name)
        module, cls, method = name.rsplit(".", 2)
        assert section == module
        owner = getattr(import_module("wecom_py.api." + module), cls)
        implementation = inspect.unwrap(getattr(owner, method))
        path = implementation.__module__.replace(".", "/") + ".py"
        lines, first = inspect.getsourcelines(implementation)
        number = next(
            n
            for n, text in enumerate(lines, first)
            if text.lstrip().startswith(f"def {method}(")
        )
        assert resource == f"[`{name}`]({path}#L{number})"
        assert auth == row["auth"]
        assert denied == ("、".join(roles[key] for key in row["unsupported"]) or "—")
        assert request == f"`{row['method']} {row['path']}`"
        assert f"[{row['title']}]({row['source_url']})" in docs
        for label, page in row.get("related_docs", {}).items():
            url = f"https://developer.work.weixin.qq.com/document/path/{page}"
            assert f"[{label}]({url})" in docs
            assert url in inspect.getdoc(implementation)

        annotation = get_type_hints(implementation)["return"]
        if annotation is bytes:
            assert result == "`bytes`"
            continue
        choices = get_args(annotation) or (annotation,)
        (model,) = [choice for choice in choices if choice is not bytes]
        path = model.__module__.replace(".", "/") + ".py"
        prefix = f"[`{row['response']}`]({path}#L"
        assert result.startswith(prefix) and result.endswith(")")
        number = int(result[len(prefix) : -1])
        source = (ROOT / path).read_text(encoding="utf-8").splitlines()
        assert re.match(rf"class {model.__name__}\b", source[number - 1])
    assert not records


def test_list_operations():
    """Keep list operations on their business resource with their original names."""
    for package in ("api", "aio_api"):
        user = import_module(f"wecom_py.{package}.user").UserAPI
        for name in ("list", "list_id", "simple_list", "list_member_auth"):
            assert callable(getattr(user, name))
        product = import_module(
            f"wecom_py.{package}.external_contact.product"
        ).ProductAPI
        for name in (
            "add_product_album",
            "get_product_album",
            "get_product_album_list",
            "update_product_album",
            "delete_product_album",
        ):
            assert callable(getattr(product, name))


@pytest.mark.parametrize(
    ("client", "name"),
    [
        (Client, "get_access_token"),
        (ThirdPartyClient, "get_access_token"),
        (ThirdPartyClient, "get_suite_access_token"),
        (ProviderClient, "get_provider_access_token"),
    ],
)
def test_token_methods(client, name):
    """Compare the hand-written token convenience pairs.

    Args:
        client: Client class.
        name: Synchronous method.
    """
    sync = getattr(client, name)
    aio = getattr(client, "a" + name)
    assert inspect.iscoroutinefunction(aio)
    assert inspect.signature(sync) == inspect.signature(aio)
    assert inspect.getdoc(sync) == inspect.getdoc(aio)


@pytest.mark.parametrize(
    "script", ["generate_field_docs.py", "generate_aio_api.py", "generate_api_index.py"]
)
def test_deterministic(script):
    """Check generated field docs, asynchronous resources and the API index.

    Args:
        script: Generator with a read-only check mode.
    """
    subprocess.run(
        [sys.executable, str(ROOT / "tools" / script), "--check"], check=True
    )
