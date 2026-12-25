"""核对通讯录同步助手、自建及代开发应用对通讯录的访问范围."""

import asyncio
import json
from contextlib import AsyncExitStack
from operator import attrgetter
from pathlib import Path

import httpx
import pytest

from wecom_py import AsyncClient, AsyncCustomizedClient, Client, CustomizedClient
from wecom_py.core.models import StatusResponse
from wecom_py.models import contact_sync, department, tag
from wecom_py.models.contact_rule import CreateResponse, ListResponse, UpdateResponse
from wecom_py.models.corp import GetJoinQrCodeResponse

RULE = {"rule_type": 1, "range": {"partyid": [2]}}
SAVED = {"rule_id": 3, **RULE}
RULES = {
    "create": ({"rules": [RULE]}, {"rule_ids": [3]}, CreateResponse),
    "list": ({}, {"rules": [SAVED]}, ListResponse),
    "update": ({"rules": [SAVED]}, {"rules": [SAVED]}, UpdateResponse),
    "delete": ({"rule_ids": [3]}, {}, StatusResponse),
}
TOKEN_PATH = "/cgi-bin/gettoken"
RULE_PREFIX = "/cgi-bin/contactrule/"
WRITES = {
    "department.create": department.CreateResponse,
    "department.update": StatusResponse,
    "department.delete": StatusResponse,
    "batch.sync_user": contact_sync.SyncUserResponse,
    "batch.replace_user": contact_sync.ReplaceUserResponse,
    "batch.replace_party": contact_sync.ReplacePartyResponse,
}
OPERATIONS = {
    **WRITES,
    "corp.get_join_qr_code": GetJoinQrCodeResponse,
    "batch.get_result": contact_sync.GetResultResponse,
    "tag.create": tag.CreateResponse,
    "tag.update": StatusResponse,
    "tag.delete": StatusResponse,
    "tag.get": tag.GetResponse,
    "tag.add_tag_users": tag.TagUsersResponse,
    "tag.del_tag_users": tag.TagUsersResponse,
}


def _examples(filename):
    """复用契约与报文样例，权限预期由测试单独指定.

    Args:
        filename: 契约或报文文件名。

    Returns:
        按稳定 ID 索引的通讯录操作。
    """
    path = Path(__file__).resolve().parent / "fixtures" / filename
    rows = map(json.loads, path.read_text(encoding="utf-8").splitlines())
    return {row["id"]: row for row in rows if row["id"] in OPERATIONS}


CONTRACTS = _examples("contracts.jsonl")
CASES = _examples("routes.jsonl")


def _request(operation):
    """还原低层调用所用的协议参数.

    Args:
        operation: 目标操作的稳定 ID。

    Returns:
        方法、路径、查询参数与请求体，数字标识保持整数类型。
    """
    row, case = CONTRACTS[operation], CASES[operation]
    query = {
        key: int(value) if key in ("id", "tagid") else value
        for key, value in case["query"].items()
        if key != "access_token"
    }
    return row["method"], row["path"], query, case["body"]


async def _check_denied(client, contacts, raw, asynchronous):
    """助手不得获取成员详情，普通及代开发应用不得调用助手专属接口.

    Args:
        client: 当前应用或助手客户端。
        contacts: 使用通讯录同步助手身份。
        raw: 验证低层请求的拒绝行为。
        asynchronous: 需要等待客户端的异步调用。
    """
    if contacts:
        assert "get" not in dir(client.user)
        with pytest.raises(AttributeError):
            getattr(client.user, "get")
        if raw:
            with pytest.raises(ValueError):
                call = client.request(
                    "GET", "/cgi-bin/user/get", params={"userid": "member"}
                )
                if asynchronous:
                    await call
    else:
        assert "contact_rule" not in dir(client)
        for name, (body, _, _) in RULES.items():
            with pytest.raises(AttributeError):
                attrgetter("contact_rule." + name)(client)
            if raw:
                with pytest.raises(ValueError):
                    call = client.request("POST", RULE_PREFIX + name, json=body)
                    if asynchronous:
                        await call
        for operation in (*WRITES, "corp.get_join_qr_code"):
            if raw:
                method, path, query, body = _request(operation)
                with pytest.raises(ValueError):
                    call = client.request(method, path, params=query, json=body)
                    if asynchronous:
                        await call
            else:
                resource, name = operation.replace("batch.", "contact_sync.").split(".")
                scope = getattr(client, resource)
                assert name not in dir(scope)
                with pytest.raises(AttributeError):
                    getattr(scope, name)


@pytest.mark.parametrize("asynchronous", [False, True], ids=["sync", "async"])
@pytest.mark.parametrize("raw", [False, True], ids=["resource", "request"])
@pytest.mark.parametrize(
    ("role", "operation"),
    [
        ("self-built", "department"),
        ("self-built", "tag"),
        ("self-built", "batch.get_result"),
        ("customized", "batch.get_result"),
        ("contacts", "department"),
        ("contacts", "tag"),
        *(("contacts", name) for name in (*RULES, *OPERATIONS)),
    ],
)
def test_directory_permissions(asynchronous, raw, role, operation):
    """从冷缓存启动，核对令牌来源、报文、返回类型及缓存命中后的身份限制.

    Args:
        asynchronous: 使用异步客户端和连接池。
        raw: 通过 request 调用同一协议路径。
        role: 自建应用、代开发应用或通讯录同步助手。
        operation: 允许调用的通讯录操作。
    """
    contacts = role == "contacts"
    secret = f"{role}-secret"
    token = f"{role}-token"
    seen = []
    method, body = "GET", None
    if operation == "department":
        path, resource = "/cgi-bin/department/simplelist", "department.simple_list"
        args, query = {"department_id": 2}, {"id": 2}
        result = {"department_id": [{"id": 2, "parentid": 1, "order": 0}]}
        model = department.SimpleListResponse
    elif operation == "tag":
        path, resource = "/cgi-bin/tag/list", "tag.list"
        args, query = {}, {}
        result, model = (
            {"taglist": [{"tagid": 1, "tagname": "Example"}]},
            tag.ListResponse,
        )
    elif operation in RULES:
        path, resource = RULE_PREFIX + operation, "contact_rule." + operation
        args, result, model = RULES[operation]
        method, query, body = "POST", {}, args
    else:
        method, path, query, body = _request(operation)
        resource = operation.replace("batch.", "contact_sync.")
        args, result = CASES[operation]["arguments"], CASES[operation]["reply"]
        model = OPERATIONS[operation]
    reply = {"errcode": 0, **result}

    def respond(request):
        """检查出站报文并返回对应身份的模拟结果.

        Args:
            request: HTTPX 捕获的请求。

        Returns:
            取证结果或指定操作的成功响应。
        """
        seen.append(request.url.path)
        assert (
            request.url.scheme == "https" and request.url.host == "qyapi.weixin.qq.com"
        )
        if request.url.path == TOKEN_PATH:
            assert request.method == "GET"
            assert dict(request.url.params) == {"corpid": "corp", "corpsecret": secret}
            return httpx.Response(200, json={"access_token": token, "expires_in": 7200})
        assert request.url.path == path and request.method == method
        assert request.url.params == httpx.QueryParams({**query, "access_token": token})
        assert (json.loads(request.content) if request.content else None) == body
        return httpx.Response(200, json=reply)

    async def exercise():
        """两种调用模式都在实际取证前后检查未授权入口不产生请求."""
        async with AsyncExitStack() as stack:
            transport = httpx.MockTransport(respond)
            cls = AsyncClient if asynchronous else Client
            if asynchronous:
                pool = await stack.enter_async_context(
                    httpx.AsyncClient(transport=transport, trust_env=False)
                )
            else:
                pool = stack.enter_context(
                    httpx.Client(transport=transport, trust_env=False)
                )
            if role == "customized":
                custom = AsyncCustomizedClient if asynchronous else CustomizedClient
                client = custom(corp_id="corp", permanent_code=secret, http_client=pool)
            else:
                factory = cls.for_contact_sync if contacts else cls
                client = factory(corp_id="corp", secret=secret, http_client=pool)
            if asynchronous:
                await stack.enter_async_context(client)
            else:
                stack.enter_context(client)
            await _check_denied(client, contacts, raw, asynchronous)
            assert not seen
            if raw:
                call = client.request(method, path, params=query, json=body)
            else:
                call = attrgetter(resource)(client)(**args)
            value = await call if asynchronous else call
            assert isinstance(value, dict if raw else model)
            assert (
                value if raw else value.model_dump(by_alias=True, exclude_unset=True)
            ) == reply
            assert seen == [TOKEN_PATH, path]
            await _check_denied(client, contacts, raw, asynchronous)
            assert seen == [TOKEN_PATH, path]
            if operation == "corp.get_join_qr_code":
                assert not query
                query["size_type"] = 3
                if raw:
                    call = client.request(method, path, params=query)
                else:
                    call = client.corp.get_join_qr_code(size_type=3)
                value = await call if asynchronous else call
                link = value["join_qrcode"] if raw else value.join_qr_code
                assert link == reply["join_qrcode"]
                assert seen == [TOKEN_PATH, path, path]

    asyncio.run(exercise())
