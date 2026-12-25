"""Check protocol branches that cannot be validated with a status-only reply."""

import asyncio
import base64
import hmac
import json
from io import BytesIO

import httpx
import pytest
from pydantic import ValidationError

from wecom_py import (
    AsyncClient,
    BotClient,
    Client,
    ProviderClient,
    WorkAPIError,
    WorkSystemError,
)


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("raw", [False, True])
@pytest.mark.parametrize(
    "extra",
    [
        {},
        {"toparty": ""},
        {"totag": ""},
        {"toparty": "", "totag": ""},
        {"toparty": "1|2", "totag": "3"},
    ],
)
def test_all_recipients(asynchronous, raw, extra):
    """全员消息沿用原有报文，普通消息仍校验接收人列表.

    Args:
        asynchronous: 是否使用异步传输。
        raw: 是否通过客户端的 request 入口提交。
        extra: 全员消息中可由平台忽略的部门与标签。
    """
    seen = []
    path = "/cgi-bin/message/send"
    message = {"agentid": 1, "msgtype": "text", "text": {"content": "hello"}}

    def respond(request):
        """核对取证、消息目标和原始字段.

        Args:
            request: 模拟传输收到的 HTTP 请求。

        Returns:
            企业凭据或消息发送结果。
        """
        seen.append(request.url.path)
        assert request.url.host == "qyapi.weixin.qq.com"
        if request.url.path == "/cgi-bin/gettoken":
            assert request.method == "GET"
            assert dict(request.url.params) == {"corpid": "corp", "corpsecret": "app"}
            return httpx.Response(200, json={"access_token": "corp", "expires_in": 600})
        assert request.method == "POST" and request.url.path == path
        assert dict(request.url.params) == {"access_token": "corp"}
        assert json.loads(request.content) == {**message, "touser": "@all", **extra}
        return httpx.Response(200, json={"errcode": 0, "msgid": "message"})

    async def exercise():
        """拒绝普通消息的非法列表后，只发出一次全员消息."""
        transport = httpx.MockTransport(respond)
        with httpx.Client(transport=transport, trust_env=False) as sync:
            async with httpx.AsyncClient(transport=transport, trust_env=False) as aio:
                cls = AsyncClient if asynchronous else Client
                app = cls(
                    corp_id="corp",
                    secret="app",
                    http_client=aio if asynchronous else sync,
                )

                async def send(recipients):
                    """提交消息并读取返回的消息 ID.

                    Args:
                        recipients: 使用协议拼写的接收人字段。

                    Returns:
                        企业微信返回的消息标识。
                    """
                    if raw:
                        result = app.request(
                            "POST", path, json={**message, **recipients}
                        )
                    else:
                        fields = {"to_" + k[2:]: v for k, v in recipients.items()}
                        result = app.message.send(
                            agent_id=1, msg_type="text", text=message["text"], **fields
                        )
                    if asynchronous:
                        result = await result
                    return result["msgid"] if raw else result.msg_id

                for invalid in (
                    {},
                    {"touser": "", "toparty": "", "totag": ""},
                    {"touser": "member", "toparty": "1||2"},
                    {"touser": "member", "totag": "|".join(["1"] * 101)},
                    {"touser": "|".join(["member"] * 1001)},
                ):
                    with pytest.raises(ValueError):
                        await send(invalid)
                    assert not seen
                assert await send({"touser": "@all", **extra}) == "message"
                assert seen == ["/cgi-bin/gettoken", path]
                if asynchronous:
                    await app.aclose()
                else:
                    app.close()

    asyncio.run(exercise())


@pytest.mark.parametrize("asynchronous", [False, True])
@pytest.mark.parametrize("raw", [False, True])
def test_menu_read_preserves_extensions(asynchronous, raw):
    """查询菜单不要求补齐写入动作的参数，保留嵌套和顶层扩展.

    Args:
        asynchronous: 是否使用异步传输。
        raw: 是否通过客户端的 request 入口查询。
    """
    path = "/cgi-bin/menu/get"
    child = {"type": "view", "name": "View", "future": {"visible": False}}
    menu = {"button": [{"name": "Menu", "sub_button": [child]}], "revision": 0}
    seen = []

    def respond(request):
        """返回未附带地址的菜单.

        Args:
            request: 模拟传输收到的请求。

        Returns:
            凭据或包含扩展字段的菜单。
        """
        seen.append(request.url.path)
        assert request.method == "GET" and request.url.host == "qyapi.weixin.qq.com"
        if request.url.path == "/cgi-bin/gettoken":
            return httpx.Response(200, json={"access_token": "corp", "expires_in": 600})
        assert dict(request.url.params) == {"agentid": "1", "access_token": "corp"}
        return httpx.Response(200, json=menu)

    async def exercise():
        """比较原始协议字典和查询返回值."""
        transport = httpx.MockTransport(respond)
        with httpx.Client(transport=transport, trust_env=False) as sync:
            async with httpx.AsyncClient(transport=transport, trust_env=False) as aio:
                cls = AsyncClient if asynchronous else Client
                app = cls(
                    corp_id="corp",
                    secret="app",
                    http_client=aio if asynchronous else sync,
                )
                if raw:
                    result = app.request("GET", path, params={"agentid": 1})
                else:
                    result = app.menu.get(agent_id=1)
                if asynchronous:
                    result = await result
                    await app.aclose()
                else:
                    app.close()
                assert seen == ["/cgi-bin/gettoken", path]
                if not raw:
                    result = result.model_dump(by_alias=True, exclude_unset=True)
                assert result == menu

    asyncio.run(exercise())


def test_provider_order_and_invoices():
    """Sign protocol spellings and keep invoice operations unsigned."""
    calls = []

    def reply(request):
        """Handle provider authentication and capture each payload.

        Args:
            request: HTTPX request.

        Returns:
            Mocked credential or status.
        """
        if request.url.path.endswith("/get_provider_token"):
            return httpx.Response(
                200, json={"provider_access_token": "sp", "expires_in": 300}
            )
        assert dict(request.url.params) == {"provider_access_token": "sp"}
        calls.append(json.loads(request.content))
        return httpx.Response(200, json={"errcode": 0})

    with httpx.Client(transport=httpx.MockTransport(reply)) as http:
        provider = ProviderClient(
            corp_id="sp", provider_secret="test", http_client=http
        )
        api = provider.pay_tool
        api.get_invoice_list(start_time=0, end_time=30)
        api.mark_invoice_status(
            order_id="id", oper_user_id="op", invoice_status=1, invoice_note="ok"
        )
        order = {
            "business_type": 1,
            "pay_type": 0,
            "product_list": {
                "third_app": {
                    "order_type": 0,
                    "buy_info_list": [
                        {
                            "suiteid": "suite",
                            "edition_id": "edition",
                            "duration_days": 30,
                            "user_count": 1,
                        }
                    ],
                }
            },
        }
        with pytest.raises(ValueError, match="pay_key"):
            api.open_order(custom_corp_id="a", **order)
        api = ProviderClient(
            corp_id="sp", provider_secret="test", http_client=http, pay_key="test"
        ).pay_tool
        with pytest.raises(ValueError, match="signature"):
            api.open_order(sig="not allowed", **order)
        api.open_order(
            custom_corp_id="a",
            ts=10,
            nonce_str="n",
            **order,
        )
    assert len(calls) == 3
    assert calls[0] == {"start_time": 0, "end_time": 30}
    assert calls[1] == {
        "order_id": "id",
        "oper_userid": "op",
        "invoice_status": 1,
        "invoice_note": "ok",
    }
    signed = hmac.digest(
        b"test",
        b"business_type=1&custom_corpid=a&duration_days=30&edition_id=edition&"
        b"nonce_str=n&order_type=0&pay_type=0&suiteid=suite&ts=10&user_count=1",
        "sha256",
    )
    assert calls[2]["sig"] == base64.b64encode(signed).decode()


@pytest.mark.parametrize("kind", ["image", "video", "file"])
def test_chat_attachments(kind):
    """Validate nested attachments but keep arbitrary text links intact.

    Args:
        kind: Message type carrying an attachment.
    """
    ordinary = "https://example.org/article"
    links = iter([ordinary, "https://wework.qpic.cn/path"])

    def reply(request):
        """Return a merged message containing mixed items.

        Args:
            request: HTTPX request.

        Returns:
            Token or nested resource reply.
        """
        if request.url.path.endswith("get_token"):
            return httpx.Response(200, json={"access_token": "bot"})
        nested = [
            {"msgtype": "text", "text": {"content": ordinary}},
            {"msgtype": kind, kind: {"url": next(links)}},
        ]
        return httpx.Response(
            200,
            json={
                "merged_msg": {
                    "msg_item": [{"msgtype": "mixed", "mixed": {"msg_item": nested}}]
                }
            },
        )

    with httpx.Client(transport=httpx.MockTransport(reply)) as http:
        client = BotClient(bot_id="id", secret="key", http_client=http)
        api = client.ai_bot.topic
        fields = dict(topic_id="t", post_id="p", chat_record_id="r")
        with pytest.raises(WorkSystemError, match="download URL"):
            api.get_chat_record(**fields)
        result = api.get_chat_record(**fields)
        assert (
            result.merged_msg["msg_item"][0]["mixed"]["msg_item"][0]["text"]["content"]
            == ordinary
        )


def test_media_variants():
    """Keep JSON attachments intact, recognize errors and infer PNG filenames."""
    content = b'{"errcode":40007}'
    png = b"\x89PNG\r\n\x1a\nimage"
    files = iter(
        [
            httpx.Response(
                200, content=content, headers={"Content-Disposition": "attachment"}
            ),
            httpx.Response(
                200,
                content=content,
                headers={"Content-Type": "application/octet-stream"},
            ),
        ]
    )

    def reply(request):
        """Inspect upload data or provide a download.

        Args:
            request: Upload or download request.

        Returns:
            Simulated media response.
        """
        if request.url.path.endswith("/gettoken"):
            return httpx.Response(
                200, json={"access_token": "test", "expires_in": 7200}
            )
        if request.url.path.endswith("/upload_image"):
            assert b'.png"' in request.content and png in request.content
            assert b"image/png" in request.content
            return httpx.Response(200, json={"media_id": "ok"})
        return next(files)

    with httpx.Client(transport=httpx.MockTransport(reply)) as pool:
        app = Client(corp_id="corp", secret="test", http_client=pool)
        api = app.media
        assert api.get(media_id="id") == content
        with pytest.raises(WorkAPIError):
            api.get(media_id="id")
        for payload in (png, BytesIO(png)):
            app.mini_app_pay.upload_image(media=payload)
        with pytest.raises(ValueError):
            app.mini_app_pay.upload_image(media=b"unknown")


def test_conditions():
    """Reject missing alternatives before obtaining any credentials."""
    with Client() as client:
        for method, kwargs in [
            (client.external_contact.group_message.add_msg_template, {}),
            (client.we_drive.file.file_download, {}),
            (client.we_doc.document.doc_share, {}),
            (
                client.we_doc.form.get_form_statistic,
                dict(req_type=2, repeated_id="r", end_time=30),
            ),
            (client.meeting.get_info, {}),
            (
                client.oa.approval.apply_event,
                dict(
                    creator_user_id="id",
                    template_id="t",
                    apply_data={},
                    summary_list=[],
                    use_template_approver=0,
                ),
            ),
        ]:
            with pytest.raises(ValidationError):
                method(**kwargs)


def test_pagination_and_version():
    """Preserve documented cursors and document version zero."""
    sent = []

    def reply(request):
        """Capture the wire spelling.

        Args:
            request: HTTPX request.

        Returns:
            Example response with a future extension.
        """
        if request.url.path.endswith("/gettoken"):
            return httpx.Response(
                200, json={"access_token": "test", "expires_in": 7200}
            )
        sent.append(json.loads(request.content))
        return httpx.Response(200, json={"errcode": 0, "extension": [False, None]})

    with httpx.Client(transport=httpx.MockTransport(reply)) as pool:
        app = Client(corp_id="corp", secret="test", http_client=pool)
        app.meeting.get_real_time_attendee_list(meeting_id="m", cursor="next")
        res = app.we_doc.document.batch_update(doc_id="doc", requests=[], version=0)
        assert res.extension == [False, None]
    assert sent == [
        {"meetingid": "m", "cursor": "next"},
        {"docid": "doc", "requests": [], "version": 0},
    ]
