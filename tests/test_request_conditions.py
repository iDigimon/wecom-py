"""验证日程、菜单、卡片、文档、成员查询、微盘和高级接口订单的请求条件."""

import asyncio
import json
from operator import attrgetter

import httpx
import pytest

from wecom_py import (
    AsyncClient,
    AsyncProviderClient,
    AsyncThirdPartyClient,
    Client,
    ProviderClient,
    ThirdPartyClient,
)

ADD = "oa.schedule.add"
UPDATE = "oa.schedule.update"
MENU = "menu.create"
SEND = "message.send"
EDIT = "message.update_template_card"
DOCUMENT = "we_doc.document.create_doc"
MOBILE = "user.get_user_id"
ORDER = "advanced_api.create_order"
FILE_SETTING = "we_drive.file.set_file_permission"
SPACE_SETTING = "we_drive.space.set_space_permission"
TIMES = {"start_time": 0, "end_time": 60}
EVENT = {"schedule_id": "event", **TIMES}
CLICK = {"text": "Confirm", "key": "confirm"}
LINK = {"text": "Open", "type": 1, "url": "https://example.org/"}
CARD = {
    "card_type": "button_interaction",
    "task_id": "task_1-@",
    "main_title": {"title": "Review"},
    "button_list": [CLICK],
}
ITEM = {"name": "Check", "type": "click", "key": "check"}


def _case(method, body, valid, *, name, third_party=False):
    """为请求用例标记调用入口和身份.

    Args:
        method: 客户端上的方法路径。
        body: 业务字段，模板消息传入卡片内容。
        valid: 本例是否应成功。
        name: 用于单独定位测试的名称。
        third_party: 是否通过第三方授权企业调用。

    Returns:
        带有可读名称的测试用例。
    """
    return pytest.param(method, body, valid, third_party, id=name)


def _menu_cases():
    """覆盖菜单层级、动作和子菜单个数.

    Yields:
        创建菜单的正反例。
    """
    for count in (0, 1, 3, 4):
        items = [{**ITEM, "key": str(i)} for i in range(count)]
        yield _case(MENU, {"button": items}, 1 <= count <= 3, name=f"menu-{count}")
    for count in (0, 1, 5, 6):
        children = [{**ITEM, "key": str(i)} for i in range(count)]
        parent = {"name": "Parent", "sub_button": children}
        yield _case(
            MENU, {"button": [parent]}, 1 <= count <= 5, name=f"children-{count}"
        )
    for name, button, valid in [
        ("click", {"type": "click"}, False),
        ("blank-key", {"type": "click", "key": " "}, False),
        ("view", {"type": "view"}, False),
        ("blank-url", {"type": "view", "url": ""}, False),
        ("view-ok", {"type": "view", "url": "https://example.org/"}, True),
        ("scan", {"type": "scancode_push"}, False),
        ("app-id", {"type": "view_miniprogram", "pagepath": "home"}, False),
        ("app-path", {"type": "view_miniprogram", "appid": "app"}, False),
        (
            "app-ok",
            {"type": "view_miniprogram", "appid": "app", "pagepath": "home"},
            True,
        ),
        ("future", {"type": "future", "unknown": {"active": False}}, True),
    ]:
        child = {"name": "Child", **button}
        yield _case(MENU, {"button": [child]}, valid, name=f"menu-{name}")
        parent = {"name": "Parent", "sub_button": [ITEM, child]}
        yield _case(MENU, {"button": [parent]}, valid, name=f"submenu-{name}")
    for grandchildren in ([], [ITEM]):
        child = {**ITEM, "sub_button": grandchildren}
        parent = {"name": "Parent", "sub_button": [child]}
        yield _case(
            MENU,
            {"button": [parent]},
            not grandchildren,
            name=f"third-level-{len(grandchildren)}",
        )


def _selection_cases():
    """分别检查两类选择卡片的必填项和数量上限.

    Yields:
        仅改变一个条件的选择卡片。
    """
    for kind in ("vote_interaction", "multiple_interaction"):
        vote = kind == "vote_interaction"
        field = "checkbox" if vote else "select_list"
        option = {"id": "first", "text": "First"}
        if vote:
            option["is_checked"] = False
        question = {"question_key": "q", "option_list": [option]}
        card = {
            "card_type": kind,
            "main_title": {"title": "Vote"},
            "task_id": "choice",
            "submit_button": CLICK,
            field: question if vote else [question],
        }
        yield _case(SEND, card, True, name=f"{kind}-valid")
        for key in ("main_title", "task_id", "submit_button", field):
            partial = card.copy()
            del partial[key]
            yield _case(SEND, partial, False, name=f"{kind}-no-{key}")
        for name, missing in [
            ("title", {"main_title": {}}),
            ("blank", {"main_title": {"title": " "}}),
            ("task", {"task_id": "bad id"}),
            ("key", {"submit_button": {"text": "Vote"}}),
            ("text", {"submit_button": {"text": "", "key": "submit"}}),
        ]:
            yield _case(SEND, {**card, **missing}, False, name=f"{kind}-{name}")
        limit = 20 if vote else 10
        options = [{**option, "id": str(i)} for i in range(limit + 1)]
        for name, changes, valid in [
            ("empty", {"option_list": []}, False),
            ("duplicate", {"option_list": [option, option]}, False),
            ("blank-question", {"question_key": ""}, False),
            ("max", {"option_list": options[:-1]}, True),
            ("overflow", {"option_list": options}, False),
            (
                "unchecked-omitted",
                {"option_list": [{"id": "first", "text": "First"}]},
                not vote,
            ),
        ]:
            selection = {**question, **changes}
            changed = {**card, field: selection if vote else [selection]}
            yield _case(SEND, changed, valid, name=f"{kind}-{name}")
        if not vote:
            for count in (0, 3, 4):
                questions = [{**question, "question_key": str(i)} for i in range(count)]
                yield _case(
                    SEND,
                    {**card, field: questions},
                    count == 3,
                    name=f"selectors-{count}",
                )
            yield _case(
                SEND,
                {**card, field: [question, question]},
                False,
                name="duplicate-question",
            )
        update = {
            "agentid": 1,
            "response_code": "response",
            "template_card": {"card_type": kind, "replace_text": "Done"},
        }
        yield _case(EDIT, update, True, name=f"{kind}-edit")


def _order_cases():
    """检查会话及文件存档购买条件，续期可省略人数.

    Yields:
        服务商订单报文和预期结果。
    """
    for order_type in (0, 1, 2, 3):
        for kind, field in ((1, "chat_archive_api"), (2, "doc_archive_api")):
            order = {"advanced_api_type": kind, "order_type": order_type}
            details = {"edition": 3} if kind == 1 else {}
            for with_count in (False, True):
                purchase = {**details, "purchase_count": 1} if with_count else details
                valid = (with_count or order_type == 2) and (
                    kind == 1 or order_type != 3
                )
                yield _case(
                    ORDER,
                    {**order, field: purchase},
                    valid,
                    name=f"{field}-{order_type}-{with_count}",
                )
            if kind == 1:
                yield _case(
                    ORDER,
                    {**order, field: {"purchase_count": 1}},
                    False,
                    name=f"no-edition-{order_type}",
                )
    for name, details, valid in [
        ("default-new", {"edition": 2, "purchase_count": 1}, True),
        ("edition-invalid", {"edition": 1, "purchase_count": 1}, False),
        ("edition-bool", {"edition": True, "purchase_count": 1}, False),
        ("members-zero", {"edition": 2, "purchase_count": 0}, False),
        ("members-limit", {"edition": 3, "purchase_count": 1000000}, True),
        ("members-over", {"edition": 3, "purchase_count": 1000001}, False),
    ]:
        yield _case(
            ORDER,
            {"advanced_api_type": 1, "chat_archive_api": details},
            valid,
            name=name,
        )
    yield _case(
        ORDER,
        {
            "advanced_api_type": 1,
            "order_type": 3,
            "chat_archive_api": {"edition": 2, "purchase_count": 1},
        },
        False,
        name="upgrade-target",
    )


def _drive_cases():
    """逐一核对微盘文件审批范围和空间邀请链接默认权限.

    Yields:
        文件和空间权限设置的合法值、类型及边界反例。
    """
    for scope in (0, 1, 2, 3, 4, 5, 6, False, True, "5"):
        yield _case(
            FILE_SETTING,
            {"auth_scope": scope},
            type(scope) is int and 1 <= scope <= 5,
            name=f"drive-file-{scope!r}",
        )
    yield _case(FILE_SETTING, {"auth_scope": 4, "auth": 4}, True, name="drive-preview")
    yield _case(
        FILE_SETTING, {"auth_scope": 5, "auth": 5}, False, name="drive-invalid-auth"
    )
    for auth in (0, 1, 2, 3, 4, 5, 6, 200, 201, True, "200"):
        yield _case(
            SPACE_SETTING,
            {"share_url_no_approve_default_auth": auth},
            type(auth) is int and auth in (1, 2, 4, 5, 200),
            name=f"drive-space-{auth!r}",
        )
    yield _case(
        SPACE_SETTING,
        {
            "share_url_no_approve_default_auth": 5,
            "share_url_no_approve": False,
            "default_file_scope": 1,
            "future": {"value": 0},
        },
        True,
        name="drive-space-flags",
    )


def _cases():
    """每个反例只改动一个条件，正例覆盖分支边界和扩展字段.

    Yields:
        包含方法路径、请求体、预期是否成功的测试参数。
    """
    yield _case(ADD, {"schedule": TIMES}, True, name="create-epoch")
    for label, extra, valid in [
        ("missing", {}, False),
        ("blank", {"cal_id": ""}, False),
        ("bound", {"cal_id": "calendar"}, True),
        ("long", {"cal_id": "a" * 65}, False),
    ]:
        yield _case(
            ADD,
            {"schedule": {**TIMES, **extra}},
            valid,
            name=f"third-party-{label}",
            third_party=True,
        )
    yield _case(UPDATE, {"schedule": EVENT}, True, name="update-basic")
    for method, event in [(ADD, TIMES), (UPDATE, EVENT)]:
        for start in (0, 1):
            times = {**event, "start_time": start, "end_time": 0}
            yield _case(
                method,
                {"schedule": times},
                start == 0,
                name=f"{method}-end-zero-{start}",
            )
        for field in event:
            missing = event.copy()
            del missing[field]
            for label, changes in [
                ("missing", missing),
                ("null", {**event, field: None}),
                ("wrong-type", {**event, field: False}),
            ]:
                yield _case(
                    method,
                    {"schedule": changes},
                    False,
                    name=f"{method}-{field}-{label}",
                )
    for label, values, valid in [
        ("organizer", {"organizer": "member"}, True),
        ("empty-organizer", {"organizer": ""}, False),
        ("blank-id", {"schedule_id": " "}, False),
        ("negative-time", {"start_time": -1}, False),
        ("overflow", {"end_time": 2**32}, False),
    ]:
        yield _case(UPDATE, {"schedule": {**EVENT, **values}}, valid, name=label)
    for mode in (1, 2):
        yield _case(
            UPDATE, {"op_mode": mode, "schedule": EVENT}, False, name=f"no-time-{mode}"
        )
        yield _case(
            UPDATE,
            {"op_mode": mode, "op_start_time": 0, "schedule": EVENT},
            True,
            name=f"partial-{mode}",
        )
    repeat = {**EVENT, "reminders": {"is_repeat": 1, "repeat_type": 1}}
    for mode in (1, 2):
        yield _case(
            UPDATE,
            {"schedule": repeat, "op_mode": mode, "op_start_time": 0},
            mode == 2,
            name=f"repeat-{mode}",
        )
    for label, options, valid in [
        ("all", {"op_mode": 0, "skip_attendees": 0}, True),
        ("invalid-mode", {"op_mode": 3}, False),
        ("invalid-flag", {"skip_attendees": 2}, False),
        ("same-local-date", {"op_mode": 1, "op_start_time": 57599}, True),
        ("previous-local-date", {"op_mode": 2, "op_start_time": 57600}, False),
    ]:
        yield _case(UPDATE, {"schedule": EVENT, **options}, valid, name=label)
    for zone, valid in [(0, True), (8, False), (-13, False), (13, False)]:
        event = {**EVENT, "reminders": {"timezone": zone}}
        yield _case(
            UPDATE,
            {"schedule": event, "op_mode": 2, "op_start_time": 57600},
            valid,
            name=f"timezone-{zone}",
        )
    yield _case(
        UPDATE,
        {"schedule": {**EVENT, "start_time": 61}, "op_start_time": 0, "op_mode": 2},
        False,
        name="repeat-backward",
    )
    for idx, (location, valid) in enumerate(
        [
            ({}, True),
            ({"spaceid": "root"}, False),
            ({"spaceid": "root", "fatherid": " "}, False),
            ({"spaceid": "root", "fatherid": "root"}, True),
            ({"fatherid": "folder"}, True),
        ]
    ):
        yield _case(
            DOCUMENT,
            {"doc_name": "Example", "doc_type": 3, **location},
            valid,
            name=f"document-{idx}",
        )
    for idx, mobile in enumerate(
        (
            "",
            "1234",
            "12345",
            "1" * 32,
            "1" * 33,
            "中1",
            "中12",
            "中" * 10 + "12",
            "中" * 11,
        )
    ):
        yield _case(
            MOBILE,
            {"mobile": mobile},
            5 <= len(mobile.encode("utf-8")) <= 32,
            name=f"mobile-{idx}",
        )
    for target, valid in (("member", True), ("@all", False)):
        yield _case(
            SEND,
            {
                "touser": target,
                "msgtype": "miniprogram_notice",
                "miniprogram_notice": {"appid": "app", "title": "会议提醒"},
            },
            valid,
            name=f"notice-{target}",
        )
    yield from _menu_cases()
    yield from _selection_cases()
    yield from _order_cases()
    yield from _drive_cases()
    yield _case(
        SEND,
        {
            "card_type": "text_notice",
            "main_title": {"title": "Notice"},
            "card_action": {"type": 1, "url": "https://example.org/"},
        },
        True,
        name="notice",
    )
    for field in ("task_id", "main_title", "button_list"):
        missing = CARD.copy()
        del missing[field]
        yield _case(SEND, missing, False, name=f"missing-{field}")
    for count in (0, 1, 6, 7):
        buttons = [{**CLICK, "key": str(i)} for i in range(count)]
        yield _case(
            SEND,
            {**CARD, "button_list": buttons},
            1 <= count <= 6,
            name=f"buttons-{count}",
        )
    for label, values, valid in [
        ("empty-task", {"task_id": ""}, False),
        ("blank-title", {"main_title": {"title": " "}}, False),
        ("empty-text", {"button_list": [{**CLICK, "text": ""}]}, False),
        ("empty-key", {"button_list": [{**CLICK, "key": ""}]}, False),
        (
            "max-key",
            {"button_list": [{**CLICK, "key": "中" * 341 + "x", "type": 0}]},
            True,
        ),
        ("long-key", {"button_list": [{**CLICK, "key": "中" * 341 + "xx"}]}, False),
        ("long-task", {"task_id": "x" * 129}, False),
        ("bad-task", {"task_id": "a b"}, False),
        ("empty-title", {"main_title": {}}, False),
        ("missing-key", {"button_list": [{"text": "Confirm"}]}, False),
        ("duplicate-key", {"button_list": [CLICK, CLICK]}, False),
        ("missing-url", {"button_list": [{"text": "Open", "type": 1}]}, False),
        ("mixed-actions", {"button_list": [CLICK, LINK], "task_id": "x" * 128}, True),
    ]:
        yield _case(SEND, {**CARD, **values}, valid, name=label)


@pytest.mark.parametrize("asynchronous", [False, True], ids=["sync", "async"])
@pytest.mark.parametrize("raw", [False, True], ids=["resource", "request"])
@pytest.mark.parametrize(
    ("method", "body", "valid", "third_party"),
    list(_cases()),
)
def test_write_conditions(asynchronous, raw, method, body, valid, third_party):
    """非法输入不能触发取证，合法报文应完整发送且只发送一次.

    Args:
        asynchronous: 选择同步或异步传输。
        raw: 选择 request 或资源方法。
        method: 客户端上的方法路径。
        body: 业务字段，模板消息传入卡片内容。
        valid: 本例是否应成功。
        third_party: 是否通过第三方授权企业调用。
    """
    path = "/cgi-bin/" + {
        DOCUMENT: "wedoc/create_doc",
        MOBILE: "user/getuserid",
        FILE_SETTING: "wedrive/file_setting",
        SPACE_SETTING: "wedrive/space_setting",
    }.get(method, method.replace(".", "/"))
    params = {"agentid": 1} if method == MENU else {}
    fields = payload = body
    query = {**params, "access_token": "corp"}
    if method == SEND and body.get("msgtype") == "miniprogram_notice":
        fields = {
            "to_user": body["touser"],
            "msg_type": "miniprogram_notice",
            "mini_program_notice": body["miniprogram_notice"],
        }
    elif method == SEND:
        card = {**body, "future": {"user_id": False, "count": 0}}
        fields = {
            "agent_id": 1,
            "to_user": "member",
            "msg_type": "template_card",
            "template_card": card,
        }
        payload = {
            "agentid": 1,
            "touser": "member",
            "msgtype": "template_card",
            "template_card": card,
        }
    elif method == MENU:
        fields = {"agent_id": 1, **body}
    elif method == EDIT:
        fields = {**body, "agent_id": 1}
        del fields["agentid"]
    elif method == DOCUMENT:
        fields = {
            {"spaceid": "space_id", "fatherid": "father_id"}.get(k, k): v
            for k, v in body.items()
        }
    elif method == ORDER:
        fields = {"custom_corp_id": "customer", "buyer_user_id": "buyer", **body}
        payload = {"custom_corpid": "customer", "buyer_userid": "buyer", **body}
        query = {"provider_access_token": "provider"}
    elif method == FILE_SETTING:
        fields = {"file_id": "file", **body}
        payload = {"fileid": "file", **body}
    elif method == SPACE_SETTING:
        fields = {"space_id": "space", **body}
        payload = {"spaceid": "space", **body}
    tokens = (
        {
            "/cgi-bin/service/get_suite_token": {"suite_access_token": "suite"},
            "/cgi-bin/service/get_corp_token": {"access_token": "corp"},
        }
        if third_party
        else {"/cgi-bin/gettoken": {"access_token": "corp"}}
    )
    if method == ORDER:
        tokens = {"/cgi-bin/service/get_provider_token": query}
    seen = []

    def respond(http_request):
        """检查令牌路径及协议报文.

        Args:
            http_request: 收到的模拟请求。

        Returns:
            企业微信令牌或业务成功响应。
        """
        seen.append(http_request.url.path)
        assert http_request.url.host == "qyapi.weixin.qq.com"
        if http_request.url.path in tokens:
            return httpx.Response(
                200, json={**tokens[http_request.url.path], "expires_in": 7200}
            )
        assert http_request.method == "POST" and http_request.url.path == path
        assert http_request.url.params == httpx.QueryParams(query)
        assert json.dumps(
            json.loads(http_request.content), sort_keys=True
        ) == json.dumps(payload, sort_keys=True)
        return httpx.Response(200, json={"errcode": 0})

    async def exercise():
        """调用测试客户端并核对拒绝或成功结果."""
        transport = httpx.MockTransport(respond)
        with httpx.Client(transport=transport, trust_env=False) as sync:
            async with httpx.AsyncClient(transport=transport, trust_env=False) as aio:
                pool = aio if asynchronous else sync
                if third_party:
                    suite_type = (
                        AsyncThirdPartyClient if asynchronous else ThirdPartyClient
                    )
                    owner = suite_type(
                        suite_id="suite",
                        suite_secret="secret",
                        suite_ticket="ticket",
                        http_client=pool,
                    )
                    client = owner.for_corp(auth_corp_id="corp", permanent_code="code")
                elif method == ORDER:
                    provider = AsyncProviderClient if asynchronous else ProviderClient
                    client = owner = provider(
                        corp_id="provider",
                        provider_secret="secret",
                        http_client=pool,
                    )
                else:
                    cls = AsyncClient if asynchronous else Client
                    client = owner = cls(
                        corp_id="corp", secret="secret", http_client=pool
                    )

                async def invoke():
                    """通过待测路径发起一次调用."""
                    if raw:
                        result = client.request(
                            "POST", path, params=params, json=payload
                        )
                    else:
                        result = attrgetter(method)(client)(**fields)
                    if asynchronous:
                        result = await result
                    assert (result["errcode"] if raw else result.err_code) == 0

                if valid:
                    await invoke()
                    assert seen == [*tokens, path]
                else:
                    with pytest.raises(ValueError):
                        await invoke()
                    assert not seen
                if asynchronous:
                    await owner.aclose()
                else:
                    owner.close()

    asyncio.run(exercise())
