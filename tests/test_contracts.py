"""Replay independent wire fixtures against every synchronous and asynchronous API."""

import asyncio
import inspect
import json
from importlib import import_module
from pathlib import Path
from typing import get_args, get_type_hints

import httpx
import pytest
from pydantic import ValidationError

from wecom_py import (
    Client,
    WorkAPIError,
    WorkBotClient,
    WorkCustomizedClient,
    WorkHardwareClient,
    WorkNetworkError,
    WorkProviderClient,
    WorkThirdPartyClient,
)

FIXTURES = Path(__file__).resolve().parent / "fixtures"
ROUTES = [
    json.loads(line)
    for line in (FIXTURES / "contracts.jsonl").read_text(encoding="utf-8").splitlines()
]
CASES = {
    row["id"]: row
    for row in map(
        json.loads,
        (FIXTURES / "routes.jsonl").read_text(encoding="utf-8").splitlines(),
    )
}
TOKEN_REPLIES = {
    r["path"]: CASES[r["id"]]["reply"]
    for r in ROUTES
    if r["id"].split(".")[-1]
    in {
        "get_token",
        "get_suite_token",
        "get_corp_token",
        "get_provider_token",
        "get_model_token",
        "get_device_token",
    }
}


def identities(**options):
    """Configure isolated clients using only synthetic fixtures.

    Args:
        **options: Test transport configuration.

    Returns:
        Clients keyed by protocol roles.
    """
    app = Client(app_id="corp", secret_id="appsecret", **options)
    return {
        "self-built": app,
        "customized": WorkCustomizedClient(
            app_id="corp", secret_id="secret", **options
        ),
        "third-party": WorkThirdPartyClient(
            suite_id="suite-id",
            suite_secret="suite-key",
            suite_ticket="ticket",
            auth_corp_id="enterprise",
            permanent_code="permanent",
            **options,
        ),
        "provider": WorkProviderClient(
            corp_id="sp", provider_secret="secret", pay_key="pay-key", **options
        ),
        "bot": WorkBotClient(bot_id="bot", secret_id="secret", **options),
        "hardware": WorkHardwareClient(
            model_id="model",
            model_secret="secret",
            model_ticket="ticket",
            device_sn="sn",
            device_secret="secret",
            **options,
        ),
        "downstream": app.for_downstream(corp_id="target", agent_id=1),
    }


def role(row):
    """Choose one eligible identity for a route.

    Args:
        row: Independent protocol record.

    Returns:
        Key of the selected caller.
    """
    if row["auth"] == "企业":
        return next(
            k
            for k in ("self-built", "customized", "third-party")
            if k not in row["unsupported"]
        )
    return {
        "下游企业": "downstream",
        "套件": "third-party",
        "套件 ticket": "third-party",
        "服务商": "provider",
        "服务商 secret": "provider",
        "型号": "hardware",
        "型号 ticket": "hardware",
        "设备": "hardware",
        "机器人": "bot",
        "机器人签名": "bot",
        "注册同步": "provider",
    }.get(row["auth"], "self-built")


def resource(row, asynchronous):
    """Load an individual resource class.

    Args:
        row: Public inventory record.
        asynchronous: Select the mirrored resource.

    Returns:
        Resource constructor and public method name.
    """
    module, cls, name = row["resource"].rsplit(".", 2)
    if asynchronous:
        module = "aio_" + module
    return getattr(import_module("wecom_py." + module), cls), name


def test_fixture_set():
    """Require exact correspondence, including non-positional changes."""
    assert set(CASES) == {row["id"] for row in ROUTES}
    assert len(CASES) == len(ROUTES)


@pytest.mark.parametrize("row", ROUTES, ids=lambda r: r["id"])
def test_contract(row, monkeypatch):
    """Compare both clients to the wire contract, including failure cases.

    Args:
        row: Supported route with its expected HTTP policy.
        monkeypatch: Freeze signature inputs and nonce generation.
    """
    monkeypatch.setattr("wecom_py.client.time", lambda: 100)
    monkeypatch.setattr("wecom_py.client.secrets.token_hex", lambda size: "nonce")
    fixture = CASES[row["id"]]
    args = fixture["arguments"].copy()
    if args.get("media") == "@example":
        args["media"] = ("proof.png", b"\x89PNG\r\n\x1a\nexample", "image/png")
    seen = []
    phase = "success"

    def reply(request):
        """Check actual transport output and select the simulated response.

        Args:
            request: Outgoing HTTPX request.

        Returns:
            Simulated protocol response.
        """
        seen.append(request.url.path)
        assert request.url.scheme == "https" and request.url.host == row["host"]
        if request.url.path != row["path"]:
            return httpx.Response(200, json=TOKEN_REPLIES[request.url.path])
        assert request.method == row["method"]
        assert dict(request.url.params) == fixture["query"]
        if row["token_param"]:
            assert row["token_param"] in request.url.params
        if fixture["body"] is not None:
            assert json.loads(request.content) == fixture["body"]
        elif "media" in args:
            assert (
                b"proof.png" in request.content and b"filelength=15" in request.content
            )
        else:
            assert not request.content
        if phase == "error":
            return httpx.Response(403, json={"errcode": "48002", "errmsg": "denied"})
        if phase == "timeout":
            raise httpx.ReadTimeout("test timeout", request=request)
        if fixture["reply"] is None:
            return httpx.Response(200, content=b"audio")
        return httpx.Response(200, json=fixture["reply"])

    async def exercise(asynchronous):
        """Check a single mode with separate pools and caches.

        Args:
            asynchronous: Whether to await the resource.
        """
        nonlocal phase
        phase = "success"
        seen.clear()
        cls, name = resource(row, asynchronous)
        with httpx.Client(transport=httpx.MockTransport(reply)) as sync:
            async with httpx.AsyncClient(transport=httpx.MockTransport(reply)) as aio:
                clients = identities(
                    http_client=sync, async_http_client=aio, max_retries=1
                )
                call = getattr(cls(clients[role(row)]), name)

                async def invoke(method, values):
                    """Call through the selected interface.

                    Args:
                        method: Bound method under test.
                        values: Caller arguments.

                    Returns:
                        Decoded business result.
                    """
                    result = method(**values)
                    return await result if asynchronous else result

                for denied in row["unsupported"]:
                    with pytest.raises(ValueError):
                        await invoke(getattr(cls(clients[denied]), name), args)
                signature = inspect.signature(call)
                if "fields" in signature.parameters:
                    unpacked = get_args(signature.parameters["fields"].annotation)
                    if unpacked and hasattr(unpacked[0], "__required_keys__"):
                        for key in unpacked[0].__required_keys__:
                            without = args.copy()
                            del without[key]
                            for invalid in (without, {**args, key: None}):
                                with pytest.raises(ValidationError) as failed:
                                    await invoke(call, invalid)
                                assert any(
                                    e["loc"] == (key,) for e in failed.value.errors()
                                )
                assert not seen
                result = await invoke(call, args)
                assert seen[-1] == row["path"]
                assert seen.count(row["path"]) == 1
                if row["credential"] is None:
                    assert len(seen) == 1
                typ = get_type_hints(call)["return"]
                assert isinstance(result, get_args(typ) or typ)
                if fixture["reply"] is None:
                    assert result == b"audio"
                else:
                    assert (
                        result.model_dump(by_alias=True, exclude_unset=True)
                        == fixture["reply"]
                    )
                phase = "error"
                seen.clear()
                with pytest.raises(WorkAPIError) as error:
                    await invoke(call, args)
                assert (error.value.code, error.value.status_code) == (48002, 403)
                assert seen == [row["path"]]
                phase = "timeout"
                seen.clear()
                with pytest.raises(WorkNetworkError):
                    await invoke(call, args)
                assert seen == [row["path"]] * (1 + int(row["retry"]))

    asyncio.run(exercise(False))
    asyncio.run(exercise(True))
