"""Validate the package in a clean interpreter."""

import subprocess
import sys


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
