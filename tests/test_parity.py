"""Check the public surface without using docstrings for discovery."""

import ast
import inspect
import json
import subprocess
import sys
from importlib import import_module
from pathlib import Path

import pytest

from wecom_py import Client, WorkProviderClient, WorkThirdPartyClient

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src/wecom_py"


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
        resource = getattr(import_module("wecom_py." + module), cls)
        counterpart = getattr(import_module("wecom_py.aio_" + module), cls)
        a = getattr(resource, method)
        b = getattr(counterpart, method)
        assert not inspect.iscoroutinefunction(a) and inspect.iscoroutinefunction(b)
        assert inspect.signature(a) == inspect.signature(b)
        assert inspect.getdoc(a) == inspect.getdoc(b) == doc
        assert inspect.getdoc(resource) == inspect.getdoc(counterpart)


@pytest.mark.parametrize(
    ("client", "name"),
    [
        (Client, "get_access_token"),
        (WorkThirdPartyClient, "get_access_token"),
        (WorkThirdPartyClient, "get_suite_access_token"),
        (WorkProviderClient, "get_provider_access_token"),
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


@pytest.mark.parametrize("script", ["generate_api_index.py", "generate_aio_api.py"])
def test_deterministic(script):
    """Compare a freshly generated tree and index against the working copy.

    Args:
        script: Generator with a read-only check mode.
    """
    subprocess.run(
        [sys.executable, str(ROOT / "tools" / script), "--check"], check=True
    )
