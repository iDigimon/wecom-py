"""Exercise credential isolation, rejection and refresh failures."""

import asyncio
import inspect
import json
from concurrent.futures import ThreadPoolExecutor
from contextlib import AsyncExitStack, asynccontextmanager
from operator import attrgetter
from threading import Event, get_ident
from time import time
from types import SimpleNamespace

import httpx
import pytest
from pydantic import ValidationError

import wecom_py as sdk
from wecom_py import (
    AsyncClient,
    AsyncThirdPartyClient,
    Client,
    CustomizedClient,
    HardwareClient,
    ThirdPartyClient,
    TokenManager,
    WorkAPIError,
    WorkSystemError,
)
from wecom_py.callback import TicketRecord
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
    with httpx.Client(transport=httpx.MockTransport(respond), trust_env=False) as pool:
        a, b = [
            Client(corp_id="one", secret=secret, http_client=pool, token_store=store)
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
            corp_id="one", permanent_code="alpha", http_client=pool, token_store=store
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
        options = dict(corp_id="a", secret="s", token_manager=TokenManager())
        with Client(**options, http_client=pool) as client:
            async with (
                httpx.AsyncClient(
                    transport=httpx.MockTransport(respond), trust_env=False
                ) as aio,
                AsyncClient(**options, http_client=aio) as other,
            ):
                owner = asyncio.create_task(asyncio.to_thread(client.get_access_token))
                assert await asyncio.to_thread(entered.wait, 5)
                waiting = asyncio.create_task(other.get_access_token())
                cancelled = asyncio.create_task(other.get_access_token())
                await asyncio.sleep(0)
                cancelled.cancel()
                proceed.set()
                with pytest.raises(asyncio.CancelledError):
                    await cancelled
                assert await asyncio.gather(owner, waiting) == ["single", "single"]

    with httpx.Client(transport=httpx.MockTransport(respond), trust_env=False) as pool:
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
        transport=httpx.MockTransport(
            lambda _: httpx.Response(200, json=next(replies))
        ),
        trust_env=False,
    ) as pool:
        client = Client(corp_id="one", secret="two", http_client=pool)
        with pytest.raises(WorkSystemError):
            client.get_access_token()
        key, record, token = client._session._token_record("corp")
        assert token == "old"
        client._session._discard_token(key, record)
        assert client.get_access_token() == "new"
        client._session._discard_token(key, record)
        assert client.get_access_token() == "new"


def test_tenant_tickets(monkeypatch):
    """Reuse a suite token while keeping tenant credentials independent.

    Args:
        monkeypatch: Provide a deterministic clock.
    """
    now = [100]
    monkeypatch.setattr("wecom_py._session.time", lambda: now[0])
    monkeypatch.setattr("wecom_py.core.session.time", lambda: now[0])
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

    options = dict(
        suite_id="s",
        suite_secret="key",
        suite_ticket=lambda: str(now[0]),
        token_manager=TokenManager(),
    )

    async def renew():
        """Reuse the cached token in async mode, then refresh both credentials."""
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(handle), trust_env=False
        ) as pool:
            async with AsyncThirdPartyClient(**options, http_client=pool) as suite:
                first = suite.for_corp(auth_corp_id="first", permanent_code="p")
                assert await first.get_access_token() == "first"
                now[0] += 28
                assert await first.get_access_token() == "first"

    with httpx.Client(transport=httpx.MockTransport(handle), trust_env=False) as pool:
        with ThirdPartyClient(**options, http_client=pool) as suite:
            first, second = [
                suite.for_corp(auth_corp_id=tenant, permanent_code="p")
                for tenant in ("first", "second")
            ]
            assert [c.get_access_token() for c in (first, second, first)] == [
                "first",
                "second",
                "first",
            ]
    asyncio.run(renew())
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

    with httpx.Client(transport=httpx.MockTransport(respond), trust_env=False) as pool:
        client = ThirdPartyClient(
            suite_id="id",
            suite_secret="example",
            suite_ticket="ticket",
            http_client=pool,
        )
        auth = client.service.auth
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
    monkeypatch.setattr("wecom_py.core.session.time", lambda: now[0])
    issued = []

    def respond(request):
        """Exchange a parent credential or return the token just used.

        Args:
            request: Simulated request.

        Returns:
            Downloaded identity or login session.
        """
        if request.url.path == "/cgi-bin/gettoken":
            return httpx.Response(
                200, json={"access_token": "parent", "expires_in": 600}
            )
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

    with httpx.Client(transport=httpx.MockTransport(respond), trust_env=False) as pool:
        with Client(corp_id="a", secret="s", http_client=pool) as app:
            a, b = [
                app.for_downstream(corp_id="child", agent_id=i, business_type=1)
                for i in [1, 2]
            ]
            assert [
                c.mini_program.transfer_session(user_id="u", session_key="s").user_id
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

    with httpx.Client(transport=httpx.MockTransport(handle), trust_env=False) as pool:
        client = HardwareClient(
            model_id="id",
            model_secret="key",
            model_ticket="ticket",
            http_client=pool,
        )
        device = client.for_device(device_sn="device", device_secret="secret")
        api = device.open_hw.device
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


async def _invoke(call, *args, **kwargs):
    """调用同步或异步凭据入口.

    Args:
        call: 已绑定的方法。
        *args: 位置参数。
        **kwargs: 关键字参数。

    Returns:
        当前调用模式的最终结果。
    """
    result = call(*args, **kwargs)
    return await result if inspect.isawaitable(result) else result


@asynccontextmanager
async def _mock_identity(asynchronous, kind, respond, **options):
    """在独立模拟连接池中运行指定凭据身份.

    Args:
        asynchronous: 是否使用异步连接。
        kind: 需要取证的身份。
        respond: 用于核对模拟报文的传输函数。
        **options: 覆盖根客户端的默认模拟配置。

    Yields:
        绑定目标身份的客户端。
    """
    name, fields = {
        "corp": ("Client", dict(corp_id="corp", secret="sample")),
        "suite": ("ThirdPartyClient", dict(suite_id="suite", suite_secret="sample")),
        "provider": ("ProviderClient", dict(corp_id="corp", provider_secret="sample")),
        "model": ("HardwareClient", dict(model_id="model", model_secret="sample")),
        "bot": ("BotClient", dict(bot_id="bot", secret="sample")),
    }["model" if kind == "device" else kind]
    cls = getattr(sdk, ("Async" if asynchronous else "") + name)
    pool_type = httpx.AsyncClient if asynchronous else httpx.Client
    async with AsyncExitStack() as stack:

        async def enter(obj):
            """进入与客户端模式相符的上下文.

            Args:
                obj: 连接池或客户端。

            Returns:
                已登记关闭操作的实例。
            """
            if asynchronous:
                return await stack.enter_async_context(obj)
            return stack.enter_context(obj)

        pool = await enter(
            pool_type(transport=httpx.MockTransport(respond), trust_env=False)
        )
        app = await enter(cls(http_client=pool, **fields, **options))
        if kind == "device":
            app = await enter(
                app.for_device(device_sn="device", device_secret="sample")
            )
        yield app


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("kind", ["suite", "model"])
@pytest.mark.parametrize("source", ["value", "reader", "store"])
def test_ticket_source(asynchronous, kind, source):
    """读取故障和无效票据均不得触发传输，关闭后不再访问票据源.

    Args:
        asynchronous: 是否在线程中执行同步票据源。
        kind: 套件或型号凭据。
        source: 直接值、读取函数或外部存储。
    """
    received, threads = [], []
    field = f"{kind}_ticket"
    directory = "service" if kind == "suite" else "openhw"
    method = (
        "service.auth.get_suite_token"
        if kind == "suite"
        else "open_hw.model.get_model_token"
    )
    current = "   "

    def ticket():
        """模拟可轮换票据的数据源.

        Returns:
            当前模拟票据。

        Raises:
            OSError: 模拟外部系统不可用。
        """
        threads.append(get_ident())
        if current is None:
            raise OSError("private backend marker")
        return current

    def get(name, receiver):
        """按接收身份构造外部票据记录.

        Args:
            name: 票据种类。
            receiver: 当前票据接收方。

        Returns:
            带签发时间的模拟记录。
        """
        assert (name, receiver) == (field, kind)
        return TicketRecord(ticket(), int(time()))

    def respond(request):
        """检查票据只用于指定的取证入口.

        Args:
            request: 模拟取证请求。

        Returns:
            该身份的访问令牌。
        """
        received.append(json.loads(request.content)[field])
        assert request.method == "POST"
        assert (
            str(request.url)
            == f"https://qyapi.weixin.qq.com/cgi-bin/{directory}/get_{kind}_token"
        )
        return httpx.Response(
            200, json={f"{kind}_access_token": "issued", "expires_in": 600}
        )

    async def exercise():
        """拒绝不可用票据，读取更新值，并验证关闭后的拒绝顺序."""
        nonlocal current
        options = {
            "value": {field: current},
            "reader": {field: ticket},
            "store": {"ticket_store": SimpleNamespace(get=get)},
        }[source]
        async with _mock_identity(asynchronous, kind, respond, **options) as client:
            issue = attrgetter(method)(client)
            with pytest.raises(sdk.TicketError):
                await _invoke(issue)
            if source != "value":
                current = None
                with pytest.raises(sdk.TicketError) as failure:
                    await _invoke(issue)
                assert "private backend marker" not in str(failure.value)
                assert not received
                for current in ("first", "updated"):
                    result = await _invoke(issue)
                    assert getattr(result, f"{kind}_access_token") == "issued"
                assert received == ["first", "updated"]
                assert len(threads) == 4
                assert all(
                    (thread != get_ident()) == asynchronous for thread in threads
                )
            else:
                assert not received
        threads.clear()
        received.clear()
        with pytest.raises(RuntimeError, match="closed"):
            await _invoke(issue)
        assert not threads and not received

    asyncio.run(exercise())


_CREDENTIALS = {
    "corp": ("gettoken", "access_token", "auth.get_token", "get_access_token"),
    "suite": (
        "service/get_suite_token",
        "suite_access_token",
        "service.auth.get_suite_token",
        "get_suite_access_token",
    ),
    "provider": (
        "service/get_provider_token",
        "provider_access_token",
        "service.auth.get_provider_token",
        "get_provider_access_token",
    ),
    "model": (
        "openhw/get_model_token",
        "model_access_token",
        "open_hw.model.get_model_token",
        None,
    ),
    "device": (
        "openhw/get_device_token",
        "device_access_token",
        "open_hw.device.get_device_token",
        None,
    ),
    "bot": ("aibot/get_token", "access_token", "ai_bot.get_token", None),
}


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("kind", _CREDENTIALS)
def test_credential_lifetime(asynchronous, kind, monkeypatch):
    """显式有效期必须为严格正整数，无效回包不得缓存或用于业务请求.

    Args:
        asynchronous: 是否使用异步客户端。
        kind: 要验证的取证角色。
        monkeypatch: 固定取证开始时间，复核实际过期时间。
    """
    monkeypatch.setattr("wecom_py._session.time", lambda: 100)
    monkeypatch.setattr("wecom_py.core.session.time", lambda: 100)
    path, field, resource, convenience = _CREDENTIALS[kind]
    issue_path = "/cgi-bin/" + path
    business = "/cgi-bin/example"
    model_path = "/cgi-bin/openhw/get_model_token"
    sent = []
    payload = {field: "issued"}
    options = {}
    if kind in ("model", "device"):
        options["model_ticket"] = "ticket"
    if kind == "suite":
        options["suite_ticket"] = "ticket"

    def respond(request):
        """模拟不同身份的取证链与最终业务请求.

        Args:
            request: 当前请求。

        Returns:
            可切换有效期的令牌回包或业务结果。
        """
        assert request.url.host == "qyapi.weixin.qq.com"
        sent.append(request.url.path)
        if kind == "device" and request.url.path == model_path:
            return httpx.Response(
                200, json={"model_access_token": "parent", "expires_in": 600}
            )
        if request.url.path == issue_path:
            assert request.method == ("GET" if kind == "corp" else "POST")
            if kind == "device":
                assert dict(request.url.params) == {"model_access_token": "parent"}
            return httpx.Response(200, json=payload)
        assert request.url.path == business
        assert dict(request.url.params) == {field: "issued"}
        return httpx.Response(200, json={"errcode": 0})

    async def exercise():
        """分别验证资源、缓存便捷调用和自动取证的异常边界."""
        async with _mock_identity(asynchronous, kind, respond, **options) as app:
            issue = attrgetter(resource)(app)
            invalid_values = (True, False, 0, -1, 2.0, "600", None)
            for invalid in invalid_values:
                payload["expires_in"] = invalid
                with pytest.raises(ValidationError):
                    await _invoke(issue)
                if convenience:
                    with pytest.raises(WorkSystemError):
                        await _invoke(getattr(app, convenience))
                with pytest.raises(WorkSystemError):
                    await _invoke(app.request, "GET", business)
                assert len(app.token_store._values) == int(kind == "device")
            assert sent == ([model_path] if kind == "device" else []) + [issue_path] * (
                len(invalid_values) * (2 + bool(convenience))
            )
            sent.clear()
            ttl = 86400 if kind == "bot" else 600
            if kind == "bot":
                payload["expires_in"] = 600
                assert (await _invoke(issue)).expires_in == 600
                assert sent == [issue_path]
                sent.clear()
                del payload["expires_in"]
            else:
                payload["expires_in"] = ttl
            assert (await _invoke(issue)).expires_in == ttl
            for _ in range(2):
                assert await _invoke(app.request, "GET", business) == {"errcode": 0}
            assert sent == [issue_path, issue_path, business, business]
            assert 100 + ttl in app.token_store._deadlines.values()

    asyncio.run(exercise())
