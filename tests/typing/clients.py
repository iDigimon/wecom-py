"""检查公开客户端的静态权限、派生类型与重载."""

# pyright: reportUnnecessaryTypeIgnoreComment=error

import httpx
from typing_extensions import assert_type

from wecom_py import (
    AsyncBotClient,
    AsyncClient,
    AsyncCustomizedClient,
    AsyncHardwareClient,
    AsyncProviderClient,
    AsyncThirdPartyClient,
    BotClient,
    Client,
    CustomizedClient,
    HardwareClient,
    ProviderClient,
    ThirdPartyClient,
)
from wecom_py.models.corp import GetJoinQrCodeResponse
from wecom_py.models.department import SimpleListResponse
from wecom_py.models.external_contact.product import GetProductAlbumListResponse
from wecom_py.models.media import MediaDownload
from wecom_py.models.service.agent import GetAppQrCodeResponse
from wecom_py.models.user import (
    AuthorizedListIdResponse,
    ContactListIdResponse,
    GetResponse,
)


def applications(
    app: Client, custom: CustomizedClient, suite: ThirdPartyClient
) -> None:
    """检查应用、通讯录和授权企业各自的资源.

    Args:
        app: 自建应用。
        custom: 代开发应用。
        suite: 未绑定企业的套件。
    """
    assert_type(app.user.get(user_id="member"), GetResponse)
    assert_type(
        app.external_contact.product.get_product_album_list(limit=10),
        GetProductAlbumListResponse,
    )
    app.unknown_resource.get()  # pyright: ignore[reportAttributeAccessIssue]
    app.user.unknown_method()  # pyright: ignore[reportAttributeAccessIssue]
    app.external_contact.customer_acquisition.get_permit()  # pyright: ignore[reportAttributeAccessIssue]
    assert_type(app.media.get(media_id="sample", with_metadata=True), MediaDownload)
    assert_type(app.media.get(media_id="sample"), bytes)
    app.media.upload_attachment(media_type="video", attachment_type=1, media=b"data")
    app.media.upload_attachment(media_type="video", attachment_type=2, media=b"data")  # pyright: ignore[reportCallIssue, reportArgumentType]
    app.user.list_id()  # pyright: ignore[reportAttributeAccessIssue]
    app.aclose()  # pyright: ignore[reportAttributeAccessIssue]
    app.user.get(userid="old")  # pyright: ignore[reportCallIssue]
    app.message.send(to_user="m", agent_id=1, msg_type="text", text={"content": 123})  # pyright: ignore[reportArgumentType]
    sync = Client.for_contact_sync(corp_id="corp", secret="directory")
    assert_type(sync.user.list_id(), ContactListIdResponse)
    assert_type(sync.department.simple_list(), SimpleListResponse)
    assert_type(sync.corp.get_join_qr_code(size_type=2), GetJoinQrCodeResponse)
    app.corp.get_join_qr_code()  # pyright: ignore[reportAttributeAccessIssue]
    custom.agent.get_admin_list()
    custom.agent.get_permissions()
    app.agent.get_admin_list()  # pyright: ignore[reportAttributeAccessIssue]
    app.agent.get_permissions()  # pyright: ignore[reportAttributeAccessIssue]
    app.external_contact.customer_acquisition.get_comp_auth_info()  # pyright: ignore[reportAttributeAccessIssue]
    custom.external_contact.customer_acquisition.create_once_key(link_id="link")  # pyright: ignore[reportAttributeAccessIssue]
    app.corp_group.corp.remove_corp(chain_id="chain", corp_id="other")
    custom.corp_group.corp.get_chain_list()
    custom.corp_group.corp.list_app_share_info(agent_id=1)  # pyright: ignore[reportAttributeAccessIssue]
    sync.contact_rule.create(rules=[{"rule_type": 1, "range": {"partyid": [2]}}])
    sync.tag.list()
    sync.department.create(name="team", parent_id=1)
    sync.contact_sync.sync_user(media_id="media")
    app.department.create(name="team", parent_id=1)  # pyright: ignore[reportAttributeAccessIssue]
    custom.contact_sync.sync_user(media_id="media")  # pyright: ignore[reportAttributeAccessIssue]
    sync.contact_rule.list()
    sync.contact_rule.update(
        rules=[{"rule_id": 2, "rule_type": 1, "range": {"partyid": [2]}}]
    )
    sync.contact_rule.delete(rule_ids=[2])
    app.contact_rule.list()  # pyright: ignore[reportAttributeAccessIssue]
    own = app.for_downstream(corp_id="target", agent_id=1)
    own.hr.get_fields()
    own.agent.set(agent_id=1)
    own.corp_group.corp.get_chain_list()  # pyright: ignore[reportAttributeAccessIssue]
    linked = custom.for_downstream(corp_id="target", agent_id=1)
    linked.hr.get_fields()  # pyright: ignore[reportAttributeAccessIssue]
    linked.agent.set(agent_id=1)  # pyright: ignore[reportAttributeAccessIssue]
    linked.corp_group.get_corp_shared_chain_list()  # pyright: ignore[reportAttributeAccessIssue]
    qr = suite.service.agent.get_app_qr_code
    assert_type(qr(), bytes)
    assert_type(qr(result_type=1, app_id=1), bytes)
    assert_type(qr(result_type=2), GetAppQrCodeResponse)
    app.oa.schedule.add(schedule={"start_time": 1, "end_time": 2})
    app.oa.schedule.update(
        schedule={"schedule_id": "demo", "start_time": 1, "end_time": 2}
    )
    app.oa.schedule.add(schedule={})  # pyright: ignore[reportArgumentType]
    app.oa.schedule.update(schedule={"start_time": 1, "end_time": 2})  # pyright: ignore[reportArgumentType]
    qr(result_type=3)  # pyright: ignore[reportCallIssue, reportArgumentType]
    custom.hr.get_fields()  # pyright: ignore[reportAttributeAccessIssue]
    suite.user.list_id()  # pyright: ignore[reportAttributeAccessIssue]
    corp = suite.for_corp(auth_corp_id="corp", permanent_code="grant")
    assert_type(corp.user.list_id(), AuthorizedListIdResponse)
    corp.agent.get_admin_list()
    corp.agent.get_permissions()
    corp.corp_group.corp.list_app_share_info(agent_id=1)
    corp.external_contact.customer_acquisition.get_comp_auth_info()
    corp.external_contact.customer_acquisition.create_once_key(link_id="link")
    suite.agent.get_permissions()  # pyright: ignore[reportAttributeAccessIssue]
    suite.service.agent.get_admin_list(auth_corp_id="corp", agent_id=1)
    linked.mini_program.transfer_session(user_id="m", session_key="value")
    linked.for_downstream(corp_id="other", agent_id=2)  # pyright: ignore[reportAttributeAccessIssue]
    Client(http_client=httpx.AsyncClient())  # pyright: ignore[reportArgumentType]


def service(provider: ProviderClient, bot: BotClient, hardware: HardwareClient) -> None:
    """检查服务商、机器人和设备入口.

    Args:
        provider: 服务商。
        bot: 智能机器人。
        hardware: 设备型号。
    """
    assert_type(provider.get_provider_access_token(), str)
    bot.ai_bot.get_compat_sync()
    bot.user.get(user_id="m")  # pyright: ignore[reportAttributeAccessIssue]
    provider.ai_bot.get_token()  # pyright: ignore[reportAttributeAccessIssue]
    hardware.open_hw.device.get_device_token()  # pyright: ignore[reportAttributeAccessIssue]
    hardware.for_device(
        device_sn="device", device_secret="secret"
    ).open_hw.device.get_device_token()


async def asynchronous(
    app: AsyncClient,
    custom: AsyncCustomizedClient,
    suite: AsyncThirdPartyClient,
    provider: AsyncProviderClient,
    bot: AsyncBotClient,
    hardware: AsyncHardwareClient,
) -> None:
    """检查本地派生和异步资源等待后的类型.

    Args:
        app: 自建应用。
        custom: 代开发应用。
        suite: 第三方套件。
        provider: 服务商。
        bot: 智能机器人。
        hardware: 硬件型号。
    """
    assert_type(await app.user.get(user_id="member"), GetResponse)
    assert_type(
        await app.external_contact.product.get_product_album_list(limit=10),
        GetProductAlbumListResponse,
    )
    await app.unknown_resource.get()  # pyright: ignore[reportAttributeAccessIssue]
    await app.user.unknown_method()  # pyright: ignore[reportAttributeAccessIssue]
    await app.external_contact.customer_acquisition.get_permit()  # pyright: ignore[reportAttributeAccessIssue]
    assert_type(
        await app.media.get(media_id="sample", with_metadata=True), MediaDownload
    )
    assert_type(await app.media.get(media_id="sample"), bytes)
    assert_type(await provider.get_provider_access_token(), str)
    await bot.ai_bot.get_compat_sync()
    app.close()  # pyright: ignore[reportAttributeAccessIssue]
    custom.hr.get_fields()  # pyright: ignore[reportAttributeAccessIssue]
    suite.user.get(user_id="m")  # pyright: ignore[reportAttributeAccessIssue]
    corp = suite.for_corp(auth_corp_id="corp", permanent_code="grant")
    assert_type(await corp.user.list_id(), AuthorizedListIdResponse)
    await corp.agent.get_admin_list()
    await corp.agent.get_permissions()
    await corp.corp_group.corp.list_app_share_info(agent_id=1)
    await corp.external_contact.customer_acquisition.get_comp_auth_info()
    await corp.external_contact.customer_acquisition.create_once_key(link_id="link")
    await suite.agent.get_permissions()  # pyright: ignore[reportAttributeAccessIssue]
    await suite.service.agent.get_admin_list(auth_corp_id="corp", agent_id=1)
    sync = AsyncClient.for_contact_sync(corp_id="corp", secret="directory")
    assert_type(await sync.user.list_id(), ContactListIdResponse)
    assert_type(await sync.department.simple_list(), SimpleListResponse)
    assert_type(await sync.corp.get_join_qr_code(size_type=2), GetJoinQrCodeResponse)
    await app.corp.get_join_qr_code()  # pyright: ignore[reportAttributeAccessIssue]
    await custom.agent.get_admin_list()
    await custom.agent.get_permissions()
    await app.agent.get_admin_list()  # pyright: ignore[reportAttributeAccessIssue]
    await app.agent.get_permissions()  # pyright: ignore[reportAttributeAccessIssue]
    await app.external_contact.customer_acquisition.get_comp_auth_info()  # pyright: ignore[reportAttributeAccessIssue]
    await custom.external_contact.customer_acquisition.create_once_key(link_id="link")  # pyright: ignore[reportAttributeAccessIssue]
    await app.corp_group.corp.remove_corp(chain_id="chain", corp_id="other")
    await custom.corp_group.corp.get_chain_list()
    await custom.corp_group.corp.list_app_share_info(agent_id=1)  # pyright: ignore[reportAttributeAccessIssue]
    await sync.contact_rule.create(rules=[{"rule_type": 1, "range": {"partyid": [2]}}])
    await sync.tag.list()
    await sync.department.create(name="team", parent_id=1)
    await sync.contact_sync.sync_user(media_id="media")
    await app.department.create(name="team", parent_id=1)  # pyright: ignore[reportAttributeAccessIssue]
    await custom.contact_sync.sync_user(media_id="media")  # pyright: ignore[reportAttributeAccessIssue]
    await sync.contact_rule.list()
    await sync.contact_rule.update(
        rules=[{"rule_id": 2, "rule_type": 1, "range": {"partyid": [2]}}]
    )
    await sync.contact_rule.delete(rule_ids=[2])
    await app.contact_rule.list()  # pyright: ignore[reportAttributeAccessIssue]
    own = app.for_downstream(corp_id="target", agent_id=1)
    await own.hr.get_fields()
    await own.agent.set(agent_id=1)
    await own.corp_group.corp.get_chain_list()  # pyright: ignore[reportAttributeAccessIssue]
    linked = custom.for_downstream(corp_id="target", agent_id=1)
    await linked.hr.get_fields()  # pyright: ignore[reportAttributeAccessIssue]
    await linked.agent.set(agent_id=1)  # pyright: ignore[reportAttributeAccessIssue]
    await linked.corp_group.get_corp_shared_chain_list()  # pyright: ignore[reportAttributeAccessIssue]
    qr = suite.service.agent.get_app_qr_code
    assert_type(await qr(), bytes)
    assert_type(await qr(result_type=1, app_id=1), bytes)
    assert_type(await qr(result_type=2), GetAppQrCodeResponse)
    await app.oa.schedule.add(schedule={"start_time": 1, "end_time": 2})
    await app.oa.schedule.update(
        schedule={"schedule_id": "demo", "start_time": 1, "end_time": 2}
    )
    await app.oa.schedule.add(schedule={})  # pyright: ignore[reportArgumentType]
    await app.oa.schedule.update(schedule={"start_time": 1, "end_time": 2})  # pyright: ignore[reportArgumentType]
    await qr(result_type=3)  # pyright: ignore[reportCallIssue, reportArgumentType]
    device = hardware.for_device(device_sn="sn", device_secret="secret")
    await device.open_hw.device.get_device_token()
    AsyncClient(http_client=httpx.Client())  # pyright: ignore[reportArgumentType]
