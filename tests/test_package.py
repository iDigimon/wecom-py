"""Validate the package and its PyPI description."""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

import wecom_py
from wecom_py import client


def test_client_exports():
    """Export all six client classes directly under their role names."""
    names = {
        "Client",
        "CustomizedClient",
        "ThirdPartyClient",
        "ProviderClient",
        "BotClient",
        "HardwareClient",
    }
    assert {name for name in wecom_py.__all__ if name.endswith("Client")} == names
    for name in names:
        cls = getattr(wecom_py, name)
        assert cls is getattr(client, name)
        assert cls.__name__ == name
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
    links = re.findall(r"\]\(([^)]+)\)", readme)
    api_url = "https://github.com/iDigimon/wecom-py/blob/main/API.md"
    assert api_url in links
    for link in links:
        target = urlsplit(link)
        assert target.scheme == "https" and target.hostname, link
        if target.path.endswith("/API.md"):
            assert target._replace(fragment="").geturl() == api_url
            assert not target.fragment or target.fragment in anchors, link


def test_lean_import():
    """Import without creating connections or loading endpoint modules."""
    subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            """
import sys
from importlib import import_module
from importlib.metadata import version
from pathlib import Path
import socket
socket.getaddrinfo = socket.socket.connect = socket.socket.connect_ex = lambda *a, **kw: sys.exit(1)
import wecom_py
from wecom_py import Client
from wecom_py import client

assert "Client" in wecom_py.__all__
assert Client is client.Client and Client.__name__ == "Client"
assert wecom_py.__version__ == version("wecom-py")
assert "wecom_py.callback.models" not in sys.modules
assert "wecom_py.callback._crypto" not in sys.modules
assert not any(m.startswith(("wecom_py.api.", "wecom_py.aio_api.")) for m in sys.modules)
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
