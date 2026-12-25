"""Exercise core resources and usage examples with fake identities."""

import asyncio
import json
import re
import runpy
from functools import partial
from io import BytesIO
from pathlib import Path

import httpx
import pytest
from pydantic import ValidationError

from wecom_py import AsyncClient, Client, WorkAPIError

MESSAGE = dict(
    to_user="member", agent_id=1, msg_type="text", text={"content": "example"}
)


class Recorder:
    """Validate outgoing wire fields and provide representative replies.

    Attributes:
        paths: Ordered request paths.
    """

    def __init__(self):
        """Start a fresh trace."""
        self.paths = []

    def __call__(self, request):
        """Respond without using a network.

        Args:
            request: HTTPX request under test.

        Returns:
            Contract-specific HTTP response.
        """
        path = request.url.path
        self.paths.append(path)
        assert request.url.host == "qyapi.weixin.qq.com"
        params = dict(request.url.params)
        if path == "/cgi-bin/gettoken":
            if params == {"corpid": "company", "corpsecret": "directory"}:
                return httpx.Response(
                    200, json={"access_token": "contacts", "expires_in": 120}
                )
            assert params == dict(corpid="company", corpsecret="example")
            return httpx.Response(200, json=dict(access_token="app", expires_in=120))
        if path == "/cgi-bin/service/get_suite_token":
            assert not params
            assert json.loads(request.content) == {
                "suite_id": "suite",
                "suite_secret": "secret",
                "suite_ticket": "ticket",
            }
            return httpx.Response(
                200, json={"suite_access_token": "suite-token", "expires_in": 120}
            )
        if path == "/cgi-bin/service/get_corp_token":
            assert params == {"suite_access_token": "suite-token"}
            assert json.loads(request.content) == {
                "auth_corpid": "tenant",
                "permanent_code": "grant",
            }
            return httpx.Response(
                200, json={"access_token": "authorized", "expires_in": 120}
            )
        if path == "/cgi-bin/user/list_id":
            assert request.method == "POST" and json.loads(request.content) == {
                "limit": 100
            }
            assert params in (
                {"access_token": "contacts"},
                {"access_token": "authorized"},
            )
            key = "userid" if params["access_token"] == "contacts" else "open_userid"
            return httpx.Response(
                200,
                json={
                    "next_cursor": "",
                    "dept_user": [
                        {key: "test-id", "department": 1},
                        {key: "test-id", "department": 2},
                    ],
                },
            )
        if path == "/cgi-bin/webhook/send":
            assert params == {"key": "group"}
            return httpx.Response(200, json={"errcode": 0})
        assert params.pop("access_token") == "app"
        if path == "/cgi-bin/user/get":
            assert params == {"userid": "member"}
            return httpx.Response(200, json={"userid": "member", "extension": False})
        if path == "/cgi-bin/externalcontact/get_product_album_list":
            assert request.method == "POST" and json.loads(request.content) == {
                "limit": 20
            }
            return httpx.Response(200, json={"product_list": [], "next_cursor": "next"})
        if path == "/cgi-bin/externalcontact/customer_acquisition_quota":
            assert request.method == "GET" and not params
            return httpx.Response(200, json={"balance": 0})
        if path == "/cgi-bin/message/send":
            assert json.loads(request.content) == dict(
                touser="member", agentid=1, msgtype="text", text={"content": "example"}
            )
            return httpx.Response(200, json={"msgid": "delivered"})
        if path == "/cgi-bin/media/upload":
            assert params == {"type": "file"}
            assert b"filelength=5" in request.content and b"hello" in request.content
            return httpx.Response(200, json={"media_id": "example"})
        assert path == "/cgi-bin/media/get"
        if params == {"media_id": "sample"}:
            assert request.headers["Range"] == "bytes=0-1023"
            return httpx.Response(
                206, headers={"Content-Range": "bytes 0-1023/2048"}, content=b"x" * 1024
            )
        assert params == {"media_id": "example"}
        if "Range" in request.headers:
            assert request.headers["Range"] == "bytes=0-4"
            return httpx.Response(
                206, headers={"Content-Range": "bytes 0-4/5"}, content=b"hello"
            )
        return httpx.Response(
            200,
            headers={"Content-Disposition": "attachment; filename=file.json"},
            content=b'{"errcode":1}',
        )


def test_sync_session():
    """Check JSON, multipart, file contents and group authentication."""
    trace = Recorder()
    with httpx.Client(transport=httpx.MockTransport(trace), trust_env=False) as http:
        with Client(corp_id="company", secret="example", http_client=http) as client:
            with pytest.raises(ValidationError):
                client.message.send(agent_id=1, msg_type="text", text={})
            assert not trace.paths
            assert client.user.get(user_id="member").extension is False
            assert client.message.send(**MESSAGE).msg_id == "delivered"
            media = client.media
            for source in [
                b"hello",
                BytesIO(b"hello"),
                ("a.txt", b"hello", "text/plain"),
            ]:
                assert (
                    media.upload(media_type="file", media=source).media_id == "example"
                )
            assert media.get(media_id="example") == b'{"errcode":1}'
            part = media.get(
                media_id="example", byte_range="bytes=0-4", with_metadata=True
            )
            assert (part.content, part.status_code, part.headers["Content-Range"]) == (
                b"hello",
                206,
                "bytes 0-4/5",
            )
            assert (
                client.webhook.send(
                    key="group", msg_type="text", text={"content": "hello"}
                ).err_code
                == 0
            )
            assert trace.paths.count("/cgi-bin/gettoken") == 1
        assert not http.is_closed


async def exercise():
    """Exercise all six resources using native asynchronous HTTPX."""
    trace = Recorder()
    async with httpx.AsyncClient(
        transport=httpx.MockTransport(trace), trust_env=False
    ) as http:
        async with AsyncClient(
            corp_id="company", secret="example", http_client=http
        ) as client:
            with pytest.raises(ValidationError):
                await client.message.send(agent_id=1, msg_type="text", text={})
            assert not trace.paths
            assert (
                await client.webhook.send(
                    key="group", msg_type="text", text={"content": "hello"}
                )
            ).err_code == 0
            assert trace.paths == ["/cgi-bin/webhook/send"]
            members = await asyncio.gather(
                *(client.user.get(user_id="member") for _ in range(10))
            )
            assert all(m.user_id == "member" for m in members)
            assert (await client.message.send(**MESSAGE)).msg_id == "delivered"
            media = client.media
            assert (
                await media.upload(media_type="file", media=BytesIO(b"hello"))
            ).media_id == "example"
            assert await media.get(media_id="example") == b'{"errcode":1}'
            part = await media.get(
                media_id="example", byte_range="bytes=0-4", with_metadata=True
            )
            assert part.status_code == 206 and part.content == b"hello"
            assert trace.paths.count("/cgi-bin/gettoken") == 1
        assert not http.is_closed


def test_async_session():
    """Run the native asynchronous pilot."""
    asyncio.run(exercise())


def test_revocation():
    """A rejected credential is refreshed only on the next operation."""
    trace = Recorder()

    def reject(request):
        """Reject the first business call.

        Args:
            request: Request under test.

        Returns:
            Rejection or normal reply.
        """
        response = trace(request)
        if len(trace.paths) == 2:
            return httpx.Response(200, json={"errcode": 42001, "errmsg": "expired"})
        return response

    with httpx.Client(transport=httpx.MockTransport(reject), trust_env=False) as http:
        with Client(
            corp_id="company", secret="example", http_client=http, max_retries=2
        ) as client:
            with pytest.raises(WorkAPIError) as failure:
                client.user.get(user_id="member")
            assert failure.value.code == 42001 and len(trace.paths) == 2
            client.user.get(user_id="member")
            assert trace.paths == ["/cgi-bin/gettoken", "/cgi-bin/user/get"] * 2


def test_examples(monkeypatch, tmp_path):
    """Run the documented examples using fake pools.

    Args:
        monkeypatch: Isolate environment and transport defaults.
        tmp_path: Temporary scripts for the README examples.
    """
    trace = Recorder()
    for key, value in dict(
        CORPID="company",
        APP_SECRET="example",
        USER_ID="member",
        AGENT_ID="1",
        MESSAGE_TEXT="example",
        MEDIA_ID="sample",
        CONTACT_SYNC_SECRET="directory",
        SUITE_ID="suite",
        SUITE_SECRET="secret",
        SUITE_TICKET="ticket",
        AUTH_CORP_ID="tenant",
        PERMANENT_CODE="grant",
    ).items():
        monkeypatch.setenv(key, value)
    monkeypatch.setattr(
        httpx,
        "Client",
        partial(httpx.Client, transport=httpx.MockTransport(trace), trust_env=False),
    )
    monkeypatch.setattr(
        httpx,
        "AsyncClient",
        partial(
            httpx.AsyncClient, transport=httpx.MockTransport(trace), trust_env=False
        ),
    )
    sample = runpy.run_path(
        str(Path(__file__).resolve().parents[1] / "examples/member.py")
    )
    assert not trace.paths
    assert sample["read_member"]().user_id == "member"
    assert asyncio.run(sample["read_member_async"]()).user_id == "member"

    readme = Path(__file__).resolve().parents[1] / "README.md"
    # Logging and callback examples need their own isolated environments.
    examples = re.sub(
        r"^## (?:接收企业微信回调|保护 HTTP 请求日志)\n.*?(?=^## |\Z)",
        "",
        readme.read_text(encoding="utf-8"),
        flags=re.M | re.S,
    )
    snippets = re.findall(r"^```python\n(.*?)^```", examples, re.M | re.S)
    assert len(snippets) == 8
    for index, source in enumerate(snippets):
        path = tmp_path / f"example_{index}.py"
        path.write_text(source, encoding="utf-8")
        namespace = runpy.run_path(str(path))
        if "raw" in namespace:
            assert namespace["raw"] == {"userid": "member", "extension": False}
        elif "member" in namespace:
            assert namespace["member"].user_id == "member"
        elif "relations" in namespace:
            assert namespace["relations"] == [("test-id", 1), ("test-id", 2)]
        elif "quota" in namespace:
            assert namespace["page"].product_list == []
            assert namespace["page"].next_cursor == "next"
            assert namespace["quota"].balance == 0
        elif "download" in namespace:
            assert namespace["download"].status_code == 206
            assert namespace["content"] == b"x" * 1024
            assert namespace["content_range"] == "bytes 0-1023/2048"
        else:
            assert namespace["result"].msg_id == "delivered"
    assert trace.paths == ["/cgi-bin/gettoken", "/cgi-bin/user/get"] * 4 + [
        "/cgi-bin/gettoken",
        "/cgi-bin/externalcontact/get_product_album_list",
        "/cgi-bin/externalcontact/customer_acquisition_quota",
        "/cgi-bin/gettoken",
        "/cgi-bin/media/get",
        "/cgi-bin/gettoken",
        "/cgi-bin/message/send",
        "/cgi-bin/gettoken",
        "/cgi-bin/user/list_id",
        "/cgi-bin/service/get_suite_token",
        "/cgi-bin/service/get_corp_token",
        "/cgi-bin/user/list_id",
        "/cgi-bin/gettoken",
        "/cgi-bin/user/get",
    ]


def test_nested_wire_fields():
    """Preserve nested extensions and explicit zeroes in both execution modes."""
    card = {
        "title": "Test",
        "description": "Example",
        "url": "https://example.org/",
        "btntxt": "Open",
        "extra": {"user_id": "example", "visible": False, "other": None},
    }
    image = {"base64": "AA==", "md5": "example"}
    sent = []

    def reply(request):
        """Check the exact wire object and authentication scope.

        Args:
            request: HTTPX request under test.

        Returns:
            Successful protocol response.
        """
        if request.url.path == "/cgi-bin/gettoken":
            return httpx.Response(
                200, json={"access_token": "stored", "expires_in": 120}
            )
        sent.append(request.url.path)
        if request.url.path == "/cgi-bin/message/send":
            assert dict(request.url.params) == {"access_token": "stored", "debug": "0"}
            assert json.loads(request.content) == {
                "agentid": 1,
                "toparty": "1",
                "msgtype": "textcard",
                "textcard": card,
                "safe": 0,
                "future_key": {"agent_id": 2},
            }
        else:
            assert request.url.path == "/cgi-bin/webhook/send"
            assert dict(request.url.params) == {"key": "example"}
            assert json.loads(request.content) == {"msgtype": "image", "image": image}
        return httpx.Response(200, json={"errcode": 0})

    async def exercise():
        """Exercise the same payload on both clients."""
        message = dict(
            agent_id=1,
            to_party="1",
            msg_type="textcard",
            text_card=card,
            safe=0,
            debug=0,
            future_key={"agent_id": 2},
        )
        webhook = dict(key="example", msg_type="image", image=image)
        with httpx.Client(
            transport=httpx.MockTransport(reply), trust_env=False
        ) as sync:
            async with httpx.AsyncClient(
                transport=httpx.MockTransport(reply), trust_env=False
            ) as aio:
                with Client(
                    corp_id="company", secret="example", http_client=sync
                ) as client:
                    client.message.send(**message)
                    client.webhook.send(**webhook)
                async with AsyncClient(
                    corp_id="company", secret="example", http_client=aio
                ) as async_client:
                    await async_client.message.send(**message)
                    await async_client.webhook.send(**webhook)

    asyncio.run(exercise())
    assert sent == ["/cgi-bin/message/send", "/cgi-bin/webhook/send"] * 2
