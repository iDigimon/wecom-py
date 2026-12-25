"""静态检查 SDK 调用者看到的关键字、嵌套字段和返回值类型."""

# pyright: reportUnnecessaryTypeIgnoreComment=error

from typing_extensions import assert_type

from wecom_py.aio_api.message import MessageAPI as AsyncMessageAPI
from wecom_py.aio_api.webhook import WebhookAPI as AsyncWebhookAPI
from wecom_py.api.hr import HrAPI
from wecom_py.api.meeting import MeetingAPI
from wecom_py.api.message import MessageAPI
from wecom_py.api.pay_tool import PayToolAPI
from wecom_py.api.we_doc.smart_sheet import SmartSheetAPI
from wecom_py.api.webhook import WebhookAPI
from wecom_py.core.models import StatusResponse
from wecom_py.models.message import SendBody, SendResponse


def messages(api: MessageAPI, bot: WebhookAPI, body: SendBody) -> None:
    """检查直接传参和展开已有的请求对象.

    Args:
        api: 应用消息资源。
        bot: Webhook 资源。
        body: 已组装的应用消息。
    """
    assert_type(api.send(**body), SendResponse)
    result = api.send(
        to_user="member", agent_id=1, msg_type="text", text={"content": "Hello"}, safe=0
    )
    assert_type(result, SendResponse)
    notice = api.send(
        to_user="member",
        msg_type="miniprogram_notice",
        mini_program_notice={"appid": "app", "title": "会议提醒"},
    )
    assert_type(notice, SendResponse)
    api.send(
        agent_id=1,
        to_tag="10",
        msg_type="textcard",
        text_card={"title": "T", "description": "D", "url": "https://example.org"},
    )
    bot.send(key="example", msg_type="image", image={"base64": "AA==", "md5": "test"})
    api.send(to_user="member", msg_type="text", text={"content": "Hi"})  # pyright: ignore[reportCallIssue]
    api.send(agent_id=1, msg_type="text", to_usr="id")  # pyright: ignore[reportCallIssue]
    api.send(agent_id=1, msg_type="typo", to_user="id")  # pyright: ignore[reportArgumentType]
    api.send(agent_id=1, msg_type="text", text={"contnet": "Hi"})  # pyright: ignore[reportArgumentType]
    api.send(agent_id=1, msg_type="text", text={"content": 1})  # pyright: ignore[reportArgumentType]
    api.send(agent_id=1, msg_type="image", image={"media_id": "m"}, safe=2)  # pyright: ignore[reportArgumentType]
    bot.send(key="example", msg_type="image", image={"media_id": "m"})  # pyright: ignore[reportArgumentType]


async def async_messages(api: AsyncMessageAPI, bot: AsyncWebhookAPI) -> None:
    """检查异步方法等待后的结果与内容类型.

    Args:
        api: 异步消息资源。
        bot: 异步群机器人资源。
    """
    reply = await api.send(
        to_party="1", agent_id=1, msg_type="image", image={"media_id": "m"}
    )
    assert_type(reply, SendResponse)
    notice = await api.send(
        to_user="member",
        msg_type="miniprogram_notice",
        mini_program_notice={"appid": "app", "title": "会议提醒"},
    )
    assert_type(notice, SendResponse)
    status = await bot.send(
        key="example", msg_type="text", text={"content": "Hi", "mentioned_list": ["id"]}
    )
    assert_type(status, StatusResponse)
    await api.send(agent_id=1, msg_type="image", image={})  # pyright: ignore[reportArgumentType]
    await bot.send(key="k", msg_type="text", text={"content": False})  # pyright: ignore[reportArgumentType]


def resources(meeting: MeetingAPI, sheet: SmartSheetAPI, orders: PayToolAPI) -> None:
    """检查多层对象、列表成员及继承的字段.

    Args:
        meeting: 会议资源。
        sheet: 智能表格资源。
        orders: 收款订单资源。
    """
    meeting.create(
        admin_user_id="member",
        title="Review",
        settings={"enable_enter_mute": 0, "hosts": {"userid": ["member"]}},
    )
    meeting.create(
        admin_user_id="member",
        title="Review",
        settings={"hosts": {"userid": [1]}},  # pyright: ignore[reportArgumentType]
    )
    sheet.add_records(doc_id="d", sheet_id="s", records=[{"values": {"name": "A"}}])
    sheet.add_records(doc_id="d", sheet_id="s", records=[{"typo": 1}])  # pyright: ignore[reportArgumentType]
    orders.close_order(order_id="id", nonce_str="test", ts=1)
    orders.close_order(ts=1)  # pyright: ignore[reportCallIssue]


def staff(api: HrAPI) -> None:
    """检查显式列表参数与嵌套协议字段名.

    Args:
        api: 花名册资源。
    """
    api.get_staff_info(user_id="member", field_ids=[{"fieldid": 11004, "sub_idx": 0}])
    api.update_staff_info(
        user_id="member",
        update_items=[{"fieldid": 11020, "value_string": "example"}],
        insert_items=[
            {"group_type": 17, "item": [{"fieldid": 17002, "value_uint32": 1}]}
        ],
    )
    api.get_staff_info(user_id="member", field_ids=[{"field_id": 1}])  # pyright: ignore[reportArgumentType]
    api.update_staff_info(user_id="member", remove_items=[{"group_type": 1}])  # pyright: ignore[reportArgumentType]
