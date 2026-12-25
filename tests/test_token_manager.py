"""验证显式共享的令牌管理器、派生身份和连接所有权."""

import asyncio
import json
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier, Event, get_ident
from unittest.mock import Mock

import httpx
import pytest

from wecom_py import (
    AsyncClient,
    AsyncHardwareClient,
    AsyncThirdPartyClient,
    Client,
    CustomizedClient,
    TokenManager,
)
from wecom_py.core.session import MemoryTokenStore
from wecom_py.exceptions import WorkAPIError, WorkSystemError

APP = {"corp_id": "corp", "secret": "sample"}


def token(value="issued"):
    """生成仅在模拟传输中使用的取证响应.

    Args:
        value: 响应中的合成令牌。

    Returns:
        有效期十分钟的取证响应。
    """
    return httpx.Response(200, json={"access_token": value, "expires_in": 600})


def _joined(monkeypatch, manager, count=1):
    """记录异步跟随者已加入同轮取证的时刻.

    Args:
        monkeypatch: 为当前管理器安装观测器。
        manager: 管理共享取证的实例。
        count: 等待加入的跟随者数量，不含首发者。

    Returns:
        指定数量的跟随者完成登记后触发的事件。
    """
    joined = asyncio.Event()
    join = manager._refresh._join

    def observe(key, *, asynchronous):
        """等待真实登记完成后再通知测试.

        Args:
            key: 取证键。
            asynchronous: 是否为异步请求。

        Returns:
            加入的轮次及首发标志。
        """
        nonlocal count
        flight, first = join(key, asynchronous=asynchronous)
        if not first:
            count -= 1
            if not count:
                joined.set()
        return flight, first

    monkeypatch.setattr(manager._refresh, "_join", observe)
    return joined


def test_failed_batch_recovers(monkeypatch):
    """共享同一轮失败，不发业务请求，下一轮立即可成功.

    Args:
        monkeypatch: 确认首轮请求同时在等待取证。
    """

    async def scenario():
        """让八个读取请求在首个取证响应前同时到达."""
        requests = []

        async def send(request):
            """拒绝首轮请求，下一轮提供有效令牌.

            Args:
                request: 当前模拟请求。

            Returns:
                对应调用轮次的模拟响应。
            """
            requests.append(request.url.path)
            if len(requests) == 1:
                await asyncio.wait_for(joined.wait(), 2)
                return httpx.Response(200, json={"errcode": 40013, "errmsg": "mock"})
            return token()

        async with httpx.AsyncClient(
            transport=httpx.MockTransport(send), trust_env=False
        ) as pool:
            async with AsyncClient(**APP, http_client=pool) as app:
                joined = _joined(monkeypatch, app.token_manager, count=7)
                results = await asyncio.gather(
                    *(app.user.get(user_id="x") for _ in range(8)),
                    return_exceptions=True,
                )
                assert all(
                    isinstance(r, WorkAPIError) and r.code == 40013 for r in results
                )
                assert requests == ["/cgi-bin/gettoken"]
                assert await app.get_access_token() == "issued"
                assert requests == ["/cgi-bin/gettoken"] * 2

    asyncio.run(scenario())


@pytest.mark.parametrize("mode", ["sync", "async", "mixed"])
@pytest.mark.parametrize("success", [True, False])
def test_batch_across_event_loops(monkeypatch, mode, success):
    """八个独立调用共享同轮取证结果，业务请求仍逐个执行.

    Args:
        monkeypatch: 确保取证前所有参与者均已加入。
        mode: 同步、异步或混合调用。
        success: 当前轮次是否成功取证。
    """
    manager = TokenManager()
    join = manager._refresh._join
    ready = Barrier(8, timeout=5)
    calls = []

    def register(key, *, asynchronous):
        """将每个独立线程停在已加入但尚未发起取证的时刻.

        Args:
            key: 取证键。
            asynchronous: 当前线程是否使用异步客户端。

        Returns:
            本轮取证和首发标志。
        """
        result = join(key, asynchronous=asynchronous)
        ready.wait()
        return result

    def respond(request):
        """模拟凭据交换和成员读取.

        Args:
            request: 当前身份的请求。

        Returns:
            对应的成功或失败结果。
        """
        calls.append(request.url.path)
        if request.url.path == "/cgi-bin/gettoken":
            return token() if success else httpx.Response(200, json={"errcode": 40013})
        assert request.url.params["access_token"] == "issued"
        return httpx.Response(200, json={"userid": request.url.params["userid"]})

    async def acquire(member):
        """在自己的事件循环和连接池中尝试读取成员.

        Args:
            member: 测试成员标识。
        """
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(respond), trust_env=False
        ) as pool:
            async with AsyncClient(
                **APP, token_manager=manager, http_client=pool
            ) as app:
                assert (await app.user.get(user_id=member)).user_id == member

    def worker(index):
        """分别使用同步和异步客户端，验证同一轮结果.

        Args:
            index: 调用者编号，混合模式中偶数为同步，奇数为异步。
        """
        member = f"member-{index}"
        try:
            if mode == "async" or (mode == "mixed" and index % 2):
                asyncio.run(acquire(member))
            else:
                with httpx.Client(
                    transport=httpx.MockTransport(respond), trust_env=False
                ) as pool:
                    with Client(**APP, token_manager=manager, http_client=pool) as app:
                        assert app.user.get(user_id=member).user_id == member
        except WorkAPIError as exc:
            assert not success and exc.code == 40013
        else:
            assert success

    monkeypatch.setattr(manager._refresh, "_join", register)
    with ThreadPoolExecutor(max_workers=ready.parties) as executor:
        list(executor.map(worker, range(ready.parties)))
    assert calls == ["/cgi-bin/gettoken"] + ["/cgi-bin/user/get"] * (
        8 if success else 0
    )
    if not success:
        monkeypatch.setattr(manager._refresh, "_join", join)
        success = True
        worker(0 if mode == "sync" else 1)
        assert calls[1:] == ["/cgi-bin/gettoken", "/cgi-bin/user/get"]


@pytest.mark.parametrize("cancel", ["first", "waiter", "all"])
def test_cancellation(monkeypatch, cancel):
    """取消单个调用者不重启取证，全部取消不遗留任务.

    Args:
        monkeypatch: 确认跟随者已经加入取证。
        cancel: 取消发起者、普通等待者或全体调用者。
    """

    async def scenario():
        """在取证已经开始时取消选中的调用者."""
        started, release = asyncio.Event(), asyncio.Event()
        seen = []

        async def send(request):
            """在可控制的时间点提供令牌或成员结果.

            Args:
                request: 当前模拟请求。

            Returns:
                令牌或成员信息。
            """
            if request.url.path == "/cgi-bin/gettoken":
                seen.append("issue")
                started.set()
                await release.wait()
                return token()
            seen.append(request.url.params["userid"])
            return httpx.Response(200, json={"userid": "member"})

        async with httpx.AsyncClient(
            transport=httpx.MockTransport(send), trust_env=False
        ) as pool:
            async with AsyncClient(**APP, http_client=pool) as app:
                joined = _joined(monkeypatch, app.token_manager)
                users = app.user
                owner = asyncio.create_task(users.get(user_id="first"))
                await asyncio.wait_for(started.wait(), 2)
                waiter = asyncio.create_task(users.get(user_id="waiter"))
                await asyncio.wait_for(joined.wait(), 2)
                if cancel in ("all", "first"):
                    owner.cancel()
                if cancel in ("all", "waiter"):
                    waiter.cancel()
                if cancel != "all":
                    release.set()
                replies = await asyncio.gather(owner, waiter, return_exceptions=True)
                assert sum(isinstance(r, asyncio.CancelledError) for r in replies) == (
                    2 if cancel == "all" else 1
                )
                expected = {"first": ["waiter"], "waiter": ["first"], "all": []}
                assert seen == ["issue", *expected[cancel]]
            assert not app._session._refresh_tasks
            assert not pool.is_closed

    asyncio.run(asyncio.wait_for(scenario(), 5))


@pytest.mark.parametrize("device", [False, True], ids=["corp", "device"])
@pytest.mark.parametrize("cancel", ["first", "close", "waiter", "all", "sibling"])
def test_shared_refresh(monkeypatch, device, cancel):
    """首个派生客户端退出不影响其他调用者依赖的两段取证.

    Args:
        monkeypatch: 确认两个派生客户端都已加入取证。
        device: 使用硬件型号和设备，或套件和授权企业。
        cancel: 取消首位、取消并关闭首位、取消跟随者、取消全部或仅留另一目标。
    """
    parent_kind, child_kind = ("model", "device") if device else ("suite", "corp")
    parent_key = f"{parent_kind}_access_token"
    child_key = "device_access_token" if device else "access_token"
    target = "other" if cancel == "sibling" else "shared"
    calls = []

    async def scenario():
        """暂停上级取证，等取消与关闭完成后才发放上级令牌."""
        started, release = asyncio.Event(), asyncio.Event()

        async def respond(request):
            """为两段取证分别签发对应身份的令牌，验证业务请求仅用目标令牌.

            Args:
                request: 上级、派生身份或业务请求。

            Returns:
                对应凭据或业务成功结果。
            """
            name = request.url.path.rsplit("/", 1)[1]
            calls.append(name)
            if name == f"get_{parent_kind}_token":
                started.set()
                await asyncio.wait_for(release.wait(), 5)
                data = {parent_key: "parent", "expires_in": 600}
            elif name == f"get_{child_kind}_token":
                assert request.url.params[parent_key] == "parent"
                field = "device_sn" if device else "auth_corpid"
                assert json.loads(request.content)[field] == target
                data = {child_key: target, "expires_in": 600}
            else:
                assert request.url.params[child_key] == target
                data = {"errcode": 0}
            return httpx.Response(200, json=data)

        async with httpx.AsyncClient(
            transport=httpx.MockTransport(respond), trust_env=False
        ) as pool:
            if device:
                root = AsyncHardwareClient(
                    model_id="model",
                    model_secret="secret",
                    model_ticket="ticket",
                    http_client=pool,
                )
                first, second = [
                    root.for_device(device_sn=name, device_secret="secret")
                    for name in ("shared", target)
                ]
            else:
                root = AsyncThirdPartyClient(
                    suite_id="suite",
                    suite_secret="secret",
                    suite_ticket="ticket",
                    http_client=pool,
                )
                first, second = [
                    root.for_corp(auth_corp_id=name, permanent_code="code")
                    for name in ("shared", target)
                ]
            async with root, first, second:
                joined = _joined(monkeypatch, root.token_manager)
                owner = asyncio.create_task(_read(first, device))
                await asyncio.wait_for(started.wait(), 2)
                waiter = asyncio.create_task(_read(second, device))
                try:
                    await asyncio.wait_for(joined.wait(), 2)
                    cancelled = [waiter if cancel == "waiter" else owner]
                    if cancel == "all":
                        cancelled.append(waiter)
                    for task in cancelled:
                        task.cancel()
                    for task in cancelled:
                        with pytest.raises(asyncio.CancelledError):
                            await task
                    if cancel in ("close", "sibling"):
                        await asyncio.wait_for(first.aclose(), 2)
                        with pytest.raises(RuntimeError, match="closed"):
                            await _read(first, device)
                finally:
                    if cancel != "all":
                        release.set()
                if cancel != "all":
                    remaining = owner if cancel == "waiter" else waiter
                    assert (await remaining).err_code == 0
            assert not root._session._refresh_tasks and not pool.is_closed

    asyncio.run(asyncio.wait_for(scenario(), 8))
    expected = [f"get_{parent_kind}_token"]
    if cancel != "all":
        expected.extend(
            [f"get_{child_kind}_token", "get_userinfo_by_page" if device else "get"]
        )
    assert calls == expected


async def _read(client, device):
    """使用需要两段取证的业务资源.

    Args:
        client: 已绑定目标的异步客户端。
        device: 选择设备查询或授权企业成员查询。

    Returns:
        当前目标的业务响应。
    """
    if device:
        return await client.open_hw.device.get_user_info_by_page()
    return await client.user.get(user_id="member")


def test_close_during_shared_write(monkeypatch):
    """写入开始后即使等待者全部退出，新调用仍加入原轮次，根关闭等待发布.

    Args:
        monkeypatch: 确认重新加入的等待者已登记。
    """
    started, release = Event(), Event()
    writes, registered = [], []
    respond = Mock(return_value=token())

    class Store(MemoryTokenStore):
        """暂停同步后端的令牌提交."""

        def set(self, key, value):
            """直到允许提交时才使新版本可见.

            Args:
                key: 缓存键。
                value: 待写入的记录。
            """
            writes.append(key)
            started.set()
            assert release.wait(5)
            super().set(key, value)

    async def scenario():
        """写入期间取消首个请求，等待新调用登记和关闭启动后才放行存储."""
        closing = asyncio.Event()
        manager = TokenManager(Store())
        joined = _joined(monkeypatch, manager)

        async def close():
            """确认根会话返回时已发布本轮共享结果."""
            closing.set()
            await root.aclose()
            assert published.done()

        async with httpx.AsyncClient(
            transport=httpx.MockTransport(respond), trust_env=False
        ) as pool:
            options = dict(**APP, http_client=pool, token_manager=manager)
            async with AsyncClient(**options) as root, AsyncClient(**options) as peer:
                owner = asyncio.create_task(root.get_access_token())
                try:
                    assert await asyncio.to_thread(started.wait, 2)
                    pending = root._session._refresh_tasks.values()
                    (published,) = pending
                    published.add_done_callback(
                        lambda done: registered.append(done in pending)
                    )
                    owner.cancel()
                    with pytest.raises(asyncio.CancelledError):
                        await owner
                    waiter = asyncio.create_task(peer.get_access_token())
                    await asyncio.wait_for(joined.wait(), 2)
                    closer = asyncio.create_task(close())
                    await asyncio.wait_for(closing.wait(), 2)
                    assert not closer.done() and not published.done()
                finally:
                    release.set()
                await closer
                assert await waiter == "issued"
                assert not root._session._refresh_tasks and not pool.is_closed
                assert await peer.get_access_token() == "issued"

    asyncio.run(asyncio.wait_for(scenario(), 8))
    respond.assert_called_once()
    assert len(writes) == 1 and registered == [True]


def test_abandoned_refresh_cannot_overwrite_new_record():
    """即使传输忽略取消，已经退出的旧轮次也不能覆盖新令牌."""

    async def scenario():
        """先完成新轮次，再放行已经取消的第一次响应."""
        started, release = asyncio.Event(), asyncio.Event()
        manager = TokenManager()
        calls = []

        async def send(request):
            """模拟未及时响应取消的传输.

            Args:
                request: 当前取证请求。

            Returns:
                新旧轮次对应的令牌。
            """
            calls.append(request.url.path)
            if len(calls) != 1:
                return token("new")
            started.set()
            try:
                await release.wait()
            except asyncio.CancelledError:
                await release.wait()
            return token("old")

        async with httpx.AsyncClient(
            transport=httpx.MockTransport(send), trust_env=False
        ) as pool:
            options = dict(**APP, token_manager=manager, http_client=pool)
            async with AsyncClient(**options) as client:
                pending = asyncio.create_task(client.get_access_token())
                await started.wait()
                pending.cancel()
                with pytest.raises(asyncio.CancelledError):
                    await pending
                try:
                    assert await client.get_access_token() == "new"
                finally:
                    release.set()
            async with AsyncClient(**options) as other:
                assert await other.get_access_token() == "new"
            assert len(calls) == 2

    asyncio.run(asyncio.wait_for(scenario(), 5))


def test_shared_across_threads_and_loops(monkeypatch):
    """异步首发，工作线程同步等待，循环线程误用同步方法立即报错.

    Args:
        monkeypatch: 记录同步线程真正加入取证的时刻。
    """
    manager = TokenManager()
    joined = Event()
    join = manager._refresh._join

    def observe(key, *, asynchronous):
        """让异步测试等待同步调用加入，避免依赖睡眠时长.

        Args:
            key: 取证键。
            asynchronous: 是否为异步调用。

        Returns:
            加入的轮次和首发标志。
        """
        result = join(key, asynchronous=asynchronous)
        if not asynchronous:
            joined.set()
        return result

    monkeypatch.setattr(manager._refresh, "_join", observe)

    async def scenario():
        """让两个各自管理连接的客户端显式共享取证."""
        calls = []
        started, release = asyncio.Event(), asyncio.Event()

        async def send(request):
            """等待另一个线程加入共享取证.

            Args:
                request: 模拟取证请求。

            Returns:
                合成令牌。
            """
            calls.append(request.url.path)
            started.set()
            await release.wait()
            return token()

        with httpx.Client(
            transport=httpx.MockTransport(lambda _: pytest.fail("duplicate issue")),
            trust_env=False,
        ) as sync:
            async with httpx.AsyncClient(
                transport=httpx.MockTransport(send), trust_env=False
            ) as aio:
                with Client(**APP, token_manager=manager, http_client=sync) as app:
                    async with AsyncClient(
                        **APP, token_manager=manager, http_client=aio
                    ) as other:
                        owner = asyncio.create_task(other.get_access_token())
                        await asyncio.wait_for(started.wait(), 2)
                        with pytest.raises(RuntimeError, match="own thread"):
                            app.get_access_token()
                        waiting = asyncio.create_task(
                            asyncio.to_thread(app.get_access_token)
                        )
                        try:
                            assert await asyncio.to_thread(joined.wait, 2)
                            owner.cancel()
                        finally:
                            release.set()
                        with pytest.raises(asyncio.CancelledError):
                            await owner
                        assert await waiting == "issued"
                    assert app.get_access_token() == "issued"
        assert calls == ["/cgi-bin/gettoken"]

    asyncio.run(asyncio.wait_for(scenario(), 5))


@pytest.mark.parametrize("atomic", [False, True])
def test_isolated_bindings_and_rejection(monkeypatch, atomic):
    """相同目标可复用，不同身份隔离，旧拒绝不得清除相同文本的新令牌.

    Args:
        monkeypatch: 固定取证时间以保证两次发放的有效期完全相同。
        atomic: 存储后端是否提供按记录内容原子作废的操作。
    """
    monkeypatch.setattr("wecom_py._session.time", lambda: 100)
    monkeypatch.setattr("wecom_py.core.session.time", lambda: 100)
    calls = []
    store = MemoryTokenStore()
    if not atomic:
        monkeypatch.setattr(store, "discard_if_equal", None)
    manager = TokenManager(store)
    manager.token_store.set("access_token", "not-for-sharing")

    def send(request):
        """签发相同文本以验证版本判断独立于令牌值.

        Args:
            request: 模拟取证请求。

        Returns:
            上游或下游的合成凭据。
        """
        calls.append(request.url.path)
        return token()

    with httpx.Client(transport=httpx.MockTransport(send), trust_env=False) as pool:
        options = dict(token_manager=manager, http_client=pool)
        with Client(**APP, **options) as app:
            key, record, value = app._session._token_record("corp")
            assert value == "issued"
            app._session._discard_token(key, record)
            assert app.get_access_token() == "issued"
            app._session._discard_token(key, record)
            assert app.get_access_token() == "issued"
            assert len(calls) == 2
            for extra in [
                Client.for_contact_sync(**APP, **options),
                CustomizedClient(corp_id="corp", permanent_code="sample", **options),
            ]:
                with extra:
                    assert extra.get_access_token() == "issued"
            assert len(calls) == 4
            for business in (0, 0, 1):
                child = app.for_downstream(
                    corp_id="target", agent_id=1, business_type=business
                )
                assert child.get_access_token() == "issued"
                assert child._session._client is pool
                child.close()
            assert len(calls) == 6
            with Client(corp_id="another", secret="sample", **options) as other:
                child = other.for_downstream(corp_id="target", agent_id=1)
                assert child.get_access_token() == "issued"
                assert len(calls) == 8
            with pytest.raises(RuntimeError, match="closed"):
                child.get_access_token()
        assert not pool.is_closed
    assert manager.token_store.get("access_token") == "not-for-sharing"


def test_lazy_pools_and_manager_ownership():
    """无请求的客户端及其派生对象不提前分配任何连接."""
    with Client(**APP) as first, Client(**APP) as second:
        assert first.token_manager is not second.token_manager
        child = first.for_downstream(corp_id="target", agent_id=1)
        assert child.token_manager is first.token_manager
        assert first._session._sync_http is None and first._session._async_http is None
        assert child._session._sync_http is None and child._session._async_http is None
        with pytest.raises(ValueError, match="token_manager"):
            Client(**APP, token_store=MemoryTokenStore(), token_manager=TokenManager())


def test_async_store_errors_are_sanitized():
    """外部存储操作不阻塞事件循环，错误信息不回传私密内容."""
    owner = get_ident()
    reads = []

    class Store(MemoryTokenStore):
        """模拟可能阻塞并返回敏感错误的外部存储."""

        def get(self, key):
            """记录运行线程并模拟存储故障.

            Args:
                key: 读取的缓存键。

            Raises:
                RuntimeError: 模拟外部服务故障。
            """
            reads.append((get_ident(), key))
            raise RuntimeError("private backend")

    async def scenario():
        """占满默认线程池以确保共享取证能独立访问外部存储."""
        loop = asyncio.get_running_loop()
        loop.set_default_executor(ThreadPoolExecutor(max_workers=1))
        release = Event()
        blocked = loop.run_in_executor(None, release.wait, 3)
        try:
            async with AsyncClient(**APP, token_store=Store()) as client:
                with pytest.raises(WorkSystemError) as error:
                    await client.get_access_token()
                assert "private" not in str(error.value)
                assert not blocked.done()
        finally:
            release.set()
            await blocked

    asyncio.run(scenario())
    assert len(reads) == 1
    assert reads[0][0] != owner
    assert "sample" not in reads[0][1]


@pytest.mark.parametrize("atomic", [True, False], ids=["atomic", "fallback"])
@pytest.mark.parametrize("failed", [False, True], ids=["renewed", "failed"])
@pytest.mark.parametrize(
    "mode", ["sync", "async", "sync-first", "async-first", "cancel"]
)
def test_invalidation_during_read(monkeypatch, atomic, failed, mode):
    """A 作废旧令牌后，C 不得使用 B 仍在途的缓存快照.

    Args:
        monkeypatch: 观测 C 登记取证的时间点并切换存储的原子能力。
        atomic: 后端是否支持按版本原子作废。
        failed: 是否令重新取证失败，所有等待者应共享同一次失败。
        mode: 读取和等待采用同步、异步或混合调用，另测取消读取者。
    """
    started, captured, release, registered = Event(), Event(), Event(), Event()
    sent = []

    class Store(MemoryTokenStore):
        """在不持锁的情况下暂停一次已复制快照的读取."""

        def get(self, key):
            """复制旧版本后等待测试放行，允许其他读取和作废继续.

            Args:
                key: 待读取的凭据键。

            Returns:
                读取时的快照或空值。
            """
            record = super().get(key)
            if record and not captured.is_set():
                captured.set()
                assert release.wait(8)
            return record

    store = Store()
    if not atomic:
        monkeypatch.setattr(store, "discard_if_equal", None)
    manager = TokenManager(store)

    def respond(request):
        """暂停 A 直到 B 拿到旧快照，并拒绝使用旧令牌的所有查询.

        Args:
            request: 模拟请求。

        Returns:
            凭据、业务拒绝或成员结果。
        """
        assert request.url.host == "qyapi.weixin.qq.com"
        query = request.url.params
        if request.url.path == "/cgi-bin/gettoken":
            if query["corpid"] == "other":
                return token("independent")
            issued = "new" if sent else "old"
            sent.append(("issue", issued))
            if failed and issued == "new":
                return httpx.Response(403, json={"errcode": 40013})
            return token(issued)
        assert request.url.path == "/cgi-bin/user/get"
        sent.append((query["userid"], query["access_token"]))
        if query["userid"] == "A":
            started.set()
            assert captured.wait(4)
        if query["access_token"] == "old":
            return httpx.Response(403, json={"errcode": 42001})
        return httpx.Response(200, json={"userid": query["userid"]})

    async def async_respond(request):
        """让异步模拟传输在线程中等待测试屏障.

        Args:
            request: 模拟请求。

        Returns:
            与同步传输相同的模拟响应。
        """
        return await asyncio.to_thread(respond, request)

    async def scenario():
        """等作废成功且后续查询完成登记后，才允许 B 的读取返回."""
        with httpx.Client(
            transport=httpx.MockTransport(respond), trust_env=False
        ) as sync:
            async with httpx.AsyncClient(
                transport=httpx.MockTransport(async_respond), trust_env=False
            ) as aio:
                with Client(**APP, token_manager=manager, http_client=sync) as app:
                    async with AsyncClient(
                        **APP, token_manager=manager, http_client=aio
                    ) as other:
                        await exercise(app, other, sync)

    async def exercise(app, other, pool):
        """检查阻塞的读取、并发等待者和其他凭据键.

        Args:
            app: 同步客户端。
            other: 使用同一管理器的异步客户端。
            pool: 供另一个企业使用的模拟连接池。
        """
        join = manager._refresh._join

        def observe(key, *, asynchronous):
            """确认 C 完成登记后再通知测试.

            Args:
                key: 凭据键。
                asynchronous: 是否异步等待。

            Returns:
                本轮取证信息和首发标记。
            """
            result = join(key, asynchronous=asynchronous)
            registered.set()
            return result

        sync_read = mode in ("sync", "sync-first")
        sync_wait = mode in ("sync", "async-first")
        first = asyncio.create_task(
            asyncio.to_thread(app.user.get, user_id="A")
            if sync_read
            else other.user.get(user_id="A")
        )
        try:
            assert await asyncio.to_thread(started.wait, 4)
            pending = asyncio.create_task(
                asyncio.to_thread(app.get_access_token)
                if sync_read
                else other.get_access_token()
            )
            with pytest.raises(WorkAPIError) as caught:
                await first
            assert (caught.value.code, caught.value.status_code) == (42001, 403)
            assert not caught.value.credential_discard_failed
            assert not any(store._values.values())
            with Client(
                corp_id="other",
                secret="sample",
                token_manager=manager,
                http_client=pool,
            ) as independent:
                assert (
                    await asyncio.to_thread(independent.get_access_token)
                    == "independent"
                )
            monkeypatch.setattr(manager._refresh, "_join", observe)
            third = asyncio.create_task(
                asyncio.to_thread(app.user.get, user_id="C")
                if sync_wait
                else other.user.get(user_id="C")
            )
            assert await asyncio.to_thread(registered.wait, 4)
            if mode == "cancel":
                pending.cancel()
                with pytest.raises(asyncio.CancelledError):
                    await pending
        finally:
            release.set()
        value, member = await asyncio.gather(pending, third, return_exceptions=True)
        expected = [("issue", "old"), ("A", "old"), ("issue", "new")]
        if failed:
            assert sent == expected
            assert isinstance(member, WorkAPIError) and member.code == 40013
            if mode != "cancel":
                assert isinstance(value, WorkAPIError) and value.code == 40013
        else:
            assert sent == [*expected, ("C", "new")]
            assert member.user_id == "C"
            if mode != "cancel":
                assert value == "new"
        assert not manager._refresh._active

    asyncio.run(asyncio.wait_for(scenario(), 15))
