"""按上游应用类型验证下游资源、低层请求和凭据隔离."""

import asyncio
import json
from contextlib import AsyncExitStack
from datetime import date
from pathlib import Path

import httpx
import pytest

from wecom_py import AsyncClient, AsyncCustomizedClient, Client, CustomizedClient

FIXTURES = Path(__file__).resolve().parent / "fixtures"
UPSTREAM = "/cgi-bin/gettoken"
DOWNSTREAM = "/cgi-bin/corpgroup/corp/gettoken"
TRANSFER = "/cgi-bin/miniprogram/transfer_session"


def _records(name):
    """按稳定 ID 加载独立的离线样例，拒绝重复记录.

    Args:
        name: 不带扩展名的样例文件名。

    Returns:
        以接口 ID 为键的记录。
    """
    lines = (FIXTURES / f"{name}.jsonl").read_text(encoding="utf-8").splitlines()
    records = {row["id"]: row for row in map(json.loads, lines)}
    assert len(records) == len(lines)
    return records


# 仅复用已有契约和样例的报文信息。上游权限预期独立于生成目录。
POLICIES = _records("downstream")
CONTRACTS = _records("contracts")
CASES = _records("routes")
# 上游专属操作直接列出允许的应用，两种下游绑定均不得调用。
UPSTREAM_ONLY = {
    "corp_group.corp.get_chain_corp_info": ["self-built", "customized"],
    "corp_group.corp.get_chain_corp_info_list": ["self-built", "customized"],
    "corp_group.corp.get_chain_group": ["self-built", "customized"],
    "corp_group.corp.get_chain_list": ["self-built", "customized"],
    "corp_group.corp.get_chain_user_custom_id": ["self-built", "customized"],
    "corp_group.corp.list_app_share_info": ["self-built", "third-party"],
    "corp_group.corp.remove_corp": ["self-built"],
    "corp_group.get_corp_shared_chain_list": ["self-built", "customized"],
    "corp_group.union_id_to_external_user_id": ["self-built", "customized"],
}


def test_downstream_inventory():
    """保留逐项核对的来源权限、依据和专用入口例外."""
    assert len(POLICIES) == 132
    assert len(UPSTREAM_ONLY) == 9 and POLICIES.keys().isdisjoint(UPSTREAM_ONLY)
    for key, roles in UPSTREAM_ONLY.items():
        assert CONTRACTS[key]["roles"] == roles
        assert CONTRACTS[key]["credential"] == "corp"
    assert CONTRACTS["corp_group.corp.remove_corp"]["retry"] is False
    for key in (
        "agent.get",
        "user.get",
        "external_contact.add_msg_template",
        "cgi_bin.get_js_api_ticket",
    ):
        assert {"downstream", "customized-downstream"} <= set(CONTRACTS[key]["roles"])
    assert {key for key, rule in POLICIES.items() if rule["dedicated"]} == {
        "mini_app_pay.upload_image"
    }
    for key, rule in POLICIES.items():
        assert rule["upstream"] == {"self-built": True, "customized": False}
        assert rule["source_url"] == CONTRACTS[key]["source_url"]
        assert date.fromisoformat(rule["checked_on"])
        if key.startswith("hr."):
            assert rule["permission_url"] == (
                "https://developer.work.weixin.qq.com/document/path/99130"
            )


def _resource(child, path, allowed):
    """检查目录和属性是否同时遵守权限，允许整个子资源被隐藏.

    Args:
        child: 下游客户端。
        path: 从客户端开始的公开方法路径。
        allowed: 本次绑定是否允许该资源方法。

    Returns:
        允许访问时返回绑定方法，拒绝时返回 None。
    """
    scope = child
    for name in path.split("."):
        if name not in dir(scope):
            assert not allowed, path
            with pytest.raises(AttributeError):
                getattr(scope, name)
            return None
        scope = getattr(scope, name)
    assert allowed and callable(scope), path
    return scope


async def _open(stack, client, asynchronous):
    """通过相应的上下文协议管理测试中的连接池和客户端.

    Args:
        stack: 管理当前测试生命周期的退出栈。
        client: 连接池或 SDK 客户端。
        asynchronous: 是否使用异步上下文。

    Returns:
        已进入上下文的实例。
    """
    if asynchronous:
        return await stack.enter_async_context(client)
    return stack.enter_context(client)


async def _invoke(asynchronous, method, *args, **kwargs):
    """调用指定模式的接口.

    Args:
        asynchronous: 是否等待异步结果。
        method: 绑定的客户端方法。
        *args: 低层请求使用的动词和路径。
        **kwargs: 资源或低层方法的关键字参数。

    Returns:
        实际业务响应或令牌。
    """
    result = method(*args, **kwargs)
    return await result if asynchronous else result


def _parent(source, asynchronous, pool):
    """用指定的上游身份建立独立缓存，借用当前模式的连接池.

    Args:
        source: 自建或代开发上游。
        asynchronous: 是否构造异步客户端。
        pool: 本次模拟使用的连接池。

    Returns:
        尚未取证的上游客户端。
    """
    if source == "self-built":
        app = AsyncClient if asynchronous else Client
        return app(corp_id="parent", secret=source, http_client=pool)
    custom = AsyncCustomizedClient if asynchronous else CustomizedClient
    return custom(corp_id="parent", permanent_code=source, http_client=pool)


@pytest.mark.parametrize("key", [*POLICIES, *UPSTREAM_ONLY])
@pytest.mark.parametrize("source", ["self-built", "customized"])
@pytest.mark.parametrize("entry", ["resource", "request"])
def test_downstream_permissions(key, source, entry):
    """覆盖同步与异步、两种业务类型和冷热缓存下的入口权限.

    Args:
        key: 权限样例的稳定 ID。
        source: 自建或代开发上游。
        entry: 资源方法或低层 JSON 请求。
    """
    rule, row, case = POLICIES.get(key), CONTRACTS[key], CASES[key]
    allowed = (
        rule is not None
        and rule["upstream"][source]
        and not (entry == "request" and rule["dedicated"])
    )
    seen = []
    target = {"corpid": "target", "agentid": 1}

    def respond(request):
        """核对两级凭据的取用顺序和业务请求的令牌.

        Args:
            request: 被模拟传输接收的请求。

        Returns:
            本次取证或业务调用的成功响应。
        """
        path = request.url.path
        seen.append(path)
        assert request.url.scheme == "https" and request.url.host == row["host"]
        if path == UPSTREAM:
            assert request.method == "GET"
            assert dict(request.url.params) == {
                "corpid": "parent",
                "corpsecret": source,
            }
            return httpx.Response(200, json={"access_token": "up", "expires_in": 600})
        if path == DOWNSTREAM:
            assert request.method == "POST"
            assert dict(request.url.params) == {"access_token": "up"}
            assert json.loads(request.content) == target
            return httpx.Response(200, json={"access_token": "down", "expires_in": 600})
        assert path == row["path"] and request.method == row["method"]
        assert dict(request.url.params) == {"access_token": "down"}
        if rule["dedicated"]:
            assert b"proof.png" in request.content
        elif case["body"] is not None:
            assert json.loads(request.content) == case["body"]
        else:
            assert not request.content
        return httpx.Response(200, json=case["reply"])

    async def check(child, asynchronous):
        """以相同参数验证冷启动与缓存命中，拒绝时不得访问网络.

        Args:
            child: 本次验证的下游客户端。
            asynchronous: 是否使用异步资源。
        """
        for hot in (False, True):
            if hot:
                seen.clear()
                assert await _invoke(asynchronous, child.get_access_token) == "down"
                assert seen == ([] if allowed else [UPSTREAM, DOWNSTREAM])
            seen.clear()
            if entry == "resource":
                method = _resource(child, rule["resource"] if rule else key, allowed)
                if allowed:
                    arguments = case["arguments"].copy()
                    if rule["dedicated"]:
                        arguments["media"] = ("proof.png", b"example", "image/png")
                    result = await _invoke(asynchronous, method, **arguments)
                    assert type(result).__name__ == row["response"]
                    assert (
                        result.model_dump(by_alias=True, exclude_unset=True)
                        == case["reply"]
                    )
            else:
                args = (asynchronous, child.request, row["method"], row["path"])
                if allowed:
                    assert await _invoke(*args, json=case["body"]) == case["reply"]
                else:
                    with pytest.raises(ValueError):
                        await _invoke(*args, json=case["body"])
            expected = [] if hot else [UPSTREAM, DOWNSTREAM]
            assert seen == ([*expected, row["path"]] if allowed else [])

    async def exercise():
        """每种模式复用一个连接池，每次绑定从独立的空缓存开始."""
        for asynchronous in (False, True):
            pool_type = httpx.AsyncClient if asynchronous else httpx.Client
            async with AsyncExitStack() as stack:
                pool = pool_type(
                    transport=httpx.MockTransport(respond), trust_env=False
                )
                await _open(stack, pool, asynchronous)
                for business in (0, 1):
                    target["business_type"] = business
                    parent = _parent(source, asynchronous, pool)
                    await _open(stack, parent, asynchronous)
                    child = parent.for_downstream(
                        corp_id="target", agent_id=1, business_type=business
                    )
                    await _open(stack, child, asynchronous)
                    await check(child, asynchronous)

    asyncio.run(exercise())


@pytest.mark.parametrize("asynchronous", [False, True], ids=["sync", "async"])
@pytest.mark.parametrize("source", ["self-built", "customized"])
def test_downstream_bindings(source, asynchronous):
    """两种来源均能转换会话，复用上游令牌并隔离企业、应用及业务类型.

    Args:
        source: 自建或代开发上游。
        asynchronous: 是否使用异步客户端。
    """
    calls, issued, used = [], [], []
    targets = [("a", 1, 0), ("b", 1, 0), ("a", 2, 0), ("a", 1, 1)]

    def respond(request):
        """按签发顺序返回不同凭据，记录业务请求实际使用的值.

        Args:
            request: 取证或会话转换请求。

        Returns:
            上游令牌、下游令牌或成员会话响应。
        """
        path = request.url.path
        calls.append(path)
        if path == UPSTREAM:
            return httpx.Response(200, json={"access_token": "up", "expires_in": 600})
        if path == DOWNSTREAM:
            assert dict(request.url.params) == {"access_token": "up"}
            body = json.loads(request.content)
            issued.append((body["corpid"], body["agentid"], body["business_type"]))
            token = f"target-{len(issued)}"
            return httpx.Response(200, json={"access_token": token, "expires_in": 600})
        assert path == TRANSFER
        used.append(request.url.params["access_token"])
        return httpx.Response(200, json={"userid": "member", "session_key": "new"})

    async def exercise():
        """关闭每个派生客户端后继续用同一上游绑定其他目标及原目标."""
        pool_type = httpx.AsyncClient if asynchronous else httpx.Client
        async with AsyncExitStack() as stack:
            pool = pool_type(transport=httpx.MockTransport(respond), trust_env=False)
            await _open(stack, pool, asynchronous)
            parent = _parent(source, asynchronous, pool)
            await _open(stack, parent, asynchronous)
            for corp, agent, business in [*targets, targets[0]]:
                async with AsyncExitStack() as binding:
                    child = parent.for_downstream(
                        corp_id=corp, agent_id=agent, business_type=business
                    )
                    await _open(binding, child, asynchronous)
                    result = await _invoke(
                        asynchronous,
                        child.mini_program.transfer_session,
                        user_id="member",
                        session_key="old",
                    )
                    assert result.session_key == "new"
                assert not pool.is_closed
            assert await _invoke(asynchronous, parent.get_access_token) == "up"

    asyncio.run(exercise())
    assert calls == [UPSTREAM] + [DOWNSTREAM, TRANSFER] * len(targets) + [TRANSFER]
    assert issued == targets
    assert used == ["target-1", "target-2", "target-3", "target-4", "target-1"]
