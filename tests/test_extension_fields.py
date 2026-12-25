"""校验无固定请求结构的扩展字段及声明过的业务凭据例外."""

import asyncio
import json
from contextlib import AsyncExitStack
from operator import attrgetter
from pathlib import Path

import httpx
import pytest

from wecom_py import (
    AsyncClient,
    AsyncCustomizedClient,
    AsyncThirdPartyClient,
    Client,
    CustomizedClient,
    ThirdPartyClient,
)

# 独立保留协议字段，避免生产代码漏掉某个名称时连同测试一起跳过。
RESERVED = {
    "access_token",
    "suite_access_token",
    "provider_access_token",
    "device_access_token",
    "model_access_token",
    "key",
    "response_code",
    "corpsecret",
    "corp_secret",
    "secret",
    "permanent_code",
    "suite_ticket",
    "model_ticket",
    "pay_key",
    "suite_secret",
    "provider_secret",
    "device_secret",
    "model_secret",
}
RESOURCES = {
    "agent.get_admin_list": "agent.get_admin_list",
    "agent.get_permissions": "agent.get_permissions",
    "chat_data.get_corp_auth_info": "chat_data.get_corp_auth_info",
    "check_in.get_corp_check_in_option": "check_in.rule.get_corp_check_in_option",
    "contact_rule.list": "contact_rule.list",
    "corp.get_open_id_migration": "corp.get_open_id_migration",
    "doc_data.get_auth_info": "doc_data.get_auth_info",
    "exmail.app.get_email_alias": "exmail.app.get_email_alias",
    "external_contact.customer_acquisition.get_comp_auth_info": (
        "external_contact.customer_acquisition.get_comp_auth_info"
    ),
    "meeting.rooms.get_inventory": "meeting.rooms.get_inventory",
    "report.grid.list_cata": "report.grid.list_cata",
    "we_drive.mng_capacity": "we_drive.space.get_capacity",
    "we_drive.mng_pro_info": "we_drive.space.get_pro_info",
    # 有声明的对照，允许正文携带套件凭据，但不接受其他保留字段。
    "agent.claim_customized_app": "agent.claim_customized_app",
}
TOKEN = "/cgi-bin/gettoken"
SUITE = "/cgi-bin/service/get_suite_token"
CORP = "/cgi-bin/service/get_corp_token"
FIXTURES = Path(__file__).resolve().parent / "fixtures"


def _examples(filename):
    """按稳定 ID 选取公开契约和模拟报文.

    Args:
        filename: 对应的 JSONL 文件。

    Returns:
        需要验证扩展字段的接口记录。
    """
    lines = (FIXTURES / filename).read_text(encoding="utf-8").splitlines()
    return {r["id"]: r for r in map(json.loads, lines) if r["id"] in RESOURCES}


CONTRACTS = _examples("contracts.jsonl")
CASES = _examples("routes.jsonl")


@pytest.mark.parametrize("key", RESOURCES)
@pytest.mark.parametrize("raw", [False, True], ids=["resource", "request"])
@pytest.mark.parametrize("asynchronous", [False, True], ids=["sync", "async"])
def test_extension_fields(key, raw, asynchronous):
    """合法身份不得通过未声明的顶层字段传入凭据，保留嵌套扩展.

    Args:
        key: 接口契约的稳定 ID。
        raw: 是否从低层 JSON 请求入口调用。
        asynchronous: 是否使用异步客户端。
    """
    path = CONTRACTS[key]["path"]
    case = CASES[key]
    fields = {
        **case["body"],
        "enabled": False,
        "offset": 0,
        "extension": {
            "userid": "example",
            "key": "nested",
            "access_token": "nested",
            "permanent_code": "nested",
            "values": [False, 0, None],
        },
    }
    # 普通字典比较会把 False 和 0 视为相等。
    expected = json.dumps([fields], sort_keys=True)
    seen, received = [], []

    def respond(request):
        """记录取证与业务请求并检查最终报文的字段名和值类型.

        Args:
            request: 被模拟传输接收的请求。

        Returns:
            取证或业务成功报文。
        """
        current = request.url.path
        seen.append(current)
        if current == SUITE:
            return httpx.Response(
                200, json={"suite_access_token": "suite", "expires_in": 600}
            )
        if current in (TOKEN, CORP):
            token = "authorized" if current == CORP else "corp"
            return httpx.Response(200, json={"access_token": token, "expires_in": 600})
        assert current == path and request.method == "POST"
        assert dict(request.url.params) == case["query"]
        received.append(json.loads(request.content))
        return httpx.Response(200, json=case["reply"])

    async def exercise():
        """先在空缓存上逐项拒绝，再从同一入口验证合法扩展."""
        base = AsyncClient if asynchronous else Client
        pool_type = httpx.AsyncClient if asynchronous else httpx.Client
        async with AsyncExitStack() as stack:

            async def enter(obj):
                """在退出栈登记同步或异步客户端.

                Args:
                    obj: 当前模式的连接池或客户端。

                Returns:
                    进入上下文后的对象。
                """
                if asynchronous:
                    return await stack.enter_async_context(obj)
                return stack.enter_context(obj)

            pool = await enter(
                pool_type(transport=httpx.MockTransport(respond), trust_env=False)
            )
            options = dict(corp_id="corp", http_client=pool)
            authorized = key in (
                "doc_data.get_auth_info",
                "external_contact.customer_acquisition.get_comp_auth_info",
            )
            if authorized:
                third = AsyncThirdPartyClient if asynchronous else ThirdPartyClient
                suite = await enter(
                    third(
                        suite_id="suite",
                        suite_secret="sample",
                        suite_ticket="ticket",
                        http_client=pool,
                    )
                )
                app = await enter(
                    suite.for_corp(auth_corp_id="tenant", permanent_code="sample")
                )
            elif key in (
                "agent.get_admin_list",
                "agent.get_permissions",
                "chat_data.get_corp_auth_info",
                "corp.get_open_id_migration",
            ):
                custom = AsyncCustomizedClient if asynchronous else CustomizedClient
                app = await enter(custom(permanent_code="sample", **options))
            elif key == "contact_rule.list":
                app = await enter(base.for_contact_sync(secret="sample", **options))
            else:
                app = await enter(base(secret="sample", **options))

            async def submit(body):
                """通过待验证的入口提交请求.

                Args:
                    body: 含扩展字段的业务参数。
                """
                if raw:
                    result = app.request("POST", path, json=body)
                else:
                    result = attrgetter(RESOURCES[key])(app)(**body)
                if asynchronous:
                    await result

            for name in sorted(RESERVED - fields.keys()):
                with pytest.raises(ValueError):
                    await submit({**fields, name: "misplaced"})
                assert not seen, name
            await submit(fields)
            assert seen == ([SUITE, CORP, path] if authorized else [TOKEN, path])

    asyncio.run(exercise())
    assert json.dumps(received, sort_keys=True) == expected
