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

from wecom_py import Client, WorkAPIError
from wecom_py.aio_api.media import MediaAPI as AsyncMediaAPI
from wecom_py.aio_api.message import MessageAPI as AsyncMessageAPI
from wecom_py.aio_api.user import UserAPI as AsyncUserAPI
from wecom_py.aio_api.webhook import WebhookAPI as AsyncWebhookAPI
from wecom_py.api.media import MediaAPI
from wecom_py.api.message import MessageAPI
from wecom_py.api.user import UserAPI
from wecom_py.api.webhook import WebhookAPI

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
            assert params == dict(corpid="company", corpsecret="example")
            return httpx.Response(200, json=dict(access_token="app", expires_in=120))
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
    with httpx.Client(transport=httpx.MockTransport(trace)) as http:
        with Client(app_id="company", secret_id="example", http_client=http) as client:
            with pytest.raises(ValidationError):
                MessageAPI(client).send(agent_id=1, msg_type="text", text={})
            assert not trace.paths
            assert UserAPI(client).get(user_id="member").extension is False
            assert MessageAPI(client).send(**MESSAGE).msg_id == "delivered"
            media = MediaAPI(client)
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
                WebhookAPI(client)
                .send(key="group", msg_type="text", text={"content": "hello"})
                .err_code
                == 0
            )
            assert trace.paths.count("/cgi-bin/gettoken") == 1
        assert not http.is_closed


async def exercise():
    """Exercise all six resources using native asynchronous HTTPX."""
    trace = Recorder()
    async with httpx.AsyncClient(transport=httpx.MockTransport(trace)) as http:
        async with Client(
            app_id="company", secret_id="example", async_http_client=http
        ) as client:
            with pytest.raises(ValidationError):
                await AsyncMessageAPI(client).send(agent_id=1, msg_type="text", text={})
            assert not trace.paths
            assert (
                await AsyncWebhookAPI(client).send(
                    key="group", msg_type="text", text={"content": "hello"}
                )
            ).err_code == 0
            assert trace.paths == ["/cgi-bin/webhook/send"]
            members = await asyncio.gather(
                *(AsyncUserAPI(client).get(user_id="member") for _ in range(10))
            )
            assert all(m.user_id == "member" for m in members)
            assert (await AsyncMessageAPI(client).send(**MESSAGE)).msg_id == "delivered"
            media = AsyncMediaAPI(client)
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

    with httpx.Client(transport=httpx.MockTransport(reject)) as http:
        with Client(
            app_id="company", secret_id="example", http_client=http, max_retries=2
        ) as client:
            with pytest.raises(WorkAPIError) as failure:
                UserAPI(client).get(user_id="member")
            assert failure.value.code == 42001 and len(trace.paths) == 2
            UserAPI(client).get(user_id="member")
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
    # The callback section uses a shared namespace in test_callback_examples.
    examples = re.sub(
        r"^## 接收企业微信回调\n.*?(?=^## )",
        "",
        readme.read_text(encoding="utf-8"),
        flags=re.M | re.S,
    )
    snippets = re.findall(r"^```python\n(.*?)^```", examples, re.M | re.S)
    assert len(snippets) == 6
    for index, source in enumerate(snippets):
        path = tmp_path / f"example_{index}.py"
        path.write_text(source, encoding="utf-8")
        namespace = runpy.run_path(str(path))
        if "DirectoryAPI" in namespace:
            member = namespace["member"]
            assert isinstance(member, namespace["MemberResponse"])
            assert member.user_id == "member" and member.extension is False
            with Client(app_id="company", secret_id="example") as client:
                with pytest.raises(ValueError, match="user_id"):
                    namespace["DirectoryAPI"](client).get(user_id="")
        elif "member" in namespace:
            assert namespace["member"].user_id == "member"
        elif "ProductAPI" in namespace:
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
                async with Client(http_client=sync, async_http_client=aio) as client:
                    client.token_store.set("access_token", "stored")
                    MessageAPI(client).send(**message)
                    WebhookAPI(client).send(**webhook)
                    await AsyncMessageAPI(client).send(**message)
                    await AsyncWebhookAPI(client).send(**webhook)

    asyncio.run(exercise())
    assert sent == ["/cgi-bin/message/send", "/cgi-bin/webhook/send"] * 2
