"""Exercise credential isolation, rejection and refresh failures."""

import asyncio
import json
from concurrent.futures import ThreadPoolExecutor
from threading import Event

import httpx
import pytest

from wecom_py import (
    Client,
    CustomizedClient,
    HardwareClient,
    ThirdPartyClient,
    WorkAPIError,
    WorkSystemError,
)
from wecom_py.api.mini_program import MiniProgramAPI
from wecom_py.api.open_hw.device import DeviceAPI
from wecom_py.api.service.auth import AuthAPI
from wecom_py.core import MemoryTokenStore
from wecom_py.models.service.auth import (
    GetPermanentCodeResponse,
    GetPermanentCodeV2Response,
)


def test_app_credentials():
    """Share a store without leaking credentials between applications."""
    fetched = []

    def respond(request):
        """Issue distinct credentials for different artificial applications.

        Args:
            request: Outgoing token request.

        Returns:
            Synthetic access token.
        """
        name = request.url.params["corpsecret"]
        fetched.append(name)
        return httpx.Response(200, json={"access_token": name, "expires_in": 600})

    store = MemoryTokenStore()
    with httpx.Client(transport=httpx.MockTransport(respond)) as pool:
        a, b = [
            Client(app_id="one", secret_id=secret, http_client=pool, token_store=store)
            for secret in ("alpha", "beta")
        ]
        with ThreadPoolExecutor(max_workers=6) as workers:
            assert (
                list(workers.map(lambda _: a.get_access_token(), range(20)))
                == ["alpha"] * 20
            )
        assert b.get_access_token() == "beta"
        assert fetched == ["alpha", "beta"]
        with CustomizedClient(
            app_id="one", secret_id="alpha", http_client=pool, token_store=store
        ) as custom:
            assert custom.get_access_token() == "alpha"
        assert fetched == ["alpha", "beta", "alpha"]
        assert all("alpha" not in key and "beta" not in key for key in store._values)


def test_store_expiry(monkeypatch):
    """Keep renewed records when the previous deadline is reached.

    Args:
        monkeypatch: Supply a deterministic clock for cache operations.
    """
    now = [10]
    monkeypatch.setattr("wecom_py.core.session.time", lambda: now[0])
    store = MemoryTokenStore()
    store.set_with_expiry("renew", "first", 20)
    store.set_with_expiry("renew", "second", 30)
    store.set_with_expiry("keep", "old", 20)
    store.set("keep", "current")
    now[0] = 20
    assert store.get("renew") == "second"
    assert store.get("keep") == "current"
    now[0] = 30
    assert store.get("renew") is None
    with pytest.raises(ValueError):
        store.set_with_expiry("invalid", "value", float("nan"))


def test_mixed_refresh():
    """Make an async waiter and a sync owner share one in-flight refresh."""
    entered = Event()
    proceed = Event()
    calls = []

    def respond(request):
        """Hold the request until the waiter can join.

        Args:
            request: Simulated HTTP request.

        Returns:
            Synchronized token response.
        """
        calls.append(request.url.path)
        entered.set()
        assert proceed.wait(5)
        return httpx.Response(200, json={"access_token": "single", "expires_in": 600})

    async def scenario():
        """Cancel one waiter without cancelling its peers."""
        async with Client(app_id="a", secret_id="s", http_client=pool) as client:
            owner = asyncio.create_task(asyncio.to_thread(client.get_access_token))
            assert await asyncio.to_thread(entered.wait, 5)
            waiting = asyncio.create_task(client.aget_access_token())
            cancelled = asyncio.create_task(client.aget_access_token())
            await asyncio.sleep(0)
            cancelled.cancel()
            proceed.set()
            with pytest.raises(asyncio.CancelledError):
                await cancelled
            assert await asyncio.gather(owner, waiting) == ["single", "single"]

    with httpx.Client(transport=httpx.MockTransport(respond)) as pool:
        asyncio.run(scenario())
    assert calls == ["/cgi-bin/gettoken"]


def test_failed_refresh_and_late_rejection():
    """Recover from a malformed reply and ignore stale invalidations."""
    replies = iter(
        [
            {},
            {"access_token": "old", "expires_in": 100},
            {"access_token": "new", "expires_in": 100},
        ]
    )
    with httpx.Client(
        transport=httpx.MockTransport(lambda _: httpx.Response(200, json=next(replies)))
    ) as pool:
        client = Client(app_id="one", secret_id="two", http_client=pool)
        with pytest.raises(WorkSystemError):
            client.get_access_token()
        key, record, token = client._token_record("corp")
        assert token == "old"
        client._discard_token(key, record)
        assert client.get_access_token() == "new"
        client._discard_token(key, record)
        assert client.get_access_token() == "new"


def test_tenant_tickets(monkeypatch):
    """Reuse a suite token while keeping tenant credentials independent.

    Args:
        monkeypatch: Provide a deterministic clock.
    """
    now = [100]
    monkeypatch.setattr("wecom_py._session.time", lambda: now[0])
    tickets = []

    def handle(request):
        """Emulate a suite bound to two companies.

        Args:
            request: Token request.

        Returns:
            Tenant or suite credential.
        """
        body = json.loads(request.content)
        if request.url.path.endswith("get_suite_token"):
            tickets.append(body["suite_ticket"])
            assert not request.url.params
            return httpx.Response(
                200, json={"suite_access_token": "suite", "expires_in": 30}
            )
        assert dict(request.url.params) == {"suite_access_token": "suite"}
        return httpx.Response(
            200, json={"access_token": body["auth_corpid"], "expires_in": 20}
        )

    store = MemoryTokenStore()
    with httpx.Client(transport=httpx.MockTransport(handle)) as pool:
        first, second = [
            ThirdPartyClient(
                suite_id="s",
                suite_secret="key",
                suite_ticket=lambda: str(now[0]),
                auth_corp_id=tenant,
                permanent_code="p",
                http_client=pool,
                token_store=store,
            )
            for tenant in ("first", "second")
        ]
        assert [c.get_access_token() for c in (first, second, first)] == [
            "first",
            "second",
            "first",
        ]
        now[0] += 28
        assert asyncio.run(first.aget_access_token()) == "first"
        assert tickets == ["100", "128"]


def test_authorization_versions():
    """Keep the two authorization code exchanges and their response models distinct."""
    paths = []

    def respond(request):
        """Check the suite credential and the one-time authorization code.

        Args:
            request: Outgoing suite or authorization request.

        Returns:
            Synthetic token or version-specific authorization payload.
        """
        path = request.url.path
        paths.append(path)
        if path == "/cgi-bin/service/get_suite_token":
            return httpx.Response(
                200, json={"suite_access_token": "suite", "expires_in": 600}
            )
        assert dict(request.url.params) == {"suite_access_token": "suite"}
        body = json.loads(request.content)
        if path == "/cgi-bin/service/get_permanent_code":
            assert body == {"auth_code": "first"}
            return httpx.Response(200, json={"access_token": "corp", "expires_in": 60})
        assert path == "/cgi-bin/service/v2/get_permanent_code"
        assert body == {"auth_code": "second"}
        return httpx.Response(200, json={"permanent_code": "issued"})

    with httpx.Client(transport=httpx.MockTransport(respond)) as pool:
        client = ThirdPartyClient(
            suite_id="id",
            suite_secret="example",
            suite_ticket="ticket",
            http_client=pool,
        )
        auth = AuthAPI(client)
        first = auth.get_permanent_code(auth_code="first")
        second = auth.get_permanent_code_v2(auth_code="second")
        assert isinstance(first, GetPermanentCodeResponse)
        assert first.access_token == "corp" and first.expires_in == 60
        assert isinstance(second, GetPermanentCodeV2Response)
        assert second.permanent_code == "issued"
        assert paths == [
            "/cgi-bin/service/get_suite_token",
            "/cgi-bin/service/get_permanent_code",
            "/cgi-bin/service/v2/get_permanent_code",
        ]


def test_downstream(monkeypatch):
    """Keep upstream, company and application credentials separate.

    Args:
        monkeypatch: Provide a deterministic clock.
    """
    now = [500]
    monkeypatch.setattr("wecom_py._session.time", lambda: now[0])
    issued = []

    def respond(request):
        """Exchange a parent credential or return the token just used.

        Args:
            request: Simulated request.

        Returns:
            Downloaded identity or login session.
        """
        token = request.url.params["access_token"]
        if request.url.path.endswith("/gettoken"):
            assert token == "parent"
            body = json.loads(request.content)
            assert body["business_type"] == 1
            key = (body["corpid"], body["agentid"])
            issued.append(key)
            return httpx.Response(
                200, json={"access_token": str(key[1]), "expires_in": 30}
            )
        return httpx.Response(200, json={"userid": token})

    with httpx.Client(transport=httpx.MockTransport(respond)) as pool:
        with Client(app_id="a", secret_id="s", http_client=pool) as app:
            app.token_store.set("access_token", "parent")
            a, b = [
                app.for_downstream(corp_id="child", agent_id=i, business_type=1)
                for i in [1, 2]
            ]
            assert [
                MiniProgramAPI(c).transfer_session(user_id="u", session_key="s").user_id
                for c in (a, b, a)
            ] == ["1", "2", "1"]
            now[0] += 29
            assert a.get_access_token() == "1" and app.get_access_token() == "parent"
            assert issued == [("child", 1), ("child", 2), ("child", 1)]
        with pytest.raises(RuntimeError, match="closed"):
            a.get_access_token()


@pytest.mark.parametrize(
    "kind,code,expected",
    [
        ("model", 710400, (2, 0)),
        ("model", 710401, (2, 0)),
        ("device", 40106, (1, 2)),
        ("device", 42021, (1, 2)),
        ("model", 40106, (1, 0)),
    ],
)
def test_hardware_tokens(kind, code, expected):
    """Revoke only the hardware credential identified by the error.

    Args:
        kind: Credential being used.
        code: Simulated WeCom error.
        expected: Expected model and device exchange counts.
    """
    tokens = []
    failures = iter([code, 0])

    def handle(request):
        """Simulate separate device and model lifetimes.

        Args:
            request: Request to inspect.

        Returns:
            Rejection, success or a token.
        """
        for source in ("model", "device"):
            if request.url.path.endswith(f"get_{source}_token"):
                tokens.append(source)
                return httpx.Response(
                    200, json={f"{source}_access_token": source, "expires_in": 300}
                )
        return httpx.Response(200, json={"errcode": next(failures)})

    with httpx.Client(transport=httpx.MockTransport(handle)) as pool:
        client = HardwareClient(
            model_id="id",
            model_secret="key",
            model_ticket="ticket",
            device_sn="device",
            device_secret="secret",
            http_client=pool,
        )
        api = DeviceAPI(client)
        for attempt in range(2):
            try:
                if kind == "model":
                    api.get_device_detail(device_sn="device")
                else:
                    api.gen_login_qr_code(type=1)
            except WorkAPIError as exc:
                assert attempt == 0 and exc.code == code
            else:
                assert attempt == 1
        assert (tokens.count("model"), tokens.count("device")) == expected
