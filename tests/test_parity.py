"""Check the public surface without using docstrings for discovery."""

import ast
import asyncio
import inspect
import json
import re
import subprocess
import sys
from collections import defaultdict
from importlib import import_module
from operator import attrgetter
from pathlib import Path
from typing import get_args, get_origin, get_type_hints

import pytest
from typing_extensions import Unpack

from wecom_py import (
    AsyncClient,
    AsyncCustomizedClient,
    AsyncProviderClient,
    AsyncThirdPartyClient,
    Client,
    CustomizedClient,
    ProviderClient,
    ThirdPartyClient,
)
from wecom_py import async_client as async_sdk
from wecom_py import client as sdk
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


def model_link(model, label):
    """Find the actual response declaration referenced by the public index.

    Args:
        model: Runtime response class.
        label: Type expression shown in the index.

    Returns:
        Markdown link targeting the class declaration.
    """
    path = model.__module__.replace(".", "/") + ".py"
    lines, first = inspect.getsourcelines(model)
    number = next(
        n
        for n, line in enumerate(lines, first)
        if re.match(rf"class {model.__name__}\b", line)
    )
    return f"[`{label}`]({path}#L{number})"


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("roles", ["bot"]),
        ("method", "POST"),
        ("credential", "provider"),
        ("token_param", "provider_access_token"),
        ("retry", False),
        ("resource", "api.user.UserAPI.list"),
    ],
)
def test_index_rejects_policy_drift(field, value):
    """Require an independent check of each routing decision before indexing.

    Args:
        field: Mutated contract field.
        value: Incorrect value for the member lookup.
    """
    from tools.generate_api_index import CONTRACTS, check_routes, load

    rows = load(CONTRACTS)
    member = next(row for row in rows if row["id"] == "user.get")
    assert member[field] != value
    member[field] = value
    with pytest.raises(ValueError, match=rf"user\.get.*{field}"):
        check_routes(rows)


def clients(module):
    """Construct all public identities without requesting any credentials.

    Args:
        module: Synchronous or asynchronous public client module.

    Returns:
        Clients for each identity in the independent contract inventory.
    """
    name = "Async" if module is async_sdk else ""
    app_type = getattr(module, name + "Client")
    app = app_type(corp_id="corp", secret="app")
    suite = getattr(module, name + "ThirdPartyClient")(
        suite_id="suite", suite_secret="secret", suite_ticket="ticket"
    )
    hardware = getattr(module, name + "HardwareClient")(
        model_id="model", model_secret="secret", model_ticket="ticket"
    )
    custom = getattr(module, name + "CustomizedClient")(
        corp_id="corp", permanent_code="grant"
    )
    return {
        "self-built": app,
        "customized": custom,
        "contacts": app_type.for_contact_sync(corp_id="corp", secret="directory"),
        "suite": suite,
        "third-party": suite.for_corp(auth_corp_id="tenant", permanent_code="grant"),
        "provider": getattr(module, name + "ProviderClient")(
            corp_id="provider", provider_secret="secret"
        ),
        "bot": getattr(module, name + "BotClient")(bot_id="bot", secret="secret"),
        "hardware": hardware,
        "device": hardware.for_device(device_sn="serial", device_secret="secret"),
        "downstream": app.for_downstream(corp_id="child", agent_id=1),
        "customized-downstream": custom.for_downstream(corp_id="child", agent_id=1),
    }


def public_path(resource):
    """Resolve a resource declaration to the path seen by its caller.

    Args:
        resource: Fully qualified resource method from a contract.

    Returns:
        Public path components including the method name.
    """
    path, _, method = resource.rsplit(".", 2)
    parts = path.split(".")[1:]
    if len(parts) >= 2 and parts[-1] == parts[-2]:
        parts.pop()
    return (*parts, method)


def check_discovery(records, sync, aio):
    """Compare both modes' discoverable names before binding any methods.

    Args:
        records: Independent contracts defining the allowed identities.
        sync: Synchronous clients keyed by identity.
        aio: Asynchronous clients keyed by identity.
    """
    expected = defaultdict(set)
    roots = set()
    for row in records:
        parts = public_path(row["resource"])
        roots.add(parts[0])
        for role in row["roles"]:
            for index, name in enumerate(parts):
                expected[role, parts[:index]].add(name)
    for (role, prefix), names in expected.items():
        for app in (sync[role], aio[role]):
            view = attrgetter(".".join(prefix))(app) if prefix else app
            public = {n for n in dir(view) if not n.startswith("_")}
            if not prefix:
                # A client also exposes lifecycle, callback and credential helpers.
                assert {
                    n for n in object.__dir__(app) if not n.startswith("_")
                } <= public
                public &= roots
            assert public == names, (role, prefix)


def test_public_signatures():
    """Check every role's visible methods against both the source and its contract."""
    sync, aio = clients(sdk), clients(async_sdk)
    rows = (ROOT / "tests/fixtures/contracts.jsonl").read_text(encoding="utf-8")
    try:
        records = list(map(json.loads, rows.splitlines()))
        check_discovery(records, sync, aio)
        for row in records:
            path, cls, method = row["resource"].rsplit(".", 2)
            module = import_module("wecom_py." + path)
            source = getattr(getattr(module, cls), method)
            signature = inspect.signature(source)
            fields = tuple(signature.parameters.values())[1:]
            resolve = attrgetter(".".join(public_path(row["resource"])))
            for role in row["roles"]:
                left, right = resolve(sync[role]), resolve(aio[role])
                target = row.get("result_variants", {}).get(role)
                result = signature.return_annotation
                if target:
                    result = getattr(import_module(result.__module__), target)
                expected = signature.replace(
                    parameters=fields, return_annotation=result
                )
                assert not inspect.iscoroutinefunction(left), (row["id"], role)
                assert inspect.iscoroutinefunction(right), (row["id"], role)
                assert (
                    inspect.signature(left) == inspect.signature(right) == expected
                ), (row["id"], role)
                assert (
                    inspect.getdoc(left)
                    == inspect.getdoc(right)
                    == inspect.getdoc(source)
                )
    finally:
        for instance in reversed(list(sync.values())):
            instance.close()

        async def cleanup():
            """Close the asynchronous scopes before their owners."""
            for instance in reversed(list(aio.values())):
                await instance.aclose()

        asyncio.run(cleanup())


def test_index_sources():
    """Verify every HTTP row against its contract and runtime implementation."""
    records = {
        f"{row['method']} {row['path']}": row
        for row in map(
            json.loads,
            (ROOT / "tests/fixtures/contracts.jsonl")
            .read_text(encoding="utf-8")
            .splitlines(),
        )
    }
    index = (ROOT / "API.md").read_text(encoding="utf-8")
    roles = {
        "self-built": "自建",
        "customized": "代开发",
        "third-party": "授权企业",
        "suite": "套件",
        "contacts": "通讯录同步",
        "provider": "服务商",
        "hardware": "型号",
        "device": "设备",
        "bot": "智能机器人",
        "downstream": "自建下游",
        "customized-downstream": "代开发下游",
    }
    paths = set()
    section = ""
    for line in index.splitlines():
        if line.startswith(("### ", "#### ")):
            section = line.split(maxsplit=1)[1]
        if not re.search(r"`(?:GET|POST) /cgi-bin/", line):
            continue
        docs, resource, auth, allowed, result, request = line[2:-2].split(" | ")
        row = records.pop(request.strip("`"))
        module, cls, method = row["resource"].rsplit(".", 2)
        relative = module.removeprefix("api.")
        parent, _, leaf = relative.rpartition(".")
        expected = parent if parent and parent.split(".")[-1] == leaf else relative
        assert section == expected
        name = f"{section}.{method}"
        assert name not in paths
        paths.add(name)
        owner = getattr(import_module("wecom_py." + module), cls)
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
        assert allowed == "、".join(roles[key] for key in row["roles"])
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
        variants = row.get("result_variants", {})
        if variants:
            entries = []
            for role in row["roles"]:
                target = variants.get(role, row["response"])
                variant = getattr(import_module(model.__module__), target)
                assert issubclass(variant, model)
                entries.append(f"{roles[role]} {model_link(variant, target)}")
            assert result == "、".join(entries)
        else:
            assert result == model_link(model, row["response"])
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
    ("client", "async_client", "name"),
    [
        (Client, AsyncClient, "get_access_token"),
        (CustomizedClient, AsyncCustomizedClient, "get_access_token"),
        (ThirdPartyClient, AsyncThirdPartyClient, "get_suite_access_token"),
        (ProviderClient, AsyncProviderClient, "get_provider_access_token"),
    ],
)
def test_token_methods(client, async_client, name):
    """Compare token convenience methods across independent client classes.

    Args:
        client: Synchronous client class.
        async_client: Asynchronous client class for the same identity.
        name: Public token method.
    """
    sync = getattr(client, name)
    aio = getattr(async_client, name)
    assert not inspect.iscoroutinefunction(sync)
    assert inspect.iscoroutinefunction(aio)
    assert inspect.signature(sync) == inspect.signature(aio)
    assert inspect.getdoc(sync) == inspect.getdoc(aio)


@pytest.mark.parametrize(
    "script",
    [
        "generate_field_docs.py",
        "generate_aio_api.py",
        "generate_client_api.py",
        "generate_api_index.py",
    ],
)
def test_deterministic(script):
    """Check generated field docs, asynchronous resources and the API index.

    Args:
        script: Generator with a read-only check mode.
    """
    subprocess.run(
        [sys.executable, str(ROOT / "tools" / script), "--check"], check=True
    )
