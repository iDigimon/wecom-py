"""独立生成加密输入，验证所有回调分支、模型、身份与回复权限."""

import asyncio
import base64
import hashlib
import json
import re
import runpy
import struct
import threading
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

import httpx
import pytest
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from wecom_py import (
    AsyncHardwareClient,
    AsyncThirdPartyClient,
    Client,
    CustomizedClient,
    HardwareClient,
    ThirdPartyClient,
    TokenManager,
)
from wecom_py.callback import Callback, MemoryTicketStore, TicketRecord, models, replies
from wecom_py.exceptions import (
    CallbackConfigError,
    CallbackDecryptError,
    CallbackFormatError,
    CallbackIdentityError,
    CallbackSignatureError,
    TicketError,
)

FIXTURES = Path(__file__).parent / "fixtures"
KEY = bytes(range(32))
CONFIG = {"token": "test", "encoding_aes_key": base64.b64encode(KEY).decode()[:-1]}
NOW = 1700000000
CORP = Callback.for_corp(corp_id="corp", **CONFIG)
ROWS = [
    json.loads(line)
    for line in (FIXTURES / "callback_contracts.jsonl").read_text().splitlines()
]
SAMPLES = [
    json.loads(line)
    for line in (FIXTURES / "callback_samples.jsonl").read_text().splitlines()
]
BODIES = {row["id"]: row["body"] for row in SAMPLES}


def xml(fields):
    """Encode fixture fields without using SDK serialization.

    Args:
        fields: Ordered protocol values.

    Returns:
        One level of XML markup.
    """
    result = ""
    for key, value in fields.items():
        for v in value if isinstance(value, list) else [value]:
            content = xml(v) if isinstance(v, dict) else escape(str(v))
            result += f"<{key}>{content}</{key}>"
    return result


def packet(body, receiver="corp", *, frame=None, encrypted=None, personal=False):
    """Build a signed synthetic POST independently of the SDK.

    Args:
        body: Plain fixture fields or unparsed bytes.
        receiver: Recipient ID.
        frame: Optional padded frame for negative tests.
        encrypted: Optional pre-encoded ciphertext.
        personal: Use the personal application's empty identity suffix.

    Returns:
        Request body and query fields.
    """
    model = receiver == "model"
    if isinstance(body, dict):
        body = (json.dumps(body) if model else f"<xml>{xml(body)}</xml>").encode()
    if frame is None:
        frame = (
            b"abcdefghijklmnop"
            + struct.pack(">I", len(body))
            + body
            + (b"" if personal else receiver.encode())
        )
        n = 32 - len(frame) % 32
        frame += bytes([n]) * n
    if encrypted is None:
        enc = Cipher(algorithms.AES(KEY), modes.CBC(KEY[:16])).encryptor()
        encrypted = base64.b64encode(enc.update(frame) + enc.finalize()).decode()
    signature = hashlib.sha1(
        "".join(sorted(["test", str(NOW), "abc", encrypted])).encode()
    ).hexdigest()
    outer = (
        json.dumps({"tousername": receiver, "encrypt": encrypted})
        if model
        else f"<xml><ToUserName>{receiver}</ToUserName><Encrypt>{encrypted}</Encrypt></xml>"
    )
    return outer.encode(), dict(
        msg_signature=signature, timestamp=str(NOW), nonce="abc"
    )


def unpack(body, receiver=b"corp"):
    """Read a signed XML reply.

    Args:
        body: SDK response body.
        receiver: Expected recipient suffix.

    Returns:
        Parsed and checked inner XML.
    """
    outer = ET.fromstring(body)
    encrypted = outer.findtext("Encrypt")
    nonce = outer.findtext("Nonce")
    stamp = outer.findtext("TimeStamp")
    assert encrypted and nonce and stamp
    assert (
        outer.findtext("MsgSignature")
        == hashlib.sha1(
            "".join(sorted(["test", stamp, nonce, encrypted])).encode()
        ).hexdigest()
    )
    dec = Cipher(algorithms.AES(KEY), modes.CBC(KEY[:16])).decryptor()
    frame = dec.update(base64.b64decode(encrypted)) + dec.finalize()
    n = frame[-1]
    assert 1 <= n <= 32 and frame.endswith(bytes([n]) * n)
    length = int.from_bytes(frame[16:20], "big")
    assert frame[20 + length : -n] == receiver
    return ET.fromstring(frame[20 : 20 + length])


def component(role, endpoint, store):
    """Bind the expected recipient for one fixture.

    Args:
        role: Configured application role.
        endpoint: Message, event, command or model.
        store: Ticket backend.

    Returns:
        Independent callback component and expected receiver.
    """
    if endpoint == "model":
        return Callback.for_model(
            model_id="model", ticket_store=store, model_ack=b"ok", **CONFIG
        ), "model"
    if endpoint == "suite":
        return Callback.for_suite(
            suite_id="suite", ticket_store=store, role=role, **CONFIG
        ), "suite"
    return Callback.for_corp(corp_id="corp", role=role, **CONFIG), "corp"


def test_complete_inventory():
    """Require one registered model, documented source and sample per branch."""
    assert len(ROWS) == len(SAMPLES) == len(BODIES) == len(models._ROUTES)
    assert set(BODIES) == set(models._ROUTES) == {r["id"] for r in ROWS}
    assert len(set(r["model"] for r in ROWS)) == len(ROWS)
    for row in ROWS:
        assert row["sources"] and row["checked_on"] and row["roles"]
        model, roles, permission, _ = models._ROUTES[row["id"]]
        assert model.__name__ == row["model"]
        assert list(roles) == row["roles"] and permission == row["reply"]
        assert not model.__name__.startswith("Unknown")


def test_callback_examples(monkeypatch, tmp_path):
    """Execute the README examples with synthetic URL, message and ticket requests.

    Args:
        monkeypatch: Supply temporary environment variables and freeze time.
        tmp_path: Directory for the combined example script.
    """
    for key, value in {
        "CORPID": "corp",
        "CALLBACK_TOKEN": CONFIG["token"],
        "CALLBACK_AES_KEY": CONFIG["encoding_aes_key"],
        "SUITE_ID": "suite",
        "SUITE_SECRET": "example",
        "SUITE_CALLBACK_TOKEN": CONFIG["token"],
        "SUITE_CALLBACK_AES_KEY": CONFIG["encoding_aes_key"],
    }.items():
        monkeypatch.setenv(key, value)
    monkeypatch.setattr("time.time", lambda: NOW)
    readme = (FIXTURES.parents[1] / "README.md").read_text(encoding="utf-8")
    section = readme.split("## 接收企业微信回调\n", 1)[1].split("\n## ", 1)[0]
    snippets = re.findall(r"^```python\n(.*?)^```", section, re.M | re.S)
    assert len(snippets) == 3
    path = tmp_path / "callbacks.py"
    path.write_text("\n".join(snippets), encoding="utf-8")
    namespace = runpy.run_path(str(path))
    with namespace["client"]:
        body, query = packet(b"echo")
        echo = ET.fromstring(body).findtext("Encrypt")
        assert namespace["verify"](dict(query, echostr=echo)) == b"echo"
        body, query = packet(BODIES["message.text"])
        reply = namespace["receive"](query, body)
        assert unpack(reply.body).findtext("Content") == "已收到你的消息。"
        result = asyncio.run(namespace["receive_async"](query, body))
        assert unpack(result.body).findtext("Content") == "已收到你的消息。"
        body, query = packet(BODIES["suite.suite_ticket"], "suite")
        assert namespace["commands"].dispatch(body, **query).body == b"success"
        assert namespace["tickets"].get("suite_ticket", "suite").value == "test-ticket"


@pytest.mark.parametrize("row", ROWS, ids=lambda row: row["id"])
def test_contract(row, monkeypatch):
    """Exercise every documented identity on both dispatch paths.

    Args:
        row: Independent callback contract.
        monkeypatch: Freeze ticket validity.
    """
    monkeypatch.setattr("time.time", lambda: NOW)
    key = row["id"]
    endpoint = key.split(".")[0]
    store = MemoryTicketStore()
    seen = []

    def handle(message):
        """Record the parsed event and reply when allowed.

        Args:
            message: Verified callback.

        Returns:
            An allowed reply or no content.
        """
        seen.append(message)
        if row["reply"] == "message":
            return replies.TextReply(content="你好 <&>")
        if row["reply"] == "card":
            return replies.UpdateButtonReply(replace_name="已读")
        return None

    for role in row["roles"]:
        cb, receiver = component(role, endpoint, store)
        body, query = packet(BODIES[key], receiver)
        cb.on(models.Incoming)(handle)
        for send in (cb.dispatch, cb.adispatch):
            result = send(body, **query)
            if asyncio.iscoroutine(result):
                result = asyncio.run(result)
            assert result.status_code == 200
            if key in ("suite.suite_ticket", "model.model_ticket"):
                assert not seen and result.ticket_update in ("saved", "duplicate")
                assert store.get(key.split(".")[1], receiver).value == "test-ticket"
            else:
                event = seen.pop()
                assert type(event) is getattr(models, row["model"])
                assert event.raw == cb.decrypt(body, **query)
            if row["reply"] == "none":
                assert (
                    result.body
                    == {"success": b"success", "empty": b"", "configurable": b"ok"}[
                        row["ack"]
                    ]
                )
            else:
                inner = unpack(result.body)
                assert inner.findtext("ToUserName") == "member"
                assert inner.findtext("FromUserName") == "corp"
                assert (
                    inner.findtext("Content") == "你好 <&>"
                    if row["reply"] == "message"
                    else inner.findtext("Button/ReplaceName") == "已读"
                )
        if row["reply"] == "none" and not key.endswith("_ticket"):
            denied, _ = component(role, endpoint, store)
            denied.on(models.Incoming)(lambda _: replies.TextReply(content="x"))
            with pytest.raises(CallbackFormatError):
                denied.dispatch(body, **query)
        for field, typ in row.get("fields", {}).items():
            if typ.endswith("?"):
                continue
            missing = dict(BODIES[key])
            del missing[field]
            invalid, sign = packet(missing, receiver)
            with pytest.raises(CallbackFormatError):
                cb.dispatch(invalid, **sign)
        assert not seen
    possible = (
        ("third-party", "customized")
        if endpoint == "suite"
        else ("self-built", "customized", "third-party")
    )
    if endpoint != "model":
        for role in set(possible) - set(row["roles"]):
            denied, _ = component(role, endpoint, store)
            with pytest.raises(CallbackIdentityError):
                denied.dispatch(body, **query)


# Generated from synthetic values with Tencent's Python sample, ported to Python 3.
@pytest.mark.parametrize(
    ("plain", "encrypted", "signature"),
    [
        [
            "01234567",
            "bY1gOx7ekFwHpev9qnToe6ZI7vf0zYFCzAbikJKvBgNOHKYlDNITkXCgMPmWj/ITKRsAzWztF20t3vDKpkfAwA==",
            "cedeb4c0576119e810bf04fc1108a2ff40841189",
        ],
        [
            "多字节验证🌍",
            "m3Ylj7Fo9/Ywu1RflCfuOBwMjG9ZUhoXHp4++ia7P6OulxGEquXKk41oycV4MnK11FhGFSNgP7/yIJXTRBIIWQ==",
            "1245d3acb635b69b00717b17be336a40fbf15bb4",
        ],
        [
            "<xml><Content>test</Content></xml>",
            "2EQ9nScTWrOFQH7+am5y0O17FHyfTDAZvP75X+7xUndaa0vDBpBgrA1aQ0ooOtJurmuPIwuD/ZSV4gki4fTYSw==",
            "ddd981676a78309c7fe1b0700ec47992baaee452",
        ],
    ],
)
def test_official_sample(plain, encrypted, signature):
    """Check SDK decoding against a separate implementation.

    Args:
        plain: Unaltered expected UTF-8 text.
        encrypted: External ciphertext with its original prefix.
        signature: External signature.
    """
    args = dict(timestamp=str(NOW), nonce="abc", msg_signature=signature)
    assert CORP.verify_url(echostr=encrypted, **args) == plain.encode()
    assert (
        CORP.decrypt(f"<xml><Encrypt>{encrypted}</Encrypt></xml>", **args)
        == plain.encode()
    )


def test_protocol_rejections():
    """Reject malformed frames, XML entities, ambiguous input and bad signatures."""
    body, query = packet(BODIES["message.text"])
    with pytest.raises(CallbackSignatureError):
        CORP.dispatch(body, **dict(query, nonce="changed"))
    with pytest.raises(CallbackSignatureError):
        CORP.decrypt(body, **dict(query, msg_signature="non-ascii字"))
    with pytest.raises(CallbackConfigError):
        Callback.for_corp(corp_id="corp", token="test", encoding_aes_key="?" * 43)
    for opts in (
        dict(encrypted="%%%"),
        dict(frame=b"a" * 32),
        dict(frame=b"a" * 16 + b"\xff" * 4 + b"a" * 11 + b"\x01"),
    ):
        data, args = packet(b"x", **opts)
        with pytest.raises(CallbackDecryptError):
            CORP.decrypt(data, **args)
    with pytest.raises(CallbackIdentityError):
        CORP.dispatch(body.replace(b"corp", b"other"), **query)
    other, args = packet(BODIES["message.text"], "other")
    with pytest.raises(CallbackIdentityError):
        CORP.decrypt(other.replace(b"other", b"corp"), **args)
    inner, args = packet(dict(BODIES["message.text"], ToUserName="another"))
    with pytest.raises(CallbackIdentityError):
        CORP.dispatch(inner, **args)
    for bad in (
        b"<!DOCTYPE xml [<!ENTITY secret 'x'>]><xml><Encrypt>&secret;</Encrypt></xml>",
        b"<xml/><xml/>",
        b"<xml>" * 35 + b"</xml>" * 35,
        body.replace(b"</xml>", b"<Encrypt>dup</Encrypt></xml>"),
        b"x" * 2100000,
    ):
        with pytest.raises(CallbackFormatError):
            CORP.decrypt(bad, **query)
    with pytest.raises(CallbackFormatError):
        CORP.dispatch(body, **dict(query, nonce=["a", "b"]))


def test_handler_selection_and_unknown():
    """Resolve typed handlers before fallback and preserve duplicated extension nodes."""
    cb = Callback.for_corp(corp_id="corp", **CONFIG)
    calls = []
    cb.on(models.Incoming)(lambda _: pytest.fail("wrong handler"))
    cb.on(models.UnknownEvent)(calls.append)
    cb.on(models.TextMessage)(calls.append)
    with pytest.raises(CallbackConfigError):
        cb.on(models.TextMessage)(calls.append)
    for kind in ("text", "future"):
        fields = dict(BODIES["message.text"], MsgType=kind, Extra=["a", "b"])
        body, args = packet(fields)
        cb.dispatch(body, **args)
        asyncio.run(cb.adispatch(body, **args))
    assert [type(v) for v in calls] == [models.TextMessage] * 2 + [
        models.UnknownEvent
    ] * 2
    assert all(v.model_extra["Extra"] == ["a", "b"] for v in calls)
    assert calls[0].content == "你好 🌍"
    assert calls[-1].raw.endswith(b"<Extra>a</Extra><Extra>b</Extra></xml>")
    for invalid in (
        dict(BODIES["message.text"], Content=["a", "b"]),
        dict(BODIES["message.text"], MsgType="event", Event="change_contact"),
    ):
        body, args = packet(invalid)
        with pytest.raises(CallbackFormatError):
            cb.dispatch(body, **args)
    assert len(calls) == 4


def test_async_handler():
    """Wait for native coroutines, propagate exceptions and never replay a handler."""
    cb = Callback.for_corp(corp_id="corp", **CONFIG)
    body, args = packet(BODIES["message.text"])
    calls = []

    @cb.on(models.TextMessage)
    async def process(message):
        """Raise an application error after receiving the message.

        Args:
            message: Parsed text.
        """
        calls.append(message)
        await asyncio.sleep(0)
        raise RuntimeError("application failure")

    with pytest.raises(TypeError):
        cb.dispatch(body, **args)
    with pytest.raises(RuntimeError, match="application failure"):
        asyncio.run(cb.adispatch(body, **args))
    assert len(calls) == 1


def test_client_factories():
    """Allow separate validation and delivery identities without network access."""
    body, query = packet(BODIES["message.text"])
    challenge, args = packet(b"url check", "provider")
    echo = ET.fromstring(challenge).findtext("Encrypt")
    with Client(corp_id="corp") as receiver:
        assert receiver.callback(**CONFIG).dispatch(body, **query).body == b""
    for application in (
        Client(corp_id="corp", secret="example"),
        CustomizedClient(corp_id="corp", permanent_code="grant"),
    ):
        with application as client:
            assert client.callback(**CONFIG).dispatch(body, **query).body == b""
            downstream = client.for_downstream(
                corp_id="other", agent_id=1, business_type=1
            )
            assert not hasattr(downstream, "callback")
    with ThirdPartyClient(
        suite_id="suite",
        suite_secret="unused",
        ticket_store=MemoryTicketStore(),
    ) as suite:
        client = suite.for_corp(auth_corp_id="corp", permanent_code="grant")
        cb = client.callback(**CONFIG, verify_id="provider")
        assert cb.verify_url(echostr=echo, **args) == b"url check"
        assert cb.dispatch(body, **query).body == b""
        with pytest.raises(CallbackIdentityError):
            cb.decrypt(challenge, **args)
        with pytest.raises(CallbackIdentityError):
            cb.verify_url(echostr=ET.fromstring(body).findtext("Encrypt"), **query)
    with pytest.raises(CallbackConfigError):
        ThirdPartyClient(
            suite_id="suite",
            suite_secret="unused",
            suite_ticket="old",
            ticket_store=MemoryTicketStore(),
        )


def test_personal_third_party(monkeypatch):
    """Require a configured tenant even when the encrypted suffix is empty.

    Args:
        monkeypatch: Freeze the clock for suite ticket validation.
    """
    monkeypatch.setattr("time.time", lambda: NOW)
    backend = MemoryTicketStore()
    with ThirdPartyClient(
        suite_id="suite", suite_secret="test", ticket_store=backend
    ) as suite_client:
        client = suite_client.for_corp(auth_corp_id="corp", permanent_code="grant")
        app = client.callback(**CONFIG, personal=True)
        suite = suite_client.suite_callback(**CONFIG, personal=True)
        with pytest.raises(CallbackConfigError):
            client.callback(**CONFIG, personal=True, verify_id="provider")
    with pytest.raises(CallbackConfigError):
        Callback.for_corp(**CONFIG, corp_id="corp", personal=True)
    challenge, query = packet(b"challenge", personal=True)
    echo = ET.fromstring(challenge).findtext("Encrypt")
    assert app.verify_url(echostr=echo, **query) == b"challenge"
    ordinary, params = packet(BODIES["message.text"])
    with pytest.raises(CallbackIdentityError):
        app.dispatch(ordinary, **params)
    data, args = packet(BODIES["message.text"], personal=True)
    with pytest.raises(CallbackIdentityError):
        CORP.dispatch(data, **args)
    unrelated, other = packet(
        dict(BODIES["message.text"], ToUserName="another"), personal=True
    )
    with pytest.raises(CallbackIdentityError):
        app.decrypt(unrelated, **other)
    app.on(models.TextMessage)(lambda m: replies.TextReply(content=m.content))
    for result in (
        app.dispatch(data, **args),
        asyncio.run(app.adispatch(data, **args)),
    ):
        assert unpack(result.body, b"").findtext("Content") == "你好 🌍"
    event, args = packet(BODIES["suite.suite_ticket"], "suite", personal=True)
    assert suite.dispatch(event, **args).ticket_update == "saved"
    assert asyncio.run(suite.adispatch(event, **args)).ticket_update == "duplicate"
    assert backend.get("suite_ticket", "suite").value == "test-ticket"


def test_callback_confidentiality():
    """Do not display message bodies, credentials or passive reply contents."""
    cb = Callback.for_corp(corp_id="corp", **CONFIG)
    seen = []
    cb.on(models.TextMessage)(seen.append)
    data, args = packet(dict(BODIES["message.text"], Content="private"))
    cb.dispatch(data, **args)
    for obj in (
        seen[0],
        replies.TextReply(content="private"),
        TicketRecord("private", NOW),
    ):
        assert "private" not in repr(obj) and "private" not in str(obj)
    assert CONFIG["encoding_aes_key"] not in repr(cb)
    wrong = Callback.for_corp(
        corp_id="corp",
        token="test",
        encoding_aes_key=base64.b64encode(bytes(32)).decode()[:-1],
    )
    with pytest.raises(CallbackDecryptError) as failure:
        wrong.dispatch(data, **args)
    assert "private" not in str(failure.value)


def test_ticket_updates(monkeypatch):
    """Protect token cache, event ordering, expiry and both ticket sources.

    Args:
        monkeypatch: Set the clock and check worker thread usage.
    """
    now = [NOW]
    monkeypatch.setattr("time.time", lambda: now[0])
    monkeypatch.setattr("wecom_py._session.time", lambda: now[0])
    monkeypatch.setattr("wecom_py.core.session.time", lambda: now[0])
    reads = []
    writes = []
    requests = []

    class Store(MemoryTicketStore):
        """Track the thread that accessed the external backend."""

        def get(self, kind, receiver):
            """Read and report the current thread.

            Args:
                kind: Credential family.
                receiver: Binding.

            Returns:
                Live ticket or None.
            """
            reads.append(threading.get_ident())
            return super().get(kind, receiver)

        def put(self, kind, receiver, record):
            """Write and report the current thread.

            Args:
                kind: Credential family.
                receiver: Binding.
                record: New ticket.

            Returns:
                Update outcome.
            """
            writes.append(threading.get_ident())
            return super().put(kind, receiver, record)

    def handle(request):
        """Simulate acquisition with the supplied ticket.

        Args:
            request: HTTPX request.

        Returns:
            Short-lived credential response.
        """
        payload = json.loads(request.content)
        kind = "model" if request.url.path.endswith("get_model_token") else "suite"
        requests.append((kind, payload[kind + "_ticket"]))
        return httpx.Response(
            200, json={kind + "_access_token": "issued", "expires_in": 30}
        )

    store = Store()
    manager = TokenManager()

    async def read_tickets():
        """Read fresh tickets on worker threads with native asynchronous transport."""
        async with (
            httpx.AsyncClient(
                transport=httpx.MockTransport(handle), trust_env=False
            ) as http,
            AsyncThirdPartyClient(
                suite_id="suite",
                suite_secret="secret",
                ticket_store=store,
                token_manager=manager,
                http_client=http,
            ) as suite,
            AsyncHardwareClient(
                model_id="model",
                model_secret="secret",
                ticket_store=store,
                token_manager=manager,
                http_client=http,
            ) as hardware,
        ):
            assert await suite.get_suite_access_token() == "issued"
            assert (
                requests[-1] == ("suite", "new") and reads[-1] != threading.get_ident()
            )
            await suite.service.auth.get_suite_token()
            assert reads[-1] != threading.get_ident()
            await hardware.open_hw.model.get_model_token()
            assert reads[-1] != threading.get_ident()
            assert requests[-1] == ("model", "test-ticket")

    pool = httpx.Client(transport=httpx.MockTransport(handle), trust_env=False)
    with (
        pool,
        ThirdPartyClient(
            suite_id="suite",
            suite_secret="secret",
            ticket_store=store,
            token_manager=manager,
            http_client=pool,
        ) as app,
        HardwareClient(
            model_id="model",
            model_secret="secret",
            ticket_store=store,
            token_manager=manager,
            http_client=pool,
        ) as hw,
    ):
        cb = app.suite_callback(**CONFIG)
        model = hw.callback(**CONFIG)
        with pytest.raises(TicketError):
            app.get_suite_access_token()
        with pytest.raises(TicketError):
            hw.open_hw.model.get_model_token()
        assert not requests
        body, query = packet(BODIES["suite.suite_ticket"], "suite")
        assert cb.dispatch(body, **query).ticket_update == "saved"
        assert app.get_suite_access_token() == "issued"
        assert cb.dispatch(body, **query).ticket_update == "duplicate"
        now[0] += 10
        fresh, params = packet(
            dict(
                BODIES["suite.suite_ticket"], SuiteTicket="new", TimeStamp=str(now[0])
            ),
            "suite",
        )
        result = asyncio.run(cb.adispatch(fresh, **params))
        assert result.ticket_update == "saved" and writes[-1] != threading.get_ident()
        assert cb.dispatch(body, **query).ticket_update == "stale"
        assert app.get_suite_access_token() == "issued" and requests == [
            ("suite", "test-ticket")
        ]
        now[0] += 20
        data, sign = packet(BODIES["model.model_ticket"], "model")
        assert model.dispatch(data, **sign).ticket_update == "saved"
        assert hw.open_hw.model.get_model_token().model_access_token == "issued"
        asyncio.run(read_tickets())
        assert app.get_suite_access_token() == "issued" and len(requests) == 5
        now[0] = NOW + 1800
        assert store.get("model_ticket", "model") is None
        assert store.get("suite_ticket", "suite").value == "new"
        with pytest.raises(TicketError):
            model.dispatch(data, **sign)
        now[0] += 10
        with pytest.raises(TicketError):
            app.get_suite_access_token()
        assert len(requests) == 5


def test_ticket_concurrency(monkeypatch):
    """Require atomic comparison, scope isolation and no leakage on failure.

    Args:
        monkeypatch: Freeze time and simulate storage failure.
    """
    from concurrent.futures import ThreadPoolExecutor

    monkeypatch.setattr("time.time", lambda: NOW)
    store = MemoryTicketStore()
    with ThreadPoolExecutor(max_workers=5) as workers:
        list(
            workers.map(
                lambda n: store.put(
                    "suite_ticket", "suite", TicketRecord(str(n), NOW - n)
                ),
                range(50),
            )
        )
    assert store.get("suite_ticket", "suite").value == "0"
    assert store.get("model_ticket", "suite") is None
    assert store.get("suite_ticket", "second") is None
    for record in [
        TicketRecord("private", NOW),
        TicketRecord("private", NOW + 301),
        TicketRecord("x" * 513, NOW),
        TicketRecord("", NOW),
    ]:
        with pytest.raises(TicketError):
            store.put("suite_ticket", "suite", record)
        assert "private" not in repr(record)

    def reject(*args):
        """Simulate an unsafe error in a caller-owned backend.

        Args:
            *args: Store update.
        """
        raise RuntimeError("private credentials")

    monkeypatch.setattr(store, "put", reject)
    body, args = packet(BODIES["suite.suite_ticket"], "suite")
    cb = Callback.for_suite(suite_id="suite", ticket_store=store, **CONFIG)
    with pytest.raises(TicketError) as failure:
        cb.dispatch(body, **args)
    assert "private" not in str(failure.value)
    with pytest.raises(CallbackConfigError):
        Callback.for_suite(suite_id="suite", **CONFIG).dispatch(body, **args)
    with pytest.raises(CallbackConfigError):
        cb.on(models.SuiteTicket)(lambda _: None)


def test_bad_tickets():
    """Refuse tampered, misdirected or malformed tickets without updating state."""
    store = MemoryTicketStore()
    hw = Callback.for_model(model_id="model", ticket_store=store, **CONFIG)
    model = BODIES["model.model_ticket"]
    for data in (
        dict(model, msg_type="command"),
        dict(model, event={"event_type": "other"}),
        dict(model, base_info={"model_id": "other"}),
        b'{"base_info":{},"base_info":{}}',
    ):
        body, args = packet(data, "model")
        with pytest.raises((CallbackFormatError, CallbackIdentityError)):
            hw.dispatch(body, **args)
    cb = Callback.for_suite(suite_id="suite", ticket_store=store, **CONFIG)
    for update in (
        {"SuiteId": "other"},
        {"InfoType": "create_auth"},
        {"SuiteTicket": ""},
        {"TimeStamp": "broken"},
    ):
        body, args = packet(dict(BODIES["suite.suite_ticket"], **update), "suite")
        with pytest.raises((CallbackFormatError, CallbackIdentityError)):
            cb.dispatch(body, **args)
    with pytest.raises(CallbackSignatureError):
        cb.dispatch(body, **dict(args, msg_signature="0" * 40))
    assert (
        store.get("model_ticket", "model") is None
        and store.get("suite_ticket", "suite") is None
    )


ACTION = replies.CardAction(type_=1, url="https://example.org")
SUBMIT = replies.SubmitButton(key="submit")


@pytest.mark.parametrize(
    ("reply", "kind", "path", "expected"),
    [
        (replies.TextReply(content="a<&>"), "text", "Content", "a<&>"),
        (replies.ImageReply(media_id="image"), "image", "Image/MediaId", "image"),
        (replies.VoiceReply(media_id="audio"), "voice", "Voice/MediaId", "audio"),
        (
            replies.VideoReply(media_id="video", title="title"),
            "video",
            "Video/Title",
            "title",
        ),
        (
            replies.NewsReply(
                articles=[replies.Article(title="article", url="https://example.org")]
            ),
            "news",
            "Articles/item/Title",
            "article",
        ),
        (
            replies.UpdateButtonReply(replace_name="done"),
            "update_button",
            "Button/ReplaceName",
            "done",
        ),
        *[
            (
                replies.UpdateTemplateCardReply(template_card=card),
                "update_template_card",
                "TemplateCard/CardType",
                card.card_type,
            )
            for card in (
                replies.TextNoticeCard(sub_title_text="notice", card_action=ACTION),
                replies.NewsNoticeCard(
                    card_image={"Url": "https://example.org/img"}, card_action=ACTION
                ),
                replies.ButtonCard(
                    button_list=[replies.CardButton(key="done", text="完成")]
                ),
                replies.VoteCard(
                    check_box={
                        "QuestionKey": "q",
                        "Disable": False,
                        "OptionList": [{"Id": "a", "Text": "A", "IsChecked": True}],
                    },
                    submit_button=SUBMIT,
                ),
                replies.MultipleCard(select_list=[], submit_button=SUBMIT),
            )
        ],
    ],
)
def test_reply_models(reply, kind, path, expected):
    """Verify each passive reply on the wire.

    Args:
        reply: Typed response.
        kind: Wire type.
        path: XML path.
        expected: Protocol value.
    """
    cb = Callback.for_corp(corp_id="corp", **CONFIG)
    cb.on(models.Incoming)(lambda _: reply)
    key = "event.template_card_event" if kind.startswith("update_") else "message.text"
    body, args = packet(BODIES[key])
    for result in [cb.dispatch(body, **args), asyncio.run(cb.adispatch(body, **args))]:
        root = unpack(result.body)
        assert root.findtext("MsgType") == kind
        assert root.findtext(path) == expected
        if expected == "vote_interaction":
            assert root.findtext("TemplateCard/CheckBox/Disable") == "false"
            assert root.findtext("TemplateCard/CheckBox/OptionList/IsChecked") == "true"
    denied, params = packet(
        BODIES[
            "message.text"
            if kind.startswith("update_")
            else "event.template_card_event"
        ]
    )
    with pytest.raises(CallbackFormatError):
        cb.dispatch(denied, **params)


def test_invalid_reply():
    """Validate byte limits and required card fields before sending a reply."""
    from pydantic import ValidationError

    with pytest.raises(ValidationError):
        replies.TextReply(content="汉" * 683)
    with pytest.raises(ValidationError):
        replies.TextNoticeCard(card_action=ACTION)
    with pytest.raises(ValidationError):
        replies.CardAction(type_=2, url="https://example.org")
    with pytest.raises(ValidationError):
        replies.NewsReply(articles=[])
    with pytest.raises(ValidationError):
        replies.HorizontalContent(key_name="file", type_=2)
    with pytest.raises(ValidationError):
        replies.CardJump(type_=1, title="link")
    with pytest.raises(ValidationError):
        replies.CheckBox(question_key="q", option_list=[])
    with pytest.raises(ValidationError):
        replies.CardSelection(
            question_key="q", option_list=[replies.CardOption(id="a", text="A")] * 11
        )
    with pytest.raises(ValidationError):
        replies.ActionMenu(action_list=[replies.CardMenuAction(key="k", text="t")] * 2)
    card = replies.TextNoticeCard(
        main_title=replies.CardTitle(title="notice"),
        card_action=ACTION,
        quote_area=replies.QuoteArea(type_=2, app_id="example"),
        horizontal_content_list=[
            replies.HorizontalContent(key_name="file", type_=2, media_id="example")
        ],
        jump_list=[replies.CardJump(type_=2, title="link", app_id="example")],
    )
    assert card.to_payload()["QuoteArea"]["Appid"] == "example"
    assert card.to_payload()["JumpList"][0]["AppId"] == "example"


def test_shared_backend_and_business_deduplication(tmp_path, monkeypatch):
    """Exercise two SQLite backends and the business transaction example.

    Args:
        tmp_path: Temporary database directory.
        monkeypatch: Set a deterministic issuance time.
    """
    import sqlite3
    from contextlib import closing

    example = runpy.run_path(str(FIXTURES.parents[1] / "examples" / "callback.py"))
    monkeypatch.setattr("time.time", lambda: NOW)
    store = example["SQLiteTicketStore"]
    first = store(tmp_path / "tickets.db")
    second = store(tmp_path / "tickets.db")
    ticket = TicketRecord("current", NOW)
    assert first.put("suite_ticket", "suite", ticket) == "saved"
    assert second.get("suite_ticket", "suite") == ticket
    assert second.put("suite_ticket", "suite", TicketRecord("old", NOW - 1)) == "stale"
    assert second.put("suite_ticket", "suite", ticket) == "duplicate"
    assert first.get("model_ticket", "suite") is None
    assert first.get("suite_ticket", "suite") == ticket
    cb = Callback.for_corp(corp_id="corp", **CONFIG)
    file = tmp_path / "orders.db"
    example["register_orders"](cb, file)
    body, args = packet(BODIES["message.text"])
    assert unpack(cb.dispatch(body, **args).body).findtext("Content") == "工单号 1"
    assert (
        unpack(asyncio.run(cb.adispatch(body, **args)).body).findtext("Content")
        == "工单号 1"
    )
    with closing(sqlite3.connect(file)) as db:
        assert db.execute("SELECT COUNT(*) FROM orders").fetchone() == (1,)


def test_reply_inventory():
    """Verify every indexed reply, including the five card subtypes."""
    from typing import get_args

    rows = [
        json.loads(row)
        for row in (FIXTURES / "callback_replies.jsonl").read_text().splitlines()
    ]
    reply_types = set(get_args(replies.Reply))
    reply_types.remove(replies.UpdateTemplateCardReply)
    reply_types.update(
        get_args(
            replies.UpdateTemplateCardReply.model_fields["template_card"].annotation
        )
    )
    assert {getattr(replies, row["model"]) for row in rows} == reply_types
    assert len({row["id"] for row in rows}) == len(rows) == len(reply_types)
    index = (FIXTURES.parents[1] / "API.md").read_text(encoding="utf-8")
    groups = {
        "message": "应用消息",
        "event": "应用事件",
        "suite": "套件与模板指令",
        "model": "硬件型号票据",
    }
    roles = {
        "self-built": "自建",
        "customized": "代开发",
        "third-party": "第三方",
        "hardware": "型号",
    }
    kinds = {"none": "—", "message": "普通回复", "card": "卡片更新"}
    table = {}
    for line in index.split("### callback\n", 1)[1].splitlines():
        if line.startswith("#### "):
            heading = line.removeprefix("#### ")
        elif line.startswith("| `"):
            key, model, *details, links = line[2:-2].split(" | ")
            key = key.strip("`")
            assert key not in table
            table[key] = (heading, model.strip("`"), details, links)
    for row in ROWS + rows:
        key = row["id"]
        if row.get("compatibility_only"):
            assert key not in table
            continue
        heading, model, details, links = table.pop(key)
        assert model == row["model"]
        if "roles" in row:
            assert heading == groups[key.partition(".")[0]]
            assert details.pop(0) == "、".join(roles[r] for r in row["roles"])
        else:
            assert heading == "被动回复"
        assert details == [kinds[row["reply"]]]
        assert links == "、".join(
            f"[{n}](https://developer.work.weixin.qq.com/document/path/{n})"
            for n in row["sources"]
        )
    assert not table


@pytest.mark.parametrize(
    "row", [r for r in ROWS if r.get("timestamp_field")], ids=lambda r: r["id"]
)
def test_branch_time_fields(row):
    """Accept the example spelling locally and reject conflicting timestamps.

    Args:
        row: Branch with a dedicated timestamp field.
    """
    key = row["id"]
    endpoint = key.split(".")[0]
    callback, receiver = component(row["roles"][0], endpoint, MemoryTicketStore())
    fields = dict(BODIES[key])
    canonical = row["timestamp_field"]
    alternate = "TimeStamp" if canonical == "CreateTime" else "CreateTime"
    fields[alternate] = fields.pop(canonical)
    if key == "event.device_checkin_data_report":
        fields["CheckInDataList"] = fields.pop("CheckinDataList")
    seen = []
    callback.on(getattr(models, row["model"]))(seen.append)
    body, query = packet(fields, receiver)
    callback.dispatch(body, **query)
    asyncio.run(callback.adispatch(body, **query))
    assert len(seen) == 2
    for event in seen:
        assert event.model_dump(by_alias=True)[canonical] == NOW
        assert event.raw == callback.decrypt(body, **query)
    fields[canonical] = str(NOW + 1)
    body, query = packet(fields, receiver)
    with pytest.raises(CallbackFormatError):
        callback.dispatch(body, **query)
    del fields[alternate], fields[canonical]
    body, query = packet(fields, receiver)
    with pytest.raises(CallbackFormatError):
        callback.dispatch(body, **query)


@pytest.mark.parametrize(
    "row", [r for r in ROWS if r.get("aliases")], ids=lambda r: r["id"]
)
def test_alternate_event_names(row):
    """Dispatch variant names to the documented event class and its handlers.

    Args:
        row: Documented callback with one or more aliases.
    """
    key = row["id"]
    endpoint = key.split(".")[0]
    callback, receiver = component(row["roles"][0], endpoint, MemoryTicketStore())
    seen = []
    model = getattr(models, row["model"])
    callback.on(model)(seen.append)
    for alias, old_name in row["aliases"].items():
        if old_name:
            assert getattr(models, old_name) is model
        fields = dict(BODIES[key])
        _, name, subtype = alias.split(".")
        fields["InfoType" if endpoint == "suite" else "Event"] = name
        fields["ChangeType"] = subtype
        body, query = packet(fields, receiver)
        callback.dispatch(body, **query)
        asyncio.run(callback.adispatch(body, **query))
        assert [type(item) for item in seen] == [model, model]
        seen.clear()


def test_permission_scope_and_unrelated_time_fields():
    """Keep cancellation component-specific and time aliases branch-specific."""
    callback, receiver = component("third-party", "suite", MemoryTicketStore())
    wrong_type = {
        **BODIES["suite.cancel_data_permission"],
        "AuthType": "data_zone_chat",
    }
    wrong_time = dict(BODIES["suite.auth_data_permission"])
    wrong_time["CreateTime"] = wrong_time.pop("TimeStamp")
    for fields in (wrong_type, wrong_time):
        body, query = packet(fields, receiver)
        with pytest.raises(CallbackFormatError):
            callback.dispatch(body, **query)
