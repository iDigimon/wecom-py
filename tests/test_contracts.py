"""Replay independent wire fixtures against every synchronous and asynchronous API."""

import asyncio
import inspect
import json
from operator import attrgetter
from pathlib import Path
from typing import get_args, get_type_hints

import httpx
import pytest
from pydantic import ValidationError

from wecom_py import WorkAPIError, WorkNetworkError, async_client
from wecom_py import client as sync_client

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
# These operations use credentials, signatures or file handling outside JSON.
DEDICATED = {
    "agent.set_scope",
    "ai_bot.get_token",
    "ai_bot.response",
    "chat_data.upload_media",
    "corp_group.corp.get_token",
    "cgi_bin.get_token",
    "media.get",
    "media.get.js_sdk",
    "media.upload",
    "media.upload_attachment",
    "media.upload_img",
    "mini_app_pay.upload_image",
    "open_hw.get_device_token",
    "open_hw.get_model_token",
    "pay_tool.close_order",
    "pay_tool.get_order_detail",
    "pay_tool.get_order_list",
    "pay_tool.open_order",
    "service.get_app_qr_code",
    "service.get_auth_info",
    "service.get_corp_token",
    "service.get_provider_token",
    "service.get_suite_token",
    "service.media.upload",
    "service.v2.get_auth_info",
    "sync.contact_sync_success",
    "webhook.send",
    "webhook.upload_media",
    "we_doc.smart_sheet.webhook",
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
CORP_SECRETS = {
    "self-built": "appsecret",
    "customized": "secret",
    "contacts": "directory",
    "downstream": "appsecret",
    "customized-downstream": "secret",
}


def identities(asynchronous, pool, max_retries=0):
    """Bind each public identity to one explicit test transport.

    Args:
        asynchronous: Select native asynchronous clients.
        pool: Borrowed HTTPX pool of the selected mode.
        max_retries: Additional attempts for permitted GET requests.

    Returns:
        Root and derived clients by effective protocol identity.
    """

    def constructor(name):
        """Select a public client class.

        Args:
            name: Synchronous class name.

        Returns:
            Corresponding class for this mode.
        """
        return (
            getattr(async_client, "Async" + name)
            if asynchronous
            else getattr(sync_client, name)
        )

    options = dict(http_client=pool, max_retries=max_retries)
    app = constructor("Client")(corp_id="corp", secret="appsecret", **options)
    suite = constructor("ThirdPartyClient")(
        suite_id="suite-id", suite_secret="suite-key", suite_ticket="ticket", **options
    )
    model = constructor("HardwareClient")(
        model_id="model", model_secret="secret", model_ticket="ticket", **options
    )
    custom = constructor("CustomizedClient")(
        corp_id="corp", permanent_code="secret", **options
    )
    return {
        "self-built": app,
        "contacts": constructor("Client").for_contact_sync(
            corp_id="corp", secret="directory", **options
        ),
        "customized": custom,
        "suite": suite,
        "third-party": suite.for_corp(
            auth_corp_id="enterprise", permanent_code="permanent"
        ),
        "provider": constructor("ProviderClient")(
            corp_id="sp", provider_secret="secret", pay_key="pay-key", **options
        ),
        "bot": constructor("BotClient")(bot_id="bot", secret="secret", **options),
        "hardware": model,
        "device": model.for_device(device_sn="sn", device_secret="secret"),
        "downstream": app.for_downstream(corp_id="target", agent_id=1),
        "customized-downstream": custom.for_downstream(corp_id="target", agent_id=1),
    }


def resource(row, client):
    """Resolve an independent contract to a public bound method.

    Args:
        row: Public inventory record.
        client: Root or derived client.

    Returns:
        Public method with its original signature.
    """
    parts = row["resource"].split(".")[1:]
    modules = [p for i, p in enumerate(parts[:-2]) if not i or parts[i - 1] != p]
    return attrgetter(".".join([*modules, parts[-1]]))(client)


def test_fixture_set():
    """Require exact correspondence, including non-positional changes."""
    assert set(CASES) == {row["id"] for row in ROUTES}
    assert len(CASES) == len(ROUTES)
    assert INVALID.keys() <= CASES.keys()


def test_application_grants():
    """Keep directory, application, component and suite grant types distinct."""
    rows = {row["id"]: row for row in ROUTES}
    for key, roles in {
        "corp.get_join_qr_code": ["contacts"],
        "agent.get_admin_list": ["customized", "third-party"],
        "agent.get_permissions": ["customized", "third-party"],
        "external_contact.customer_acquisition.get_comp_auth_info": ["third-party"],
        "external_contact.customer_acquisition.create_once_key": ["third-party"],
    }.items():
        assert rows[key]["roles"] == roles
        assert rows[key]["credential"] == "corp"
        assert rows[key]["token_param"] == "access_token"
    assert rows["service.get_admin_list"]["roles"] == ["suite", "third-party"]
    assert rows["service.get_admin_list"]["credential"] == "suite"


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
        assert values != args or any(
            type(v) is not type(args[k]) for k, v in values.items()
        )
        yield values


@pytest.mark.parametrize("row", ROUTES, ids=lambda r: r["id"])
def test_contract(row, monkeypatch, retry_waits):
    """Compare both clients to the wire contract, including failure cases.

    Args:
        row: Supported route with its expected HTTP policy.
        monkeypatch: Freeze signature inputs and nonce generation.
        retry_waits: Record only the waits before permitted retries.
    """
    monkeypatch.setattr("wecom_py._identity.time", lambda: 100)
    monkeypatch.setattr("wecom_py._identity.secrets.token_hex", lambda size: "nonce")
    fixture = CASES[row["id"]]
    current_role = row["roles"][0]
    expected_reply = fixture["reply"]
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
            if request.url.path == "/cgi-bin/gettoken":
                assert dict(request.url.params) == {
                    "corpid": "corp",
                    "corpsecret": CORP_SECRETS[current_role],
                }
            elif request.url.path == "/cgi-bin/service/get_corp_token":
                assert current_role == "third-party"
                assert dict(request.url.params) == {"suite_access_token": "suite"}
                assert (
                    json.loads(request.content)
                    == CASES["service.get_corp_token"]["body"]
                )
            return httpx.Response(200, json=TOKEN_REPLIES[request.url.path])
        assert request.method == row["method"]
        expected_query = fixture["query"].copy()
        if row["credential"] == "corp":
            expected_query["access_token"] = {
                "third-party": "authorized",
                "downstream": "downstream",
                "customized-downstream": "downstream",
            }.get(current_role, "corp")
        if row["id"] == "cgi_bin.get_token":
            expected_query["corpsecret"] = CORP_SECRETS[current_role]
        assert dict(request.url.params) == expected_query
        if row["token_param"]:
            assert row["token_param"] in request.url.params
        if fixture["body"] is not None:
            expected_body = fixture["body"]
            if row["id"] == "meeting.create" and current_role == "third-party":
                expected_body = {**expected_body, "cal_id": "calendar"}
            assert json.loads(request.content) == expected_body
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
        return httpx.Response(200, json=expected_reply)

    async def exercise(asynchronous):
        """Check a single mode with separate pools and caches.

        Args:
            asynchronous: Whether to await the resource.
        """
        nonlocal phase, current_role, expected_reply
        current_role = row["roles"][0]
        expected_reply = fixture["reply"]
        phase = "success"
        seen.clear()
        with httpx.Client(
            transport=httpx.MockTransport(reply), trust_env=False
        ) as sync:
            async with httpx.AsyncClient(
                transport=httpx.MockTransport(reply), trust_env=False
            ) as aio:
                clients = identities(
                    asynchronous, aio if asynchronous else sync, max_retries=1
                )
                call = resource(row, clients[current_role])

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

                raw = {"method": row["method"], "path": row["path"]}
                if row["id"] not in DEDICATED:
                    raw["params"] = {
                        k: int(v)
                        if k in ("agentid", "id", "department_id", "fuzzy", "tagid")
                        else v
                        for k, v in fixture["query"].items()
                        if k != row["token_param"]
                    }
                    raw["json"] = fixture["body"]
                for denied in clients.keys() - set(row["roles"]):
                    with pytest.raises(AttributeError):
                        resource(row, clients[denied])
                    with pytest.raises(ValueError):
                        await invoke(clients[denied].request, raw)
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
                seen.clear()
                public_request = clients[current_role].request
                if row["id"] in DEDICATED:
                    with pytest.raises(ValueError, match="dedicated"):
                        await invoke(public_request, raw)
                    assert not seen
                else:
                    raw_result = await invoke(public_request, raw)
                    assert raw_result == fixture["reply"]
                    assert seen == [row["path"]]
                for variant in fixture.get("reply_variants", []):
                    expected_reply = variant
                    seen.clear()
                    parsed = await invoke(call, args)
                    assert (
                        parsed.model_dump(by_alias=True, exclude_unset=True) == variant
                    )
                    assert seen == [row["path"]]
                    if row["id"] not in DEDICATED:
                        seen.clear()
                        assert await invoke(public_request, raw) == variant
                        assert seen == [row["path"]]
                expected_reply = fixture["reply"]
                for current_role in row["roles"][1:]:
                    if row["id"] == "user.list_id":
                        expected_reply = {
                            **fixture["reply"],
                            "dept_user": [
                                {"open_userid": "open-member", "department": 1}
                            ],
                        }
                    seen.clear()
                    other = resource(row, clients[current_role])
                    other_args = args
                    other_raw = raw
                    if row["id"] == "meeting.create" and current_role == "third-party":
                        with pytest.raises(ValidationError):
                            await invoke(other, args)
                        assert not seen
                        other_args = {**args, "cal_id": "calendar"}
                        other_raw = {
                            **raw,
                            "json": {**fixture["body"], "cal_id": "calendar"},
                        }
                    other_result = await invoke(other, other_args)
                    assert seen[-1] == row["path"]
                    if expected_reply is not None:
                        assert (
                            other_result.model_dump(by_alias=True, exclude_unset=True)
                            == expected_reply
                        )
                    else:
                        assert other_result == b"audio"
                    if row["id"] not in DEDICATED:
                        seen.clear()
                        raw_result = await invoke(
                            clients[current_role].request, other_raw
                        )
                        assert raw_result == expected_reply
                        assert seen == [row["path"]]
                current_role = row["roles"][0]
                expected_reply = fixture["reply"]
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
                if row["id"] == "corp_group.corp.remove_corp":
                    seen.clear()
                    with pytest.raises(WorkNetworkError):
                        await invoke(public_request, raw)
                    assert seen == [row["path"]]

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
                for asynchronous in (False, True):
                    clients = identities(asynchronous, aio if asynchronous else sync)
                    call = resource(row, clients[row["roles"][0]])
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
                for asynchronous in (False, True):
                    clients = identities(asynchronous, aio if asynchronous else sync)
                    result = resource(row, clients[row["roles"][0]])(**arguments)
                    if asynchronous:
                        await result

    asyncio.run(exercise())
    assert seen == [expected, expected]
