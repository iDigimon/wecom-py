"""验证公开客户端的身份边界、派生生命周期和手写请求."""

import asyncio
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import httpx
import pytest

from wecom_py import (
    AsyncClient,
    AsyncCustomizedClient,
    Client,
    CustomizedClient,
    HardwareClient,
    ThirdPartyClient,
    WorkNetworkError,
)


def test_lazy_resource_binding():
    """在全新进程验证资源发现、权限拒绝和首次方法绑定的边界."""
    subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            """
import asyncio
import gc
import inspect
import socket
import sys
import weakref
from unittest.mock import patch

socket.getaddrinfo = socket.socket.connect = socket.socket.connect_ex = lambda *a, **kw: sys.exit(1)
from wecom_py import AsyncClient, Client

with patch("httpx.Client.__init__", side_effect=AssertionError), patch(
    "httpx.AsyncClient.__init__", side_effect=AssertionError
):
    for cls, package in ((Client, "api"), (AsyncClient, "aio_api")):
        module = f"wecom_py.{package}.user"
        app = cls(corp_id="corp", secret="key")
        assert {"user", "request", "callback"} <= set(dir(app))
        assert not hasattr(app, "unknown_resource")
        assert not hasattr(app, "ai_bot")
        assert module not in sys.modules
        users = app.user
        assert users is app.user
        assert {"get", "list"} <= set(dir(users))
        for name in ("list_id", "create", "unknown_method", "client", "_request"):
            assert name not in dir(users)
            assert not hasattr(users, name)
        assert module not in sys.modules
        assert inspect.getattr_static(users, "get", None) is None
        get = users.get
        assert module in sys.modules and get is users.get
        assert inspect.getattr_static(users, "get") is get
        assert inspect.getattr_static(users, "list", None) is None
        assert not hasattr(users, "list_id")
        assert "list_id" not in dir(users)
        assert f"wecom_py.{package}.message" not in sys.modules
        products = app.external_contact.product
        assert "get_product_album_list" in dir(products)
        assert f"wecom_py.{package}.external_contact.product" not in sys.modules
        assert callable(products.get_product_album_list)
        assert f"wecom_py.{package}.external_contact.product" in sys.modules
        if cls is Client:
            app.close()
        else:
            asyncio.run(app.aclose())
        owner, binding = weakref.ref(app), weakref.ref(get)
        del app, users, products, get
        gc.collect()
        assert owner() is None and binding() is None
""",
        ],
        check=True,
        timeout=30,
    )


@pytest.mark.parametrize("client_class", [Client, AsyncClient])
def test_concurrent_resource_binding(client_class):
    """并发首次访问时复用同一客户端的资源和方法，各客户端互相隔离.

    Args:
        client_class: 自建应用的同步或异步客户端类。
    """
    first, second = client_class(), client_class()
    ready = Barrier(8, timeout=5)

    def resolve():
        """从同一起点同时解析多级资源.

        Returns:
            本次访问的资源和绑定方法。
        """
        ready.wait()
        products = first.external_contact.product
        return products, products.get_product_album_list

    try:
        with ThreadPoolExecutor(max_workers=ready.parties) as executor:
            futures = [executor.submit(resolve) for _ in range(ready.parties)]
            for future in futures:
                resource, method = future.result(timeout=10)
                assert resource is first.external_contact.product
                assert method is resource.get_product_album_list
        original, other = (
            first.external_contact.product,
            second.external_contact.product,
        )
        assert other is not original
        assert other.get_product_album_list is not original.get_product_album_list
    finally:
        for app in (first, second):
            if client_class is Client:
                app.close()
            else:
                asyncio.run(app.aclose())


@pytest.mark.parametrize("asynchronous", [False, True])
def test_request_guards(asynchronous):
    """拒绝已知路径的绕行、凭据覆盖和不规范地址.

    Args:
        asynchronous: 是否使用异步传输。
    """
    seen = []

    def respond(request):
        """模拟取证和业务超时.

        Args:
            request: 通过 HTTPX 的模拟请求。

        Returns:
            短期有效的企业令牌。
        """
        seen.append(request.url.path)
        if request.url.path == "/cgi-bin/gettoken":
            return httpx.Response(
                200, json={"access_token": "token", "expires_in": 600}
            )
        assert request.url.params["access_token"] == "token"
        raise httpx.ReadTimeout("timeout")

    async def exercise():
        """核对两种模式下的本地拒绝和扩展路由的重试规则."""
        transport = httpx.MockTransport(respond)
        with httpx.Client(transport=transport, trust_env=False) as sync:
            async with httpx.AsyncClient(transport=transport, trust_env=False) as aio:
                pool = aio if asynchronous else sync
                cls = AsyncCustomizedClient if asynchronous else CustomizedClient
                app = cls(
                    corp_id="corp",
                    permanent_code="code",
                    http_client=pool,
                    max_retries=3,
                )
                assert not hasattr(app, "hr")
                assert not hasattr(app, "arequest")
                assert not hasattr(app, "close" if asynchronous else "aclose")
                for method, path, options in (
                    ("GET", "/cgi-bin/hr/get_fields", {}),
                    ("GET", "/cgi-bin/HR/get_fields", {}),
                    ("GET", "/cgi-bin/%68r/get_fields", {}),
                    ("GET", "/cgi-bin/x/../hr/get_fields", {}),
                    ("GET", "//example.org/path", {}),
                    ("GET", "/cgi-bin/hr/get_fields?debug=1", {}),
                    ("DELETE", "/cgi-bin/future", {}),
                    ("POST", "/cgi-bin/user/get", {}),
                    ("GET", "/cgi-bin/user/get", {"params": {"userid": ""}}),
                    (
                        "GET",
                        "/cgi-bin/user/get",
                        {"params": {"userid": "u", "access_token": "invalid"}},
                    ),
                    (
                        "POST",
                        "/cgi-bin/message/recall",
                        {"json": {"msgid": "a", "msg_id": "b"}},
                    ),
                    (
                        "POST",
                        "/cgi-bin/message/recall",
                        {"json": {"msgid": "a", "access_token": "invalid"}},
                    ),
                    ("GET", "/cgi-bin/gettoken", {}),
                    (
                        "GET",
                        "/cgi-bin/future",
                        {"params": {"suite_access_token": "invalid"}},
                    ),
                ):
                    with pytest.raises(ValueError):
                        result = app.request(method, path, **options)
                        if asynchronous:
                            await result
                with pytest.raises(ValueError):
                    result = app.message.recall(
                        msg_id="message", access_token="invalid"
                    )
                    if asynchronous:
                        await result
                assert not seen
                with pytest.raises(WorkNetworkError):
                    result = app.request("GET", "/cgi-bin/future")
                    if asynchronous:
                        await result
                assert seen == ["/cgi-bin/gettoken", "/cgi-bin/future"]
                if asynchronous:
                    await app.aclose()
                else:
                    app.close()
                assert not pool.is_closed

    asyncio.run(exercise())


def test_binding_validation():
    """派生操作应在本地校验身份，禁止篡改父级或混用连接模式."""
    with httpx.Client(
        trust_env=False,
        transport=httpx.MockTransport(lambda _: pytest.fail("unexpected network")),
    ) as pool:
        with pytest.raises(TypeError):
            AsyncClient(http_client=pool)
        with pytest.raises(TypeError):
            Client(async_http_client=pool)
        with pytest.raises(ValueError):
            Client(secret="missing-company")
        with Client(corp_id="corp", secret="secret", http_client=pool) as app:
            for agent in (-1, 0, True):
                with pytest.raises(ValueError):
                    app.for_downstream(corp_id="corp", agent_id=agent)
            with pytest.raises(ValueError):
                app.for_downstream(corp_id=" ", agent_id=1)
        with ThirdPartyClient(
            suite_id="s", suite_secret="key", suite_ticket="t", http_client=pool
        ) as suite:
            with pytest.raises(ValueError):
                suite.for_corp(auth_corp_id="x", permanent_code="")
            child = suite.for_corp(auth_corp_id="x", permanent_code="grant")
            assert not hasattr(suite, "user") and hasattr(child.user, "list_id")
            assert not hasattr(suite, "callback") and callable(child.callback)
            assert child.token_manager is suite.token_manager
        with pytest.raises(RuntimeError, match="closed"):
            child.user.list_id()
        with HardwareClient(
            model_id="m", model_secret="s", model_ticket="ticket", http_client=pool
        ) as model:
            with pytest.raises(ValueError):
                model.for_device(device_sn="", device_secret="key")
            device = model.for_device(device_sn="sn", device_secret="key")
            assert not hasattr(model.open_hw.device, "get_device_token")
            assert callable(device.open_hw.device.get_device_token)
            assert not hasattr(device, "callback")
        assert not pool.is_closed


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("customized", [False, True])
@pytest.mark.parametrize("business_type", [0, 1])
def test_downstream_target(asynchronous, customized, business_type):
    """直接取证和派生绑定对目标企业与应用使用相同的严格校验.

    Args:
        asynchronous: 是否使用异步客户端。
        customized: 是否由代开发应用绑定下游。
        business_type: 企业互联或上下游。
    """
    sent = []
    path = "/cgi-bin/corpgroup/corp/gettoken"

    def respond(request):
        """检查上游凭据及目标应用字段，记录每次取证.

        Args:
            request: 取证请求。

        Returns:
            与目标对应的模拟令牌。
        """
        sent.append(request.url.path)
        assert request.url.host == "qyapi.weixin.qq.com"
        if request.url.path == "/cgi-bin/gettoken":
            assert request.method == "GET"
            assert dict(request.url.params) == {
                "corpid": "parent",
                "corpsecret": "sample",
            }
            value = "parent"
        else:
            assert request.method == "POST" and request.url.path == path
            assert dict(request.url.params) == {"access_token": "parent"}
            body = json.loads(request.content)
            assert body == {
                "agentid": 1,
                "corpid": "target",
                "business_type": business_type,
            }
            value = "child"
        return httpx.Response(200, json={"access_token": value, "expires_in": 600})

    async def exercise():
        """先在冷缓存上拒绝非法调用，再验证合法的直接取证和派生取证."""
        cls = (
            (AsyncCustomizedClient if asynchronous else CustomizedClient)
            if customized
            else (AsyncClient if asynchronous else Client)
        )
        options = {"permanent_code" if customized else "secret": "sample"}
        transport = httpx.MockTransport(respond)
        with httpx.Client(transport=transport, trust_env=False) as sync:
            async with httpx.AsyncClient(transport=transport, trust_env=False) as aio:
                app = cls(
                    corp_id="parent",
                    http_client=aio if asynchronous else sync,
                    **options,
                )
                issue = app.corp_group.corp.get_token
                target = dict(corp_id="target", agent_id=1, business_type=business_type)
                for name, values in (
                    ("corp_id", ["", " \t", "\u3000", "\x1c"]),
                    ("agent_id", [-1, 0, True, False, "1", 1.0]),
                    ("business_type", [True, False, 2]),
                ):
                    for value in values:
                        invalid = {**target, name: value}
                        with pytest.raises(ValueError):
                            app.for_downstream(**invalid)
                        with pytest.raises(ValueError):
                            result = issue(**invalid)
                            if asynchronous:
                                await result
                        assert not sent
                child = app.for_downstream(**target)
                assert not sent
                if asynchronous:
                    async with app, child:
                        assert (await issue(**target)).access_token == "child"
                        assert await child.get_access_token() == "child"
                else:
                    with app, child:
                        assert issue(**target).access_token == "child"
                        assert child.get_access_token() == "child"
                assert sent == ["/cgi-bin/gettoken", path, path]

    asyncio.run(exercise())
