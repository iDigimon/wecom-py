"""用模拟凭据检查宿主日志配置、HTTPX 最终输出及 SDK 异常."""

import asyncio
import logging
import re
from contextlib import AsyncExitStack
from io import StringIO
from pathlib import Path

import httpx
import pytest

from wecom_py import (
    AsyncBotClient,
    AsyncClient,
    AsyncProviderClient,
    BotClient,
    Client,
    ProviderClient,
    WorkAPIError,
)

MARKERS = {
    "corp": "LOG_CORP",
    "secret": "LOG_SECRET",
    "token": "LOG_TOKEN",
    "user": "LOG_USER",
    "webhook": "LOG_WEBHOOK",
    "code": "LOG_CODE",
}
PATHS = [
    "/cgi-bin/gettoken",
    "/cgi-bin/user/get",
    "/cgi-bin/webhook/send",
    "/cgi-bin/miniprogram/jscode2session",
]


@pytest.fixture
def output():
    """隔离宿主日志，测试结束恢复处理器、级别和向上传播设置.

    Yields:
        当前日志器及其最终输出。
    """
    logger = logging.getLogger("httpx")
    level = logger.level
    stream = StringIO()
    logger.setLevel(logging.INFO)
    try:
        yield logger, stream
    finally:
        logger.setLevel(level)


@pytest.mark.parametrize("mode", ["warning", "filtered", "raw"])
@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("borrowed", [False, True])
def test_httpx_output(mode, asynchronous, borrowed, output, monkeypatch):
    """按 README 实际配置日志，保留未保护的 INFO 作为风险对照.

    Args:
        mode: 限制级别、脱敏输出或原始对照。
        asynchronous: 是否使用异步 SDK。
        borrowed: 是否注入调用方管理的 HTTPX 客户端。
        output: 隔离的日志输出。
        monkeypatch: 为 SDK 自建池安装离线传输。
    """
    logger, stream = output
    monkeypatch.setattr(logger, "handlers", [])
    monkeypatch.setattr(logger, "propagate", mode == "filtered")
    if mode != "raw":
        readme = (Path(__file__).parents[1] / "README.md").read_text(encoding="utf-8")
        section = readme.split("## 保护 HTTP 请求日志\n", 1)[1].split("\n## ", 1)[0]
        warning, filtered = re.findall(r"^```python\n(.*?)^```", section, re.M | re.S)
        exec(warning if mode == "warning" else filtered, {})
    if mode == "filtered":
        assert not logger.propagate
        (handler,) = logger.handlers
        handler.setStream(stream)
    else:
        logger.addHandler(logging.StreamHandler(stream))
    logger.info("GET https://example.org/example?keep=yes")
    seen = []

    def reply(request):
        """为取证和业务请求提供响应，最后一次模拟登录码被拒.

        Args:
            request: 模拟的出站请求。

        Returns:
            对应该路径的成功响应或 HTTP 403 业务拒绝。
        """
        path = request.url.path
        seen.append(path)
        if path == PATHS[0]:
            return httpx.Response(
                200, json={"access_token": MARKERS["token"], "expires_in": 600}
            )
        if path == PATHS[-1]:
            return httpx.Response(
                403, json={"errcode": 40029, "errmsg": "invalid code"}
            )
        return httpx.Response(200, json={"errcode": 0})

    pool_type = httpx.AsyncClient if asynchronous else httpx.Client
    original_init = pool_type.__init__
    pools = []

    def init(pool, **options):
        """保留连接池生命周期并阻止真实连接.

        Args:
            pool: 创建中的 HTTPX 实例。
            **options: SDK 的连接配置。
        """
        original_init(
            pool, transport=httpx.MockTransport(reply), trust_env=False, **options
        )
        pools.append(pool)

    monkeypatch.setattr(pool_type, "__init__", init)

    async def exercise():
        """用两种生命周期分别获取凭据、读取成员、发送通知并处理登录失败."""
        async with AsyncExitStack() as stack:
            pool = pool_type() if borrowed else None
            if pool is not None:
                if asynchronous:
                    await stack.enter_async_context(pool)
                else:
                    stack.enter_context(pool)
            cls = AsyncClient if asynchronous else Client
            client = cls(
                corp_id=MARKERS["corp"], secret=MARKERS["secret"], http_client=pool
            )
            if asynchronous:
                await stack.enter_async_context(client)
            else:
                stack.enter_context(client)
            for method, fields in (
                (client.user.get, {"user_id": MARKERS["user"]}),
                (
                    client.webhook.send,
                    {
                        "key": MARKERS["webhook"],
                        "msg_type": "text",
                        "text": {"content": "example"},
                    },
                ),
            ):
                result = method(**fields)
                if asynchronous:
                    await result
            with pytest.raises(WorkAPIError) as caught:
                result = client.mini_program.js_code_to_session(js_code=MARKERS["code"])
                if asynchronous:
                    await result
            error = caught.value
            assert (error.code, error.status_code) == (40029, 403)
            assert all(
                marker not in str(error) + repr(vars(error))
                for marker in MARKERS.values()
            )

    asyncio.run(exercise())
    assert len(pools) == 1 and pools[0].is_closed
    assert seen == PATHS
    text = stream.getvalue()
    if mode == "raw":
        assert all(marker in text for marker in MARKERS.values())
    else:
        assert all(marker not in text for marker in MARKERS.values())
    if mode == "warning":
        assert not text
    if mode == "filtered":
        assert "https://example.org/example?keep=yes" in text
        assert all(path in text and path + "?" not in text for path in PATHS)
        assert "403" in text and "200" in text


@pytest.mark.parametrize("asynchronous", [False, True])
def test_misplaced_credentials(asynchronous, caplog, monkeypatch):
    """在签名、取证和发送前拒绝未声明的凭据，错误和日志均不含原值.

    Args:
        asynchronous: 是否使用异步连接和客户端。
        caplog: 记录 HTTPX 与 SDK 的日志。
        monkeypatch: 阻止订单签名方法实际执行。
    """
    caplog.set_level(logging.INFO, logger="httpx")
    marker = "MISPLACED_CREDENTIAL"
    calls = []

    def unexpected(request):
        """标记不应发生的传输.

        Args:
            request: 本应被客户端拒绝的请求。
        """
        calls.append(request.url.path)
        pytest.fail("Unexpected HTTP request")

    async def reject(method, *args, **kwargs):
        """检查凭据不会随异常展示.

        Args:
            method: 待验证的同步或异步入口。
            *args: 位置参数。
            **kwargs: 请求字段。
        """
        with pytest.raises(ValueError) as error:
            result = method(*args, **kwargs)
            if asynchronous:
                await result
        assert marker not in str(error.value)
        assert not calls

    async def exercise():
        """在同一借用连接上覆盖构造时和使用中指定的默认参数."""

        class Pool(httpx.Client):
            """模拟存在但布尔值为假的调用方连接池."""

            def __bool__(self):
                """提供调用方自定义的真假值.

                Returns:
                    表示空闲连接池的 False。
                """
                return False

        async with AsyncExitStack() as stack:
            transport = httpx.MockTransport(unexpected)
            if asynchronous:
                pool = await stack.enter_async_context(
                    httpx.AsyncClient(transport=transport, trust_env=False)
                )
            else:
                pool = stack.enter_context(Pool(transport=transport, trust_env=False))
            cls = AsyncClient if asynchronous else Client
            provider = AsyncProviderClient if asynchronous else ProviderClient
            app = cls(corp_id="corp", secret="app", http_client=pool)
            robot = AsyncBotClient if asynchronous else BotClient
            bot = robot(bot_id="bot", secret="app", http_client=pool)
            shop = provider(
                corp_id="corp",
                provider_secret="sample",
                pay_key="sample",
                http_client=pool,
            )

            def unexpected_signature(*args):
                """拒绝在检查误传的凭据之前计算订单签名.

                Args:
                    *args: 签名输入。
                """
                pytest.fail("Unexpected signing")

            monkeypatch.setattr("wecom_py._identity.hmac.digest", unexpected_signature)
            monkeypatch.setattr(
                "wecom_py._identity.secrets.token_hex", unexpected_signature
            )
            for key in (
                "permanent_code",
                "suite_ticket",
                "model_ticket",
                "pay_key",
                "secret",
                "corp_secret",
                "access_token",
            ):
                fields = {key: marker}
                await reject(app.message.recall, msg_id="msg", **fields)
                await reject(
                    app.request,
                    "POST",
                    "/cgi-bin/message/recall",
                    json={"msgid": "msg", **fields},
                )
                await reject(app.request, "GET", "/cgi-bin/future", params=fields)
                await reject(app.request, "POST", "/cgi-bin/future", json=fields)
                await reject(shop.pay_tool.get_order_detail, order_id="order", **fields)
                pool.params = fields
                with pytest.raises(ValueError) as error:
                    cls(http_client=pool)
                assert marker not in str(error.value)
                await reject(app.user.get, user_id="member")
                await reject(
                    app.webhook.send,
                    key="test",
                    msg_type="text",
                    text={"content": "test"},
                )
                await reject(shop.pay_tool.get_order_detail, order_id="order")
                await reject(bot.ai_bot.get_token)
                pool.params = {}

    asyncio.run(exercise())
    assert marker not in caplog.text


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("stage", ["token", "retry"])
def test_changed_pool_params(asynchronous, stage, retry_waits):
    """在取证或重试等待期间改动借用池的默认参数，后续请求必须被拦截.

    Args:
        asynchronous: 是否使用异步传输。
        stage: 在取证完成或首次业务请求后更改连接池。
        retry_waits: 跳过重试等待。
    """
    calls = []

    def reply(request):
        """模拟连接池在相邻两次传输之间被修改.

        Args:
            request: 取证或业务请求。

        Returns:
            有效凭据或触发重试的网关错误。
        """
        assert "permanent_code" not in request.url.params
        calls.append(request.url.path)
        if len(calls) == (1 if stage == "token" else 2):
            pool.params = {"permanent_code": "misplaced"}
        if request.url.path == PATHS[0]:
            return httpx.Response(200, json={"access_token": "app", "expires_in": 600})
        return httpx.Response(503)

    async def exercise():
        """同一业务读取涉及多次发送，每次发送前都应检查默认参数."""
        with pytest.raises(ValueError):
            if asynchronous:
                async with pool, AsyncClient(**options) as client:
                    await client.user.get(user_id="member")
            else:
                with pool, Client(**options) as client:
                    client.user.get(user_id="member")

    pool_type = httpx.AsyncClient if asynchronous else httpx.Client
    pool = pool_type(transport=httpx.MockTransport(reply), trust_env=False)
    options = dict(corp_id="corp", secret="sample", max_retries=1, http_client=pool)
    asyncio.run(exercise())
    assert calls == PATHS[: 1 if stage == "token" else 2]
