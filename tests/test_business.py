"""Check protocol branches that cannot be validated with a status-only reply."""

import base64
import hmac
import json
from io import BytesIO

import httpx
import pytest
from pydantic import ValidationError

from wecom_py import (
    BotClient,
    Client,
    ProviderClient,
    WorkAPIError,
    WorkSystemError,
)
from wecom_py.api.ai_bot.topic import TopicAPI
from wecom_py.api.external_contact.group_message import GroupMessageAPI
from wecom_py.api.media import MediaAPI
from wecom_py.api.meeting import MeetingAPI
from wecom_py.api.mini_app_pay import MiniAppPayAPI
from wecom_py.api.oa.approval import ApprovalAPI
from wecom_py.api.pay_tool import PayToolAPI
from wecom_py.api.we_doc.document import DocumentAPI
from wecom_py.api.we_doc.form import FormAPI
from wecom_py.api.we_drive.file import FileAPI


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
        api = PayToolAPI(provider)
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
        provider.pay_key = "test"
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
        client = BotClient(bot_id="id", secret_id="key", http_client=http)
        api = TopicAPI(client)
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
        if request.url.path.endswith("/upload_image"):
            assert b'.png"' in request.content and png in request.content
            assert b"image/png" in request.content
            return httpx.Response(200, json={"media_id": "ok"})
        return next(files)

    with httpx.Client(transport=httpx.MockTransport(reply)) as pool:
        app = Client(http_client=pool)
        app.token_store.set("access_token", "test")
        api = MediaAPI(app)
        assert api.get(media_id="id") == content
        with pytest.raises(WorkAPIError):
            api.get(media_id="id")
        for payload in (png, BytesIO(png)):
            MiniAppPayAPI(app).upload_image(media=payload)
        with pytest.raises(ValueError):
            MiniAppPayAPI(app).upload_image(media=b"unknown")


def test_conditions():
    """Reject missing alternatives before obtaining any credentials."""
    with Client() as client:
        for method, kwargs in [
            (GroupMessageAPI(client).add_msg_template, {}),
            (FileAPI(client).file_download, {}),
            (DocumentAPI(client).doc_share, {}),
            (
                FormAPI(client).get_form_statistic,
                dict(req_type=2, repeated_id="r", end_time=30),
            ),
            (MeetingAPI(client).get_info, {}),
            (
                ApprovalAPI(client).apply_event,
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
        sent.append(json.loads(request.content))
        return httpx.Response(200, json={"errcode": 0, "extension": [False, None]})

    with httpx.Client(transport=httpx.MockTransport(reply)) as pool:
        app = Client(http_client=pool)
        app.token_store.set("access_token", "test")
        MeetingAPI(app).get_real_time_attendee_list(meeting_id="m", cursor="next")
        res = DocumentAPI(app).batch_update(doc_id="doc", requests=[], version=0)
        assert res.extension == [False, None]
    assert sent == [
        {"meetingid": "m", "cursor": "next"},
        {"docid": "doc", "requests": [], "version": 0},
    ]
