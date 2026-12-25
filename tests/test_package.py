"""Validate the package and its PyPI description."""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

import pytest

import wecom_py
from wecom_py import async_client, client


def test_client_exports():
    """Export independent sync and async classes for each root identity."""
    names = {
        "Client",
        "CustomizedClient",
        "ThirdPartyClient",
        "ProviderClient",
        "BotClient",
        "HardwareClient",
    }
    assert {name for name in wecom_py.__all__ if name.endswith("Client")} == (
        names | {"Async" + name for name in names}
    )
    assert "TokenManager" in wecom_py.__all__
    for name in names:
        sync = getattr(wecom_py, name)
        aio = getattr(wecom_py, "Async" + name)
        assert sync is getattr(client, name) and sync.__name__ == name
        assert aio is getattr(async_client, "Async" + name)
        assert aio.__name__ == "Async" + name
        assert hasattr(sync, "__enter__") and not hasattr(sync, "__aenter__")
        assert hasattr(aio, "__aenter__") and not hasattr(aio, "__enter__")
        assert not hasattr(wecom_py, "Work" + name)
        assert not hasattr(client, "Work" + name)


def test_installation_examples():
    """Keep the pip and uv examples on the version described by the package."""
    readme = (Path(__file__).parents[1] / "README.md").read_text(encoding="utf-8")
    requirement = f"wecom-py=={wecom_py.__version__}"
    assert f"python -m pip install {requirement}" in readme.splitlines()
    assert f"uv add {requirement}" in readme.splitlines()


def test_pypi_documentation_links():
    """Check that README links work outside GitHub and match the API headings."""
    root = Path(__file__).resolve().parents[1]
    readme = (root / "README.md").read_text(encoding="utf-8")
    index = (root / "API.md").read_text(encoding="utf-8")
    headings = re.findall(r"^#{2,4} (.+)$", index, re.MULTILINE)
    anchors = {heading.lower().replace(".", "") for heading in headings}
    assert len(anchors) == len(headings)
    for fragment in re.findall(r"\]\(#([^)]+)\)", index):
        assert fragment in anchors, fragment
    for fragment in re.findall(r"\]\(README\.md#([^)]+)\)", index):
        assert f"## {fragment}" in readme.splitlines()
    migration = (root / "MIGRATION.md").read_text(encoding="utf-8")
    prefix = "https://github.com/iDigimon/wecom-py/blob/main/"
    api_url = prefix + "API.md"
    links = re.findall(r"\]\(([^)]+)\)", readme)
    assert api_url in links and prefix + "MIGRATION.md" in links
    links.extend(re.findall(r"\]\(([^)]+)\)", migration))
    for link in links:
        target = urlsplit(link)
        assert target.scheme == "https" and target.hostname, link
        if link.startswith(prefix):
            assert (root / link.removeprefix(prefix).partition("#")[0]).is_file()
        if target.path.endswith("/API.md"):
            assert target._replace(fragment="").geturl() == api_url
            assert not target.fragment or target.fragment in anchors, link


@pytest.mark.parametrize("first", ["Client", "AsyncClient"])
def test_lazy_exports(first):
    """Load each client module only on demand in a fresh interpreter.

    Args:
        first: The client requested before loading the other mode.
    """
    subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            """
import sys
from importlib.metadata import version

before = set(sys.modules)
import wecom_py as sdk

assert set(sdk.__all__) <= set(dir(sdk))
assert not set(sdk.__all__).intersection(vars(sdk))
assert not hasattr(sdk, "UnknownClient")
assert not hasattr(sdk, "UnknownError")
assert not any(m.startswith("wecom_py.") for m in sys.modules)
assert sdk.__version__ == version("wecom-py")
from wecom_py import WorkAPIError
assert WorkAPIError is sdk.exceptions.WorkAPIError
assert not {"httpx", "pydantic"}.intersection(set(sys.modules) - before)
assert "wecom_py._credentials" not in sys.modules
assert "wecom_py.client" not in sys.modules
assert "wecom_py.async_client" not in sys.modules

name = sys.argv[1]
if name == "Client":
    from wecom_py import Client as selected
    assert "wecom_py.async_client" not in sys.modules
else:
    from wecom_py import AsyncClient as selected
    assert "wecom_py.client" not in sys.modules
assert selected is vars(sdk)[name] is getattr(sdk, name)
assert not any(m.startswith(("wecom_py.api.", "wecom_py.aio_api.")) for m in sys.modules)

from wecom_py import *
assert all(globals()[key] is vars(sdk)[key] for key in sdk.__all__)
assert TokenManager is sdk._credentials.TokenManager
assert Client is sdk.client.Client and AsyncClient is sdk.async_client.AsyncClient
""",
            first,
        ],
        check=True,
    )


def test_lean_import():
    """Import without creating connections or loading endpoint modules."""
    subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            """
import asyncio
import sys
from importlib import import_module
from importlib.metadata import version
from pathlib import Path
import socket
from unittest.mock import patch
socket.getaddrinfo = socket.socket.connect = socket.socket.connect_ex = lambda *a, **kw: sys.exit(1)
import wecom_py
from wecom_py import AsyncClient, Client
from wecom_py import async_client, client

assert "Client" in wecom_py.__all__ and "AsyncClient" in wecom_py.__all__
assert Client is client.Client and AsyncClient is async_client.AsyncClient
assert wecom_py.__version__ == version("wecom-py")
assert "wecom_py.callback.models" not in sys.modules
assert "wecom_py.callback._crypto" not in sys.modules
assert not any(m.startswith(("wecom_py.api.", "wecom_py.aio_api.")) for m in sys.modules)

async def check_lazy_access():
    async with AsyncClient() as async_app:
        with Client() as app:
            assert not any(m.startswith(("wecom_py.api.", "wecom_py.aio_api.")) for m in sys.modules)
            assert callable(app.user.get) and app.user is app.user
            assert "wecom_py.api.user" in sys.modules
            assert "wecom_py.aio_api.user" not in sys.modules
            assert callable(async_app.user.get) and async_app.user is async_app.user
            assert "wecom_py.aio_api.user" in sys.modules
            assert "wecom_py.api.message" not in sys.modules
            assert "wecom_py.aio_api.message" not in sys.modules

with patch("httpx.Client.__init__", side_effect=AssertionError), patch(
    "httpx.AsyncClient.__init__", side_effect=AssertionError
):
    asyncio.run(check_lazy_access())
assert "wecom_py._generated.routes" not in sys.modules
assert "wecom_py._generated.resources" not in sys.modules
assert "wecom_py._generated.async_resources" not in sys.modules
root = Path(wecom_py.__file__).parent
assert (root / "py.typed").is_file()
for path in root.rglob("*.py"):
    name = ".".join(path.relative_to(root.parent).with_suffix("").parts)
    import_module(name.removesuffix(".__init__"))
assert not any(m.startswith("wechat_sdk") for m in sys.modules)
""",
        ],
        check=True,
    )
