"""Replay independent wire fixtures against every synchronous and asynchronous API."""

import asyncio
import inspect
import json
from importlib import import_module
from pathlib import Path
from typing import get_args, get_type_hints

import httpx
import pytest
from pydantic import ValidationError

from wecom_py import (
    BotClient,
    Client,
    CustomizedClient,
    HardwareClient,
    ProviderClient,
    ThirdPartyClient,
    WorkAPIError,
    WorkNetworkError,
)

FIXTURES = Path(__file__).resolve().parent / "fixtures"
ROUTES = [
    json.loads(line)
    for line in (FIXTURES / "contracts.jsonl").read_text(encoding="utf-8").splitlines()
]
CASES = {
    row["id"]: row
    for row in map(
        json.loads,
        (FIXTURES / "routes.jsonl").read_text(encoding="utf-8").splitlines(),
    )
}
INVALID = {
    row["id"]: row["invalid"]
    for row in map(
        json.loads,
        (FIXTURES / "invalid_requests.jsonl").read_text(encoding="utf-8").splitlines(),
    )
}
TOKEN_REPLIES = {
    r["path"]: CASES[r["id"]]["reply"]
    for r in ROUTES
    if r["id"].split(".")[-1]
    in {
        "get_token",
        "get_suite_token",
        "get_corp_token",
        "get_provider_token",
        "get_model_token",
        "get_device_token",
    }
}


def identities(**options):
    """Configure isolated clients using only synthetic fixtures.

    Args:
        **options: Test transport configuration.

    Returns:
        Clients keyed by protocol roles.
    """
    app = Client(app_id="corp", secret_id="appsecret", **options)
    return {
        "self-built": app,
        "customized": CustomizedClient(app_id="corp", secret_id="secret", **options),
        "third-party": ThirdPartyClient(
            suite_id="suite-id",
            suite_secret="suite-key",
            suite_ticket="ticket",
            auth_corp_id="enterprise",
            permanent_code="permanent",
            **options,
        ),
        "provider": ProviderClient(
            corp_id="sp", provider_secret="secret", pay_key="pay-key", **options
        ),
        "bot": BotClient(bot_id="bot", secret_id="secret", **options),
        "hardware": HardwareClient(
            model_id="model",
            model_secret="secret",
            model_ticket="ticket",
            device_sn="sn",
            device_secret="secret",
            **options,
        ),
        "downstream": app.for_downstream(corp_id="target", agent_id=1),
    }


def role(row):
    """Choose one eligible identity for a route.

    Args:
        row: Independent protocol record.

    Returns:
        Key of the selected caller.
    """
    if row["auth"] == "企业":
        return next(
            k
            for k in ("self-built", "customized", "third-party")
            if k not in row["unsupported"]
        )
    return {
        "下游企业": "downstream",
        "套件": "third-party",
        "套件 ticket": "third-party",
        "服务商": "provider",
        "服务商 secret": "provider",
        "型号": "hardware",
        "型号 ticket": "hardware",
        "设备": "hardware",
        "机器人": "bot",
        "机器人签名": "bot",
        "注册同步": "provider",
    }.get(row["auth"], "self-built")


def resource(row, asynchronous):
    """Load an individual resource class.

    Args:
        row: Public inventory record.
        asynchronous: Select the mirrored resource.

    Returns:
        Resource constructor and public method name.
    """
    module, cls, name = row["resource"].rsplit(".", 2)
    if asynchronous:
        module = "aio_" + module
    return getattr(import_module("wecom_py." + module), cls), name


def test_fixture_set():
    """Require exact correspondence, including non-positional changes."""
    assert set(CASES) == {row["id"] for row in ROUTES}
    assert len(CASES) == len(ROUTES)
    assert INVALID.keys() <= CASES.keys()


def invalid_arguments(route, args):
    """Derive independent negative cases from the success arguments.

    Args:
        route: Contract identifier.
        args: Valid caller arguments.

    Yields:
        Arguments with specified omissions, overrides or oversized strings and lists.
    """
    for case in INVALID.get(route, ()):
        values = args.copy()
        for key in case.get("omit", ()):
            del values[key]
        values.update(case.get("set", {}))
        if "repeat" in case:
            key, unit, count = case["repeat"]
            values[key] = unit * count
        assert values != args
        yield values


@pytest.mark.parametrize("row", ROUTES, ids=lambda r: r["id"])
def test_contract(row, monkeypatch, retry_waits):
    """Compare both clients to the wire contract, including failure cases.

    Args:
        row: Supported route with its expected HTTP policy.
        monkeypatch: Freeze signature inputs and nonce generation.
        retry_waits: Record only the waits before permitted retries.
    """
    monkeypatch.setattr("wecom_py.client.time", lambda: 100)
    monkeypatch.setattr("wecom_py.client.secrets.token_hex", lambda size: "nonce")
    fixture = CASES[row["id"]]
    args = fixture["arguments"].copy()
    if args.get("media") == "@example":
        args["media"] = ("proof.png", b"\x89PNG\r\n\x1a\nexample", "image/png")
    seen = []
    phase = "success"

    def reply(request):
        """Check actual transport output and select the simulated response.

        Args:
            request: Outgoing HTTPX request.

        Returns:
            Simulated protocol response.
        """
        seen.append(request.url.path)
        assert request.url.scheme == "https" and request.url.host == row["host"]
        if request.url.path != row["path"]:
            return httpx.Response(200, json=TOKEN_REPLIES[request.url.path])
        assert request.method == row["method"]
        assert dict(request.url.params) == fixture["query"]
        if row["token_param"]:
            assert row["token_param"] in request.url.params
        if fixture["body"] is not None:
            assert json.loads(request.content) == fixture["body"]
        elif "media" in args:
            assert (
                b"proof.png" in request.content and b"filelength=15" in request.content
            )
        else:
            assert not request.content
        if phase == "error":
            return httpx.Response(403, json={"errcode": "48002", "errmsg": "denied"})
        if phase == "timeout":
            raise httpx.ReadTimeout("test timeout", request=request)
        if fixture["reply"] is None:
            return httpx.Response(200, content=b"audio")
        return httpx.Response(200, json=fixture["reply"])

    async def exercise(asynchronous):
        """Check a single mode with separate pools and caches.

        Args:
            asynchronous: Whether to await the resource.
        """
        nonlocal phase
        phase = "success"
        seen.clear()
        cls, name = resource(row, asynchronous)
        with httpx.Client(transport=httpx.MockTransport(reply)) as sync:
            async with httpx.AsyncClient(transport=httpx.MockTransport(reply)) as aio:
                clients = identities(
                    http_client=sync, async_http_client=aio, max_retries=1
                )
                call = getattr(cls(clients[role(row)]), name)

                async def invoke(method, values):
                    """Call through the selected interface.

                    Args:
                        method: Bound method under test.
                        values: Caller arguments.

                    Returns:
                        Decoded business result.
                    """
                    result = method(**values)
                    return await result if asynchronous else result

                for denied in row["unsupported"]:
                    with pytest.raises(ValueError):
                        await invoke(getattr(cls(clients[denied]), name), args)
                for invalid in invalid_arguments(row["id"], args):
                    with pytest.raises(ValueError):
                        await invoke(call, invalid)
                    assert not seen
                signature = inspect.signature(call)
                if "fields" in signature.parameters:
                    unpacked = get_args(signature.parameters["fields"].annotation)
                    if unpacked and hasattr(unpacked[0], "__required_keys__"):
                        for key in unpacked[0].__required_keys__:
                            without = args.copy()
                            del without[key]
                            for invalid in (without, {**args, key: None}):
                                with pytest.raises(ValidationError) as failed:
                                    await invoke(call, invalid)
                                assert any(
                                    e["loc"] == (key,) for e in failed.value.errors()
                                )
                assert not seen
                result = await invoke(call, args)
                assert seen[-1] == row["path"]
                assert seen.count(row["path"]) == 1
                if row["credential"] is None:
                    assert len(seen) == 1
                typ = get_type_hints(call)["return"]
                assert isinstance(result, get_args(typ) or typ)
                if fixture["reply"] is None:
                    assert result == b"audio"
                else:
                    assert set(result.model_extra or {}) <= {"example_extension"}
                    assert (
                        result.model_dump(by_alias=True, exclude_unset=True)
                        == fixture["reply"]
                    )
                phase = "error"
                seen.clear()
                with pytest.raises(WorkAPIError) as error:
                    await invoke(call, args)
                assert (error.value.code, error.value.status_code) == (48002, 403)
                assert seen == [row["path"]]
                phase = "timeout"
                seen.clear()
                with pytest.raises(WorkNetworkError):
                    await invoke(call, args)
                assert seen == [row["path"]] * (1 + int(row["retry"]))

    asyncio.run(exercise(False))
    asyncio.run(exercise(True))
    sync_wait, async_wait = retry_waits
    assert sync_wait.call_count == async_wait.await_count == int(row["retry"])


@pytest.mark.parametrize(
    ("route", "changes", "location"),
    [
        ("ai_bot.topic.search", {"permission": 1, "public_range": {}}, None),
        ("agent.batch_set_workbench_data", {"data": {"type": "image"}}, ("data",)),
        ("exmail.app.compose_send", {"to": {"emails": [], "userids": []}}, ("to",)),
        (
            "hr.get_staff_info",
            {"field_ids": [{"field_id": 1}]},
            ("field_ids", 0, "fieldid"),
        ),
        (
            "hr.update_staff_info",
            {"update_items": [{"fieldid": 1, "value_uint32": "1"}]},
            ("update_items", 0, "value_uint32"),
        ),
        ("message.send", {"text": {"contnet": "Hi"}}, ("text", "content")),
        ("message.send", {"text": {"content": 1}}, ("text", "content")),
        ("message.send", {"text": None}, ("text",)),
        ("message.send", {"msg_type": "textcard"}, ("text_card",)),
        ("message.send", {"msg_type": "unknown"}, ("msgtype",)),
        ("message.send", {"msg_type": "image", "image": {}}, ("image", "media_id")),
        ("message.send", {"safe": 2}, ("safe",)),
        ("message.send", {"safe": True}, ("safe",)),
        ("message.send", {"safe": 0.0}, ("safe",)),
        ("message.send", {"to_user": ""}, ()),
        (
            "webhook.send",
            {"msg_type": "image", "image": {"base64": "AA=="}},
            ("image", "md5"),
        ),
        (
            "webhook.send",
            {"text": {"content": "Hi", "mentioned_list": [1]}},
            ("text", "mentioned_list", 0),
        ),
        ("app_chat.send", {"msg_type": "video"}, ("video",)),
        (
            "external_contact.message.send",
            {"msg_type": "miniprogram"},
            ("mini_program",),
        ),
        ("ai_bot.response", {"markdown": {}}, ("markdown", "content")),
        ("kf.send_msg", {"msg_type": "file"}, ("file",)),
        ("kf.send_msg_on_event", {"msg_type": "msgmenu"}, ("msg_menu",)),
        ("agent.set_workbench_data", {"type": "webview"}, ("webview",)),
        ("user.create", {"email": ""}, ()),
        ("we_doc.del_doc", {"form_id": "form"}, ()),
        ("we_doc.del_doc", {"doc_id": ""}, ()),
        ("meeting.rooms.call", {"meeting_room_id": "room"}, ()),
        (
            "meeting.rooms.call",
            {"mra_address": {"protocol": 1}},
            ("mra_address", "dial_string"),
        ),
        (
            "meeting.create",
            {"settings": {"hosts": {"userid": [0]}}},
            ("settings", "hosts", "userid", 0),
        ),
        (
            "exmail.app.compose_send",
            {"attachment_list": [{"file_name": "a"}]},
            ("attachment_list", 0, "content"),
        ),
        (
            "we_doc.smart_sheet.add_records",
            {"records": [{"value": {}}]},
            ("records", 0, "values"),
        ),
    ],
)
def test_invalid_request_fields(route, changes, location):
    """Reject malformed nested objects and missing alternatives before token lookup.

    Args:
        route: Fixture to extend.
        changes: Invalid replacements for a subset of valid arguments.
        location: Expected Pydantic location, or None for a resource-level check.
    """
    row = next(entry for entry in ROUTES if entry["id"] == route)
    arguments = {**CASES[route]["arguments"], **changes}

    def reject(request):
        """Fail on any request including credential acquisition.

        Args:
            request: Unexpected HTTP request.
        """
        pytest.fail(request.url.path)

    async def exercise():
        """Check that both implementations report the same field."""
        with httpx.Client(
            transport=httpx.MockTransport(reject), trust_env=False
        ) as sync:
            async with httpx.AsyncClient(
                transport=httpx.MockTransport(reject), trust_env=False
            ) as aio:
                clients = identities(http_client=sync, async_http_client=aio)
                for asynchronous in (False, True):
                    cls, name = resource(row, asynchronous)
                    call = getattr(cls(clients[role(row)]), name)
                    error = ValidationError if location is not None else ValueError
                    with pytest.raises(error) as failed:
                        if asynchronous:
                            await call(**arguments)
                        else:
                            call(**arguments)
                    if location is None:
                        assert "public_range" in str(failed.value)
                    else:
                        assert location in {e["loc"] for e in failed.value.errors()}

    asyncio.run(exercise())


@pytest.mark.parametrize(
    ("route", "arguments", "expected"),
    [
        (
            "user.update",
            {
                "user_id": "member",
                "email": None,
                "biz_mail": None,
                "position": "岗" * 128,
            },
            {
                "userid": "member",
                "email": None,
                "biz_mail": None,
                "position": "岗" * 128,
            },
        ),
        (
            "device_data.get_check_in_data",
            {
                "user_type": 0,
                "begin_time": 0,
                "end_time": 31 * 86400,
                "data_filter_type": 2,
                "device_sn_list": [],
                "open_user_id_list": ["member"],
            },
            {
                "user_type": 0,
                "begin_time": 0,
                "end_time": 31 * 86400,
                "data_filter_type": 2,
                "device_sn_list": [],
                "open_userid_list": ["member"],
            },
        ),
        (
            "we_drive.file_upload_init",
            {
                "space_id": "space",
                "father_id": "root",
                "file_name": "example",
                "size": 1,
                "block_sha": ["digest"],
            },
            {
                "spaceid": "space",
                "fatherid": "root",
                "file_name": "example",
                "size": 1,
                "block_sha": ["digest"],
            },
        ),
        (
            "meeting.update",
            {
                "meeting_id": "m",
                "meeting_start": 2051222400,
                "meeting_duration": 300,
                "agent_id": 1,
                "remind_time": 0,
            },
            {
                "meetingid": "m",
                "meeting_start": 2051222400,
                "meeting_duration": 300,
                "agentid": 1,
                "remind_time": 0,
            },
        ),
        (
            "meeting.real_control.set",
            {"meeting_id": "m", "mute_all": False, "allow_unmute_self": False},
            {"meetingid": "m", "mute_all": False, "allow_unmute_self": False},
        ),
        (
            "exmail.user_option.update",
            {"user_id": "member", "option": {"list": [{"type": 2, "value": "0"}]}},
            {"userid": "member", "option": {"list": [{"type": 2, "value": "0"}]}},
        ),
        (
            "exmail.group.update",
            {
                "group_id": "group",
                "allow_type": 3,
                "allow_email_list": {"list": ["member@example.org"]},
                "department_list": 1,
            },
            {
                "groupid": "group",
                "allow_type": 3,
                "allow_emaillist": {"list": ["member@example.org"]},
                "department_list": 1,
            },
        ),
        (
            "oa.get_approval_info",
            {
                "start_time": "0",
                "end_time": str(31 * 86400),
                "size": 100,
                "new_cursor": "",
            },
            {
                "starttime": "0",
                "endtime": str(31 * 86400),
                "size": 100,
                "new_cursor": "",
            },
        ),
        (
            "we_doc.smart_sheet.add_view",
            {
                "doc_id": "d",
                "sheet_id": "s",
                "view_title": "Gantt",
                "view_type": "VIEW_TYPE_GANTT",
                "property_gantt": {
                    "start_date_field_id": "a",
                    "end_date_field_id": "b",
                },
            },
            {
                "docid": "d",
                "sheet_id": "s",
                "view_title": "Gantt",
                "view_type": "VIEW_TYPE_GANTT",
                "property_gantt": {
                    "start_date_field_id": "a",
                    "end_date_field_id": "b",
                },
            },
        ),
        (
            "meeting.webinar.update",
            {
                "meeting_id": "m",
                "title": "Test",
                "start_time": "2051222400",
                "end_time": "2051226000",
                "playback_for_audience": True,
                "media_setting": [{"auto_record_type": "cloud"}],
                "admission_type": 2,
                "password": "0123",
            },
            {
                "meetingid": "m",
                "title": "Test",
                "start_time": "2051222400",
                "end_time": "2051226000",
                "playback_for_audience": True,
                "media_setting": [{"auto_record_type": "cloud"}],
                "admission_type": 2,
                "password": "0123",
            },
        ),
    ],
)
def test_alternative_requests(route, arguments, expected):
    """Exercise both clients with valid conditional fields and inclusive limits.

    Args:
        route: Interface identifier.
        arguments: Caller input for the alternative branch.
        expected: Exact protocol keys and values.
    """
    row = next(item for item in ROUTES if item["id"] == route)
    seen = []

    def reply(request):
        """Serve credentials and collect the serialized payload.

        Args:
            request: Mock HTTP request.

        Returns:
            Successful protocol response.
        """
        if request.url.path != row["path"]:
            return httpx.Response(200, json=TOKEN_REPLIES[request.url.path])
        seen.append(json.loads(request.content))
        return httpx.Response(200, json=CASES[route]["reply"])

    async def exercise():
        """Call the synchronous and asynchronous resources with isolated pools."""
        with httpx.Client(
            transport=httpx.MockTransport(reply), trust_env=False
        ) as sync:
            async with httpx.AsyncClient(
                transport=httpx.MockTransport(reply), trust_env=False
            ) as aio:
                client = identities(http_client=sync, async_http_client=aio)[role(row)]
                for asynchronous in (False, True):
                    cls, name = resource(row, asynchronous)
                    result = getattr(cls(client), name)(**arguments)
                    if asynchronous:
                        await result

    asyncio.run(exercise())
    assert seen == [expected, expected]
