"""验证外部凭据存储的读写时序、业务拒绝诊断和默认缓存的物理淘汰."""

import asyncio
import json
from types import SimpleNamespace
from unittest.mock import Mock

import httpx
import pytest

from wecom_py import (
    AsyncClient,
    Client,
    ThirdPartyClient,
    WorkAPIError,
    WorkSystemError,
)

TOKEN = "/cgi-bin/gettoken"
MEMBER = "/cgi-bin/user/get"


@pytest.fixture
def now(monkeypatch):
    """统一控制取证和内存存储读到的时间.

    Args:
        monkeypatch: 替换时钟并在测试后恢复。

    Returns:
        初始为零的可修改秒数。
    """
    seconds = [0]
    monkeypatch.setattr("wecom_py._session.time", lambda: seconds[0])
    monkeypatch.setattr("wecom_py.core.session.time", lambda: seconds[0])
    return seconds


@pytest.fixture(params=[False, True], ids=["sync", "async"])
def application(request):
    """使用同一外部存储观察各次调用的令牌交换和业务请求.

    Args:
        request: 参数指定是否使用异步客户端。

    Returns:
        执行一次调用的函数和由模拟传输记录的实际请求路径。
    """
    paths = []

    def respond(req):
        """每次取证都发放十秒令牌，模拟业务接口明确拒绝该令牌.

        Args:
            req: 被模拟传输接收的请求。

        Returns:
            令牌或带有业务错误的 HTTP 403 响应。
        """
        paths.append(req.url.path)
        if req.url.path == TOKEN:
            token = f"issued-{paths.count(TOKEN)}"
            return httpx.Response(200, json={"access_token": token, "expires_in": 10})
        assert req.url.path == MEMBER
        return httpx.Response(403, json={"errcode": 42001, "errmsg": "expired"})

    def call(store, *, business=False):
        """在独立的连接池上复用传入的存储.

        Args:
            store: 外部存储后端。
            business: 通过成员读取触发取证，默认只读取令牌。

        Returns:
            令牌或成员响应。
        """
        options = dict(corp_id="example", secret="sample", token_store=store)
        transport = httpx.MockTransport(respond)

        def invoke(app):
            """选择相同的同步或异步业务入口.

            Args:
                app: 配置完成的应用客户端。

            Returns:
                同步调用结果或异步协程。
            """
            return (
                app.user.get(user_id="member") if business else app.get_access_token()
            )

        async def exercise():
            """在单次事件循环内管理异步连接.

            Returns:
                异步客户端等待后的调用结果。
            """
            async with httpx.AsyncClient(transport=transport, trust_env=False) as pool:
                async with AsyncClient(http_client=pool, **options) as app:
                    return await invoke(app)

        if request.param:
            return asyncio.run(exercise())
        with httpx.Client(transport=transport, trust_env=False) as pool:
            with Client(http_client=pool, **options) as app:
                return invoke(app)

    return call, paths


@pytest.mark.parametrize("finish", [9, 12], ids=["refresh-boundary", "expired"])
def test_slow_read(application, now, finish):
    """读取在提前刷新点或过期后完成时不能返回旧记录.

    Args:
        application: 取证调用和请求记录。
        now: 模拟的当前秒数。
        finish: 从第八秒发起的缓存读取实际返回的时间。
    """
    call, paths = application
    values = {}
    store = SimpleNamespace(get=values.get, set=values.__setitem__)
    assert call(store) == "issued-1"
    now[0] = 8
    assert call(store) == "issued-1"

    def delayed(key):
        """返回存储中已有的值，同时推进时间.

        Args:
            key: 当前身份的键。

        Returns:
            读取开始时保存的记录。
        """
        record = values[key]
        now[0] = finish
        return record

    store.get = delayed
    assert call(store) == "issued-2"
    assert paths == [TOKEN, TOKEN]


@pytest.mark.parametrize("renewed", [False, True], ids=["unchanged", "replaced"])
def test_slow_write(application, now, renewed):
    """慢写耗尽有效期时中止业务发送，新版本仍可复用，过期值需重取.

    Args:
        application: 取证调用和请求记录。
        now: 模拟的当前秒数。
        renewed: 写入返回前是否已有其他写入者保存同值的新版本。
    """
    call, paths = application
    values = {}

    def delayed(key, value):
        """模拟写回完成前到达绝对过期点以及其他进程的续期.

        Args:
            key: 当前身份的键。
            value: 取证结果或兼容存储的清空标记。
        """
        values[key] = value
        if value:
            now[0] = 10
            if renewed:
                record = dict(json.loads(value), version="new", refresh_at=19)
                values[key] = json.dumps(record)

    store = SimpleNamespace(get=values.get, set=delayed)
    with pytest.raises(WorkSystemError):
        call(store, business=True)
    assert paths == [TOKEN]
    if renewed:
        (saved,) = values.values()
        assert json.loads(saved)["version"] == "new"
        assert call(store) == "issued-1"
        assert paths == [TOKEN]
    else:
        assert list(values.values()) == [""]
        assert call(store) == "issued-2"
        assert paths == [TOKEN, TOKEN]


@pytest.mark.parametrize("operation", ["get", "set"])
def test_initial_store_failure(application, operation):
    """首次读写失败仍抛出脱敏的存储异常，不提交业务请求.

    Args:
        application: 成员读取调用和请求记录。
        operation: 故障发生的存储操作。
    """
    call, paths = application
    store = SimpleNamespace(get=Mock(return_value=None), set=Mock())
    getattr(store, operation).side_effect = OSError("private-store-marker")
    with pytest.raises(WorkSystemError) as caught:
        call(store, business=True)
    assert "private-store-marker" not in str(caught.value)
    assert paths == ([] if operation == "get" else [TOKEN])


def test_default_store_expiry(now):
    """十家授权企业及套件在绝对期限淘汰，提前刷新点不提前删除.

    Args:
        now: 同时驱动两级取证和内存存储的时钟。
    """

    def respond(request):
        """对两级取证签发相同有效期的模拟令牌.

        Args:
            request: 套件或授权企业取证请求。

        Returns:
            有效期十秒的对应令牌。
        """
        suite = request.url.path == "/cgi-bin/service/get_suite_token"
        field = "suite_access_token" if suite else "access_token"
        return httpx.Response(200, json={field: "sample", "expires_in": 10})

    with httpx.Client(transport=httpx.MockTransport(respond), trust_env=False) as pool:
        with ThirdPartyClient(
            suite_id="suite",
            suite_secret="sample",
            suite_ticket="ticket",
            http_client=pool,
        ) as suite:
            for index in range(10):
                with suite.for_corp(
                    auth_corp_id=str(index), permanent_code="grant"
                ) as app:
                    assert app.get_access_token() == "sample"
            store = suite.token_store
            now[0] = 9
            store.get("other")
            assert len(store._values) == 11
            now[0] = 10
            store.get("other")
            assert not store._values


@pytest.mark.parametrize("backend", ["atomic", "fallback", "success"])
def test_rejection_diagnostics(application, backend):
    """缓存作废失败仍保留原始业务错误，诊断中不包含后端异常.

    Args:
        application: 成员读取调用和请求记录。
        backend: 原子作废失败、兼容写入失败或正常作废对照。
    """
    call, paths = application
    values = {}
    fail = Mock(side_effect=OSError("private-store-marker"))

    def write(key, value):
        """让兼容后端仅在作废时发生故障.

        Args:
            key: 当前身份的键。
            value: 写入记录或清空标记。
        """
        if not value and backend == "fallback":
            fail()
        values[key] = value

    store = SimpleNamespace(get=values.get, set=write)
    if backend == "atomic":
        store.discard_if_equal = fail
    with pytest.raises(WorkAPIError) as caught:
        call(store, business=True)
    error = caught.value
    assert (error.code, error.status_code, error.message) == (42001, 403, "expired")
    assert error.credential_discard_failed is (backend != "success")
    assert error.__cause__ is None and error.__context__ is None
    assert "private-store-marker" not in str(error) + repr(vars(error))
    assert fail.call_count == int(backend != "success")
    assert paths == [TOKEN, MEMBER]


@pytest.mark.parametrize("atomic", [True, False], ids=["atomic", "fallback"])
@pytest.mark.parametrize("old_snapshot", [True, False], ids=["old-read", "new-read"])
def test_rejection_after_external_renewal(atomic, old_snapshot):
    """旧版本的迟到拒绝不作废同值新记录，也不覆盖其他写入者的续期.

    Args:
        atomic: 后端是否提供原子作废。
        old_snapshot: 并发读取返回的是已作废的旧快照还是续期后的新记录。
    """
    values, reads, renewed = {}, [], []

    def read(key):
        """模拟另一个写入者完成续期后，旧请求的拒绝通知才到达.

        Args:
            key: 令牌缓存键。

        Returns:
            当前读取所见的缓存记录。
        """
        reads.append(key)
        record = values.get(key)
        if record and not renewed:
            current = json.dumps(dict(json.loads(record), version="renewed"))
            renewed.append(current)
            values[key] = current
            app._session._discard_token(key, record)
            if not old_snapshot:
                return current
        return record

    def discard(key, rejected):
        """模拟按完整记录原子比较并删除.

        Args:
            key: 令牌缓存键。
            rejected: 被拒绝的记录。
        """
        if values.get(key) == rejected:
            del values[key]

    store = SimpleNamespace(get=read, set=values.__setitem__)
    if atomic:
        store.discard_if_equal = discard
    issue = Mock(
        return_value=httpx.Response(
            200, json={"access_token": "same", "expires_in": 600}
        )
    )
    with httpx.Client(transport=httpx.MockTransport(issue), trust_env=False) as pool:
        with Client(
            corp_id="example", secret="sample", token_store=store, http_client=pool
        ) as app:
            assert app.get_access_token() == "same"
            assert app.get_access_token() == "same"
    issue.assert_called_once()
    assert list(values.values()) == renewed
    assert len(reads) == 2 + int(not atomic) + int(old_snapshot)
