"""检查响应样例的业务字段、身份差异及消息与素材的组合约束."""

import asyncio
import json
from concurrent.futures import ThreadPoolExecutor
from importlib import import_module
from pathlib import Path
from threading import Barrier
from typing import get_args, get_type_hints

import httpx
import pytest
from pydantic import Field, ValidationError, create_model

from wecom_py import AsyncClient, AsyncThirdPartyClient, Client, ThirdPartyClient
from wecom_py.callback._base import Payload
from wecom_py.core.models import BaseRequest, StatusResponse
from wecom_py.core.responses import media_response_parser, response_parser
from wecom_py.exceptions import WorkAPIError, WorkSystemError
from wecom_py.models.media import MediaDownload
from wecom_py.models.user import (
    AuthorizedListIdResponse,
    ContactListIdResponse,
    GetResponse,
)

FIXTURES = Path(__file__).parent / "fixtures"


def _records(name):
    """按稳定标识读取独立维护的模拟数据.

    Args:
        name: 不含扩展名的样例文件名。

    Returns:
        标识与样例之间的映射。
    """
    contents = (FIXTURES / f"{name}.jsonl").read_text(encoding="utf-8")
    return {r["id"]: r for r in map(json.loads, contents.splitlines())}


def test_structured_reply_examples():
    """要求每个结构化响应有已声明的业务字段，并逐项检查类型和别名."""
    routes = _records("routes")
    metadata = {
        "cursor",
        "ending",
        "has_more",
        "new_next_cursor",
        "next",
        "next_cursor",
        "next_key",
        "task_done",
        "total",
    }
    for key, contract in _records("contracts").items():
        module, cls, method = contract["resource"].rsplit(".", 2)
        api = getattr(import_module("wecom_py." + module), cls)
        result = get_type_hints(getattr(api, method))["return"]
        for model in get_args(result) or (result,):
            if model in (bytes, MediaDownload, StatusResponse):
                continue
            fields = {
                field.alias or name
                for name, field in model.model_fields.items()
                if name not in ("err_msg", "err_code")
            }
            case = routes[key]
            assert fields.intersection(case["reply"]) - metadata, key
            parse = response_parser(model)
            missing = fields.copy()
            for example in (case["reply"], *case.get("reply_variants", [])):
                value = parse(example)
                assert value.model_dump(by_alias=True, exclude_unset=True) == example, (
                    key
                )
                for name in missing.intersection(example):
                    wrong = (
                        "wrong-container"
                        if isinstance(example[name], (list, dict))
                        else {"wrong": "scalar"}
                    )
                    with pytest.raises(ValidationError) as caught:
                        parse({**example, name: wrong})
                    assert any(e["loc"][0] == name for e in caught.value.errors()), (
                        key,
                        name,
                    )
                missing.difference_update(example)
            assert not missing, (key, missing)


async def _invoke(method, /, **fields):
    """调用绑定的同步或异步资源.

    Args:
        method: 已绑定的资源方法。
        **fields: 对应方法的业务字段。

    Returns:
        解析后的业务对象或字节。
    """
    value = method(**fields)
    return await value if asyncio.iscoroutine(value) else value


@pytest.mark.parametrize("asynchronous", [False, True])
def test_message_and_attachment_constraints(asynchronous):
    """非法参数必须在取证前拒绝，合法消息的标识应能用于撤回.

    Args:
        asynchronous: 为真时验证异步资源。
    """
    calls = []
    uploads = []

    def reply(request):
        """记录实际请求并模拟消息、上传与撤回结果.

        Args:
            request: 收到的 HTTP 请求。

        Returns:
            不包含真实业务数据的 HTTP 响应。
        """
        path = request.url.path
        calls.append(path)
        if path == "/cgi-bin/gettoken":
            return httpx.Response(200, json={"access_token": "app", "expires_in": 7200})
        if path == "/cgi-bin/media/upload_attachment":
            q = request.url.params
            uploads.append((q["attachment_type"], q["media_type"]))
            return httpx.Response(200, json={"media_id": "attachment"})
        data = json.loads(request.content)
        if path == "/cgi-bin/message/recall":
            assert data == {"msgid": "message"}
            return httpx.Response(200, json={"errcode": 0})
        assert path == "/cgi-bin/message/send"
        if data["msgtype"] == "text":
            return httpx.Response(200, json={"msgid": {"unexpected": "private"}})
        assert data["future_key"] == {"agent_id": 2}
        return httpx.Response(200, json={"msgid": "message", "invaliduser": "bad"})

    async def exercise():
        """在一个冷缓存客户端上验证所有请求和请求次数."""
        transport = httpx.MockTransport(reply)
        with httpx.Client(transport=transport, trust_env=False) as http:
            async with httpx.AsyncClient(transport=transport, trust_env=False) as aio:
                client_type = AsyncClient if asynchronous else Client
                client = client_type(
                    corp_id="corp",
                    secret="app",
                    http_client=aio if asynchronous else http,
                )
                messages, media = client.message, client.media
                target = {"agent_id": 1, "to_user": "member"}
                title = {"title": "Article"}
                link = {**title, "url": "https://example.org/"}
                page = {**title, "appid": "app", "pagepath": "pages/index"}
                for entries in (
                    [],
                    [title],
                    [link, title],
                    [link] * 9,
                    [{**link, "appid": "app"}],
                ):
                    with pytest.raises(ValueError):
                        await _invoke(
                            messages.send,
                            **target,
                            msg_type="news",
                            news={"articles": entries},
                        )
                for kind in ("text", "markdown"):
                    with pytest.raises(ValueError):
                        await _invoke(
                            messages.send,
                            **target,
                            msg_type=kind,
                            **{kind: {"content": "字" * 683}},
                        )
                for attachment, kind in ((1, "file"), (2, "video"), (2, "file")):
                    with pytest.raises(ValueError):
                        await _invoke(
                            media.upload_attachment,
                            attachment_type=attachment,
                            media_type=kind,
                            media=b"example",
                        )
                assert not calls
                result = await _invoke(
                    messages.send,
                    **target,
                    msg_type="news",
                    news={"articles": [link, page] * 4},
                    future_key={"agent_id": 2},
                )
                assert result.invalid_user == "bad"
                await _invoke(messages.recall, msg_id=result.msg_id)
                with pytest.raises(ValidationError) as err:
                    await _invoke(
                        messages.send,
                        **target,
                        msg_type="text",
                        text={"content": "hello"},
                    )
                assert "private" not in str(err.value)
                for attachment, kind in ((1, "image"), (1, "video"), (2, "image")):
                    await _invoke(
                        media.upload_attachment,
                        attachment_type=attachment,
                        media_type=kind,
                        media=b"example",
                    )

    asyncio.run(exercise())
    assert calls[:4] == [
        "/cgi-bin/gettoken",
        "/cgi-bin/message/send",
        "/cgi-bin/message/recall",
        "/cgi-bin/message/send",
    ]
    assert len(calls) == 7
    assert uploads == [("1", "image"), ("1", "video"), ("2", "image")]


@pytest.mark.parametrize("asynchronous", [False, True])
def test_directory_and_qr_variants(asynchronous):
    """按调用身份解析成员 ID，并覆盖二维码的二进制和地址分支.

    Args:
        asynchronous: 为真时验证异步资源。
    """
    directory = iter(
        [
            "userid",
            "open_userid",
            "open_userid",
            "userid",
            "user_id",
            "open_user_id",
            "user_id",
            "open_user_id",
        ]
    )
    urls = iter(["https://work.weixin.qq.com/qr.png", "https://example.org/qr.png"])

    def reply(request):
        """模拟不同身份和请求方式下的企业微信响应.

        Args:
            request: 注入的传输收到的请求。

        Returns:
            令牌、成员关系或二维码结果。
        """
        path = request.url.path
        if path.endswith("/user/list_id"):
            member = {next(directory): "member", "department": 1, "future": False}
            return httpx.Response(200, json={"dept_user": [member], "next_cursor": ""})
        if path.endswith("/get_app_qrcode"):
            data = json.loads(request.content)
            if data.get("result_type") == 2:
                return httpx.Response(200, json={"qrcode": next(urls)})
            return httpx.Response(200, content=b"image")
        assert path.endswith(("/gettoken", "/get_suite_token", "/get_corp_token"))
        field = (
            "suite_access_token"
            if path.endswith("/get_suite_token")
            else "access_token"
        )
        return httpx.Response(200, json={field: "fixture", "expires_in": 7200})

    async def exercise():
        """检查角色与响应结构错配时的错误，以及下载地址限制."""
        transport = httpx.MockTransport(reply)
        with httpx.Client(transport=transport, trust_env=False) as http:
            async with httpx.AsyncClient(transport=transport, trust_env=False) as aio:
                pool = aio if asynchronous else http
                client_type = AsyncClient if asynchronous else Client
                suite_type = AsyncThirdPartyClient if asynchronous else ThirdPartyClient
                contacts = client_type.for_contact_sync(
                    corp_id="corp", secret="app", http_client=pool
                )
                suite = suite_type(
                    suite_id="suite",
                    suite_secret="app",
                    suite_ticket="ticket",
                    http_client=pool,
                )
                authorized = suite.for_corp(auth_corp_id="corp", permanent_code="code")
                direct = await _invoke(contacts.user.list_id)
                assert isinstance(direct, ContactListIdResponse)
                assert direct.dept_user[0].user_id == "member"
                assert direct.dept_user[0].model_extra == {"future": False}
                external = await _invoke(authorized.user.list_id)
                assert isinstance(external, AuthorizedListIdResponse)
                assert external.dept_user[0].open_user_id == "member"
                for client in (contacts, authorized):
                    with pytest.raises(ValidationError):
                        await _invoke(client.user.list_id)
                for raw in (False, True):
                    for client in (contacts, authorized):
                        with pytest.raises(ValidationError):
                            if raw:
                                await _invoke(
                                    client.request,
                                    method="POST",
                                    path="/cgi-bin/user/list_id",
                                    json={},
                                )
                            else:
                                await _invoke(client.user.list_id)
                agents = suite.service.agent
                assert await _invoke(agents.get_app_qr_code) == b"image"
                address = await _invoke(agents.get_app_qr_code, result_type=2)
                assert address.qr_code == "https://work.weixin.qq.com/qr.png"
                with pytest.raises(WorkSystemError):
                    await _invoke(agents.get_app_qr_code, result_type=2)

    asyncio.run(exercise())


@pytest.mark.parametrize("asynchronous", [False, True])
def test_qr_response_modes(asynchronous, monkeypatch):
    """验证二维码响应分支、地址来源和成功处理器的调用次数.

    Args:
        asynchronous: 是否使用异步客户端。
        monkeypatch: 记录协议校验成功后的处理器调用。
    """
    url = "https://work.weixin.qq.com/code.png"
    untrusted = "https://example.invalid/code.png"
    image = b"\x89PNG\r\n\x1a\nexample"
    path = "/cgi-bin/service/get_app_qrcode"
    processed = []
    calls = []
    replies = iter(
        [
            httpx.Response(200, content=image, headers={"Content-Type": "image/png"}),
            httpx.Response(200, json={"qrcode": url, "extra": 0}),
            httpx.Response(200, content=image),
            httpx.Response(200, json={"qrcode": url}),
            httpx.Response(200, json={"qr_code": url}),
            httpx.Response(200, json={"qrcode": url, "qr_code": untrusted}),
            httpx.Response(200, json={"qrcode": untrusted, "qr_code": url}),
            httpx.Response(200, json={"qr_code": untrusted}),
            httpx.Response(200, json={"qrcode": ""}),
            httpx.Response(200, content=b""),
            httpx.Response(403, json={"errcode": 48002, "errmsg": "denied"}),
        ]
    )

    def reply(request):
        """提供套件凭据并按顺序返回二维码或错误包.

        Args:
            request: 模拟传输收到的请求。

        Returns:
            本轮预设的响应。
        """
        if request.url.path.endswith("/get_suite_token"):
            return httpx.Response(
                200, json={"suite_access_token": "suite", "expires_in": 7200}
            )
        assert request.url.path == path
        calls.append(json.loads(request.content)["result_type"])
        return next(replies)

    async def exercise():
        """按请求模式检查原始字节和使用协议别名的业务响应."""
        with httpx.Client(
            transport=httpx.MockTransport(reply), trust_env=False
        ) as sync:
            async with httpx.AsyncClient(
                transport=httpx.MockTransport(reply), trust_env=False
            ) as aio:
                cls = AsyncThirdPartyClient if asynchronous else ThirdPartyClient
                suite = cls(
                    suite_id="suite",
                    suite_secret="sample",
                    suite_ticket="ticket",
                    http_client=aio if asynchronous else sync,
                )
                agent = suite.service.agent
                read = agent.get_app_qr_code
                assert await _invoke(suite.get_suite_access_token) == "suite"
                process = suite._session._process

                def record(method, data, result_processor):
                    """记录成功解析的次数.

                    Args:
                        method: HTTP 动词。
                        data: 已解码的响应。
                        result_processor: 资源提供的结果处理器。

                    Returns:
                        经处理器解析的结果。
                    """
                    processed.append(method)
                    return process(method, data, result_processor)

                monkeypatch.setattr(suite._session, "_process", record)
                with pytest.raises(ValueError, match="dedicated"):
                    call = suite.request("POST", path)
                    if asynchronous:
                        await call
                assert await _invoke(read, result_type=1) == image
                model = await _invoke(read, result_type=2)
                assert model.qr_code == url and model.model_extra == {"extra": 0}
                assert processed == ["POST", "POST"]
                for mode in (2, 1, 2, 2, 2, 1, 2, 1):
                    with pytest.raises((WorkSystemError, ValidationError)):
                        await _invoke(read, result_type=mode)
                count = len(processed)
                with pytest.raises(WorkAPIError) as caught:
                    await _invoke(read, result_type=1)
                assert caught.value.code == 48002 and len(processed) == count
                assert calls == [1, 2, 2, 1, 2, 2, 2, 1, 2, 1, 1]
                if asynchronous:
                    await suite.aclose()
                else:
                    suite.close()

    asyncio.run(exercise())


@pytest.mark.parametrize("base", [BaseRequest, StatusResponse, Payload])
def test_concurrent_first_validation(base):
    """在发布给工作线程前完成模型构建，首次解析不得退回父类校验器.

    Args:
        base: 请求、业务响应或回调的公共基类。
    """
    model = create_model(
        "MemberRecord", __base__=base, user_id=(str, Field(alias="userid"))
    )
    # 对已经就绪的模型，此调用返回 None，避免多线程同时执行首次重建。
    assert model.model_rebuild() is None
    ready = Barrier(8, timeout=5)

    def parse(index):
        """让每个线程并发校验不同的协议字段值.

        Args:
            index: 独立的模拟成员编号。

        Returns:
            当前线程解析得到的成员标识。
        """
        ready.wait()
        value = model.model_validate({"userid": str(index)})
        assert type(value) is model
        return value.user_id

    with ThreadPoolExecutor(max_workers=ready.parties) as pool:
        assert list(pool.map(parse, range(ready.parties))) == list(
            map(str, range(ready.parties))
        )


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("raw", [False, True])
def test_response_field_names(asynchronous, raw):
    """只用协议名绑定响应属性，原样保留与 Python 名同名的扩展.

    Args:
        asynchronous: 是否使用异步传输。
        raw: 是否验证低层字典入口。
    """
    extra = {"err_code": 42001, "user_id": "extra", "future": [False, 0, None]}
    replies = [
        extra,
        {"errcode": 0, "userid": "member", **extra},
        {"errcode": 0, "userid": None, **extra},
        {"errcode": 48002, "err_code": 0},
    ]
    sent = []

    def reply(request):
        """返回有歧义的字段组合或真实业务错误码.

        Args:
            request: 待检查的请求。

        Returns:
            取证或成员查询结果。
        """
        if request.url.path == "/cgi-bin/gettoken":
            return httpx.Response(200, json={"access_token": "app", "expires_in": 600})
        assert request.url.path == "/cgi-bin/user/get"
        assert request.url.params["access_token"] == "app"
        sent.append(request.method)
        return httpx.Response(200, json=replies[len(sent) - 1])

    async def exercise():
        """校验协议键缺失、显式为空和两种拼写并存时的结果."""
        transport = httpx.MockTransport(reply)
        with httpx.Client(transport=transport, trust_env=False) as http:
            async with httpx.AsyncClient(transport=transport, trust_env=False) as aio:
                cls = AsyncClient if asynchronous else Client
                app = cls(
                    corp_id="corp",
                    secret="app",
                    http_client=aio if asynchronous else http,
                )
                for expected in replies[:-1]:
                    if raw:
                        result = await _invoke(
                            app.request,
                            method="GET",
                            path="/cgi-bin/user/get",
                            params={"userid": "member"},
                        )
                    else:
                        parsed = await _invoke(app.user.get, user_id="member")
                        assert parsed.user_id == expected.get("userid")
                        assert parsed.err_code == expected.get("errcode")
                        assert parsed.model_extra == extra
                        result = parsed.model_dump(by_alias=True, exclude_unset=True)
                    assert result == expected
                with pytest.raises(WorkAPIError) as error:
                    await _invoke(app.user.get, user_id="member")
                assert error.value.code == 48002

    asyncio.run(exercise())
    assert sent == ["GET"] * len(replies)


def test_response_construction_and_media_aliases():
    """保留本地按属性名构造的能力及下载的字节分支，嵌套 JSON 仍按协议解析."""
    assert GetResponse(user_id="local").user_id == "local"
    envelope = create_model(
        "Members",
        __base__=StatusResponse,
        user_list=(list[GetResponse], Field(alias="userlist")),
    )
    parse = media_response_parser(envelope)
    assert parse(b"data") == b"data"
    reply = {"userlist": [{"user_id": "future", "err_code": 42001}]}
    result = parse(reply)
    assert result.model_dump(by_alias=True, exclude_unset=True) == reply
    assert result.user_list[0].user_id is None
