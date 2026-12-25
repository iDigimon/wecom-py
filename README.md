# wecom-py

[![CI][ci-image]][ci-url]
[![Codecov][cov-image]][cov-url]
[![PyPI version](https://badge.fury.io/py/wecom-py.svg)](https://badge.fury.io/py/wecom-py)
[![Download count](https://img.shields.io/pypi/dm/wecom-py)](https://img.shields.io/pypi/dm/wecom-py)
[![Supported Python versions](https://img.shields.io/pypi/pyversions/wecom-py.svg)](https://pypi.org/project/wecom-py/)

[ci-image]: https://github.com/iDigimon/wecom-py/actions/workflows/ci.yml/badge.svg
[ci-url]: https://github.com/iDigimon/wecom-py/actions/workflows/ci.yml
[cov-image]: https://codecov.io/gh/iDigimon/wecom-py/branch/main/graph/badge.svg
[cov-url]: https://codecov.io/gh/iDigimon/wecom-py

用 Python 调用企业微信服务端接口、接收回调并发送被动回复。选择客户端身份后，直接从实例调用该身份可用的方法。同步和异步调用使用相同的业务参数和响应模型。需要 Python 3.9 或更高版本。

[完整接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md) ·
[从 1.x 升级](https://github.com/iDigimon/wecom-py/blob/main/MIGRATION.md) ·
[通讯录](https://github.com/iDigimon/wecom-py/blob/main/API.md#user) ·
[应用消息](https://github.com/iDigimon/wecom-py/blob/main/API.md#message) ·
[接收回调](https://github.com/iDigimon/wecom-py/blob/main/API.md#callback) ·
[群机器人](https://github.com/iDigimon/wecom-py/blob/main/API.md#webhook) ·
[客户联系](https://github.com/iDigimon/wecom-py/blob/main/API.md#external_contact) ·
[文档](https://github.com/iDigimon/wecom-py/blob/main/API.md#we_doc) ·
[会议](https://github.com/iDigimon/wecom-py/blob/main/API.md#meeting)

## 安装

本文示例适用于 **wecom-py 2.0.0**。使用 pip 从 [PyPI](https://pypi.org/project/wecom-py/) 安装。

```sh
python -m pip install wecom-py==2.0.0
```

如果使用 uv 管理项目依赖，在你的项目目录执行以下命令。

```sh
uv add wecom-py==2.0.0
```

安装时使用包名 `wecom-py`，导入时使用 `wecom_py`。下面的命令可以确认当前 Python 环境实际加载的版本。

```sh
python -c "import wecom_py; print(wecom_py.__version__)"
```

## 读取通讯录成员

使用自建应用时，在运行环境中设置以下变量。请确认目标成员在应用可见范围内。

| 环境变量 | 含义 | 对应参数 |
| --- | --- | --- |
| `CORPID` | 企业 ID | `Client` 的 `corp_id` |
| `APP_SECRET` | 自建应用的 Secret | `Client` 的 `secret` |
| `USER_ID` | 要查询的成员 UserID | `client.user.get` 的 `user_id` |

### 同步调用

```python
import os

from wecom_py import Client

with Client(corp_id=os.environ["CORPID"], secret=os.environ["APP_SECRET"]) as client:
    member = client.user.get(user_id=os.environ["USER_ID"])
```

客户端会自动获取并缓存访问令牌。可通过 `member.user_id` 读取成员标识。若需要企业微信返回的原始字段名，可调用 `member.model_dump(by_alias=True, exclude_unset=True)`。

### 异步调用

用 `AsyncClient` 和 `async with` 管理异步连接，调用相同的资源方法时加 `await`。

```python
import asyncio
import os

from wecom_py import AsyncClient
from wecom_py.models.user import GetResponse


async def read_member() -> GetResponse:
    """读取指定成员的通讯录资料.

    Returns:
        当前应用可见的成员字段。
    """
    async with AsyncClient(
        corp_id=os.environ["CORPID"], secret=os.environ["APP_SECRET"]
    ) as client:
        return await client.user.get(user_id=os.environ["USER_ID"])


member = asyncio.run(read_member())
```

在已有事件循环的异步函数中，直接使用 `member = await read_member()`。

## 按业务选择资源

在[接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md)中按业务、中文接口名或 HTTP 路径查找方法。“可用身份”列说明可从哪个客户端调用，实际权限还取决于企业授权和应用可见范围。

用 `dir(client)` 查看当前身份的资源，用 `dir(client.user)` 查看成员接口。这两步都不会发起请求。首次访问 `client.user.get` 时才加载成员接口并绑定该方法，同一客户端后续访问会复用它。

| 业务 | 调用示例 |
| --- | --- |
| [成员 ID 列表](https://github.com/iDigimon/wecom-py/blob/main/API.md#user) | `directory.user.list_id(limit=100)`，使用通讯录同步或第三方授权企业身份 |
| [商品图册](https://github.com/iDigimon/wecom-py/blob/main/API.md#external_contact) | `client.external_contact.product.get_product_album_list()` |
| [审批详情](https://github.com/iDigimon/wecom-py/blob/main/API.md#oa) | `client.oa.approval.get_approval_detail(sp_no=sp_no)` |
| [微盘文件](https://github.com/iDigimon/wecom-py/blob/main/API.md#we_drive) | `client.we_drive.file.get_file_info(file_id=file_id)` |

例如，查询[客户联系](https://github.com/iDigimon/wecom-py/blob/main/API.md#external_contact)中的商品图册和获客额度，可以复用同一个客户端。

```python
import os

from wecom_py import Client

with Client(corp_id=os.environ["CORPID"], secret=os.environ["APP_SECRET"]) as client:
    page = client.external_contact.product.get_product_album_list(limit=20)
    quota = client.external_contact.customer_acquisition.get_quota()
```

`page.product_list` 是当前页的商品列表。若 `page.next_cursor` 非空，下次查询时将它传给 `cursor`。通过 `quota.balance` 读取剩余获客额度。

用 `help(client.external_contact.product.get_product_album_list)` 查看必填字段、条件限制和返回类型。顶层参数按方法签名填写，例如 `user_id` 会转换为协议字段 `userid`。嵌套字典按对应模型的字段填写，未建模的扩展字段保留协议拼写。

## 下载临时素材

将临时素材标识放入环境变量 `MEDIA_ID`。以下示例请求前 1024 个字节，同时读取响应状态和范围，便于判断服务器实际返回的内容。

```python
import os

from wecom_py import Client

with Client(corp_id=os.environ["CORPID"], secret=os.environ["APP_SECRET"]) as client:
    download = client.media.get(
        media_id=os.environ["MEDIA_ID"], byte_range="bytes=0-1023", with_metadata=True
    )
    content = download.content
    content_range = download.headers.get("Content-Range")
```

`download.status_code` 为 `206` 时，按 `Content-Range` 确认分段位置。省略 `byte_range` 可请求完整文件。省略 `with_metadata` 时，方法直接返回 `bytes`。上传时使用 `client.media.upload(media_type="file", media=...)`，可传字节、二进制文件对象或含文件名的元组，从返回值读取 `media_id`。

## 发送应用消息

以下示例会向 `USER_ID` 指定的成员发送一条文本消息。另需设置 `AGENT_ID`（应用的数字 ID）和 `MESSAGE_TEXT`（消息正文）。发送前请确认接收人和内容。

```python
import os

from wecom_py import Client

with Client(corp_id=os.environ["CORPID"], secret=os.environ["APP_SECRET"]) as client:
    result = client.message.send(
        agent_id=int(os.environ["AGENT_ID"]),
        to_user=os.environ["USER_ID"],
        msg_type="text",
        text={"content": os.environ["MESSAGE_TEXT"]},
    )
```

`to_user`、`to_party` 和 `to_tag` 至少传一个。`msg_type` 决定内容字段，例如文本消息传 `text={"content": "你好"}`，图片消息传 `image={"media_id": media_id}`。先组装字典再调用 `send(**body)` 时，可将 `body` 标注为 `wecom_py.models.message.SendBody`，方便编辑器补全字段和检查类型。

向全员发送时传 `to_user="@all"`，此时会忽略 `to_party` 和 `to_tag`。小程序通知不支持全员发送，须指定接收对象，并在 `mini_program_notice` 中提供关联的 `appid` 和标题。

发送后可查看 `result.msg_id`。向多人发送时，检查 `result.invalid_user`、`result.invalid_party`、`result.invalid_tag` 和 `result.unlicensed_user`，识别无效或缺少许可的接收方。只处理失败的接收方，避免重复发送。请求成功也不代表对方已读。

## 选择调用身份

以下客户端都从 `wecom_py` 导入。选择身份后，按[接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md#凭据与身份)中的方法路径调用。

| 调用场景 | 同步客户端 | 异步客户端 | 初始化参数 |
| --- | --- | --- | --- |
| 企业自建应用 | `Client` | `AsyncClient` | `corp_id`、`secret` |
| 代开发应用 | `CustomizedClient` | `AsyncCustomizedClient` | `corp_id`、`permanent_code` |
| 第三方应用套件 | `ThirdPartyClient` | `AsyncThirdPartyClient` | `suite_id`、`suite_secret`，再从 `suite_ticket` 和 `ticket_store` 中选一项 |
| 服务商 | `ProviderClient` | `AsyncProviderClient` | `corp_id`、`provider_secret`。签名订单另需 `pay_key` |
| 智能机器人 | `BotClient` | `AsyncBotClient` | `bot_id`、`secret` |
| 智能硬件型号 | `HardwareClient` | `AsyncHardwareClient` | `model_id`、`model_secret`，再从 `model_ticket` 和 `ticket_store` 中选一项 |

### 通讯录同步和授权企业

使用通讯录同步专用的 Secret 创建客户端，可用 `directory.department.simple_list()` 查询部门 ID，用 `directory.tag.list()` 获取标签列表，也可通过 `directory.contact_rule` 创建、读取、修改和删除通讯录规则。读取成员详情请改用有可见范围的自建应用。

获取入企二维码需要通讯录管理权限。用通讯录同步助手调用 `directory.corp.get_join_qr_code()`，从返回对象的 `join_qr_code` 属性读取链接。

对部门执行写入或使用 `directory.contact_sync` 批量导入前，请在管理后台为通讯录同步助手开启编辑权限。管理标签时还需满足标签归属和可见范围要求。

以下示例读取第一页，同一成员属于多个部门时会出现多条记录。

```python
import os

from wecom_py import Client

with Client.for_contact_sync(
    corp_id=os.environ["CORPID"], secret=os.environ["CONTACT_SYNC_SECRET"]
) as directory:
    page = directory.user.list_id(limit=100)
    relations = [(item.user_id, item.department) for item in page.dept_user]
```

第三方应用使用企业的永久授权码创建派生客户端。获取同一列表需要通讯录编辑授权，返回的成员标识为 `open_user_id`。

```python
import os

from wecom_py import ThirdPartyClient

with ThirdPartyClient(
    suite_id=os.environ["SUITE_ID"],
    suite_secret=os.environ["SUITE_SECRET"],
    suite_ticket=os.environ["SUITE_TICKET"],
) as suite:
    corp = suite.for_corp(
        auth_corp_id=os.environ["AUTH_CORP_ID"],
        permanent_code=os.environ["PERMANENT_CODE"],
    )
    page = corp.user.list_id(limit=100)
    relations = [(item.open_user_id, item.department) for item in page.dept_user]
```

两种身份都可以用 `page.next_cursor` 作为下一次 `list_id(cursor=..., limit=100)` 的游标，游标为空时结束。异步调用使用 `AsyncClient.for_contact_sync(...)` 或 `AsyncThirdPartyClient`。`for_corp(...)` 只绑定身份，实际请求用 `await corp.user.list_id(...)`。

### 其他身份与特殊凭据

在上游客户端关闭前使用派生客户端。绑定硬件设备或下游企业时，异步客户端也直接调用相应的派生方法。

- **智能硬件设备**通过型号客户端的 `hardware.for_device(device_sn=..., device_secret=...)` 绑定。
- **下游企业**通过自建或代开发应用的 `client.for_downstream(corp_id=..., agent_id=..., business_type=1)` 绑定。`business_type=1` 表示上下游，默认值 `0` 表示企业或局校互联。下游应用独立取证，仍受上游应用类型限制。例如，从代开发客户端派生的下游不能调用 `agent.set` 或 `hr.get_fields`。请在有权限的上游客户端查询上下游列表或移除下游企业。
- **群机器人 Webhook** 可使用无应用配置的 `Client()`。调用 `client.webhook.send(...)` 时传入群机器人地址中的 `key`、`msg_type` 和对应消息内容。
- **智能机器人主动回复**使用 `bot.ai_bot.reply(response_code=code, msg_type="markdown", markdown={"content": "已收到"})`。`code` 为本次回复的响应码，无需额外传访问令牌。

### 访问令牌

客户端自动获取并缓存访问令牌。在同一进程中，需要多个客户端合并相同身份和凭据的并发取证时，从 `wecom_py` 导入 `TokenManager`，将同一个 `TokenManager()` 实例传给各客户端的 `token_manager` 参数。一次取证失败时，当次等待者都会收到错误。后续调用可以重新取证。

有外部存储时，用 `TokenManager(token_store=store)` 绑定对应存储。只需共享存储时，也可直接将 `token_store=store` 传给客户端。同一个客户端不能同时传入 `token_store` 和 `token_manager`。

如需直接读取令牌，自建应用可用 `client.get_access_token()` 或 `await async_client.get_access_token()`。第三方应用获取套件令牌用 `get_suite_access_token()`，服务商获取服务商令牌用 `get_provider_access_token()`。请勿打印令牌。

## 接收企业微信回调

在企业微信后台设置接收地址、Token 和 EncodingAESKey。由你的 Web 服务接收 HTTP 请求，SDK 负责校验签名和接收方、解密消息、分发事件及加密回复。应用消息和套件指令使用 XML，硬件型号票据使用 JSON。

建议在仍获得安全更新的 Python 版本上部署回调服务。Python 3.9.0 和 3.9.1 需要旧版 `cryptography` 才能安装。

### 创建回调组件

只接收回调的服务可以独立创建组件。使用已有客户端时，可调用 `client.callback(token=..., encoding_aes_key=...)` 复用企业 ID。回调 Token 与调用 API 的访问令牌分别配置。

```python
import os

from wecom_py.callback import Callback
from wecom_py.callback.models import TextMessage
from wecom_py.callback.replies import TextReply

callback = Callback.for_corp(
    corp_id=os.environ["CORPID"],
    token=os.environ["CALLBACK_TOKEN"],
    encoding_aes_key=os.environ["CALLBACK_AES_KEY"],
)


@callback.on(TextMessage)
def receive_text(message: TextMessage) -> TextReply:
    """返回文本消息的接收回执.

    Args:
        message: 通过验签的文本消息。

    Returns:
        发送给该成员的被动回复。
    """
    return TextReply(content="已收到你的消息。")
```

在服务启动时注册处理函数。每次投递只调用最具体的匹配函数。从 `wecom_py.callback.models` 导入 `Event` 或 `SuiteEvent`，可分别接收未单独注册的已建模应用事件或套件指令。用 `UnknownEvent` 接收能通过基础校验的未知分支，用 `Incoming` 兜底。票据由 SDK 处理。未知字段保留在 `model_extra`，原始明文可从 `raw` 读取。各分支允许的回复类型见[回调与被动回复索引](https://github.com/iDigimon/wecom-py/blob/main/API.md#callback)。

### 校验地址与分发请求

请在框架层拒绝重复的同名参数，将已做过一次 URL 解码的参数按原字符串传入。应用回调地址验证需在 1 秒内将返回的字节直接写回，避免附加引号、换行或 BOM。应用消息 POST 需在 5 秒内应答。传入原始请求体字节，单个请求上限为 2 MiB。以下函数沿用前面的 `callback`。

```python
from wecom_py.callback import CallbackResponse


def verify(query: dict[str, str]) -> bytes:
    """验证企业微信回调地址.

    Args:
        query: GET 查询参数。

    Returns:
        验证串明文。
    """
    return callback.verify_url(
        msg_signature=query["msg_signature"],
        timestamp=query["timestamp"],
        nonce=query["nonce"],
        echostr=query["echostr"],
    )


def receive(query: dict[str, str], body: bytes) -> CallbackResponse:
    """接收一次回调.

    Args:
        query: POST 查询参数。
        body: 原始请求体。

    Returns:
        应写回的 HTTP 响应信息。
    """
    return callback.dispatch(
        body,
        msg_signature=query["msg_signature"],
        timestamp=query["timestamp"],
        nonce=query["nonce"],
    )


async def receive_async(query: dict[str, str], body: bytes) -> CallbackResponse:
    """异步接收一次回调.

    Args:
        query: POST 查询参数。
        body: 原始请求体。

    Returns:
        应写回的 HTTP 响应信息。
    """
    return await callback.adispatch(
        body,
        msg_signature=query["msg_signature"],
        timestamp=query["timestamp"],
        nonce=query["nonce"],
    )
```

将 `result.body`、`result.status_code` 和 `result.content_type` 交给框架构造响应。异步服务改用 `await callback.adispatch(...)`，可以注册 `async def` 处理函数。异步入口会在线程中执行同步处理函数和同步票据存储操作。

如果已有自己的消息解析逻辑，可单独调用 `callback.decrypt(body, msg_signature=..., timestamp=..., nonce=...)` 取得验签并核对接收方后的明文字节。它不执行分发或更新票据。应用数据回调可用 `callback.encrypt(reply_xml)` 加密已组装好的被动回复。使用低层方法时，请自行核对事件的回复权限。

### 选择接收身份

以下入口都需要传入 `token` 和 `encoding_aes_key`。表中列出独立创建组件时还要指定的身份参数。使用已有客户端时，由客户端提供相应的 ID。

| 回调来源 | 独立组件和身份参数 | 已有客户端的实例方法 |
| --- | --- | --- |
| 自建应用 | `Callback.for_corp`，传 `corp_id` | `Client.callback` |
| 代开发应用数据 | `Callback.for_corp`，传 `corp_id` 和 `role="customized"` | `CustomizedClient.callback` |
| 第三方授权企业数据 | `Callback.for_corp`，传 `corp_id` 和 `role="third-party"` | `suite.for_corp(...)` 返回的 `corp.callback` |
| 套件或模板指令 | `Callback.for_suite`，传 `suite_id` | `ThirdPartyClient.suite_callback` |
| 硬件型号票据 | `Callback.for_model`，传 `model_id` | `HardwareClient.callback` |

接收代开发模板指令时，`Callback.for_suite` 和 `client.suite_callback` 都要传 `role="customized"`。

使用服务端可信配置选择回调组件。第三方数据地址在验证和投递时可能对应不同的企业 ID，此时将服务商企业 ID 传给 `verify_id`，将授权企业 ID 传给 `corp_id`。不要直接信任请求中声明的租户或接收方。

个人主体的第三方应用需显式传 `personal=True`，此时按协议校验空的 `ReceiveId`，不能同时指定 `verify_id`。仍须配置授权企业或套件 ID，SDK 会核对解密后的接收方。

### 自动更新 Ticket

分发套件或型号票据时必须配置 `ticket_store`。独立创建回调组件时，传入与取证客户端相同的存储。通过客户端创建时，组件会复用客户端的存储。此时省略 `suite_ticket` 或 `model_ticket`，可以在收到首张票据前创建组件。

```python
import os

from wecom_py import ThirdPartyClient
from wecom_py.callback import MemoryTicketStore

tickets = MemoryTicketStore()
client = ThirdPartyClient(
    suite_id=os.environ["SUITE_ID"],
    suite_secret=os.environ["SUITE_SECRET"],
    ticket_store=tickets,
)
commands = client.suite_callback(
    token=os.environ["SUITE_CALLBACK_TOKEN"],
    encoding_aes_key=os.environ["SUITE_CALLBACK_AES_KEY"],
)
```

用 `commands.verify_url` 验证指令地址，用 `commands.dispatch` 或 `commands.adispatch` 处理推送。SDK 内置处理票据，无需注册处理函数。套件指令成功时返回明文 `success`。服务退出时关闭客户端。

[型号票据推送](https://developer.work.weixin.qq.com/document/path/96053)要求在 1 秒内响应。固定成功状态码和正文尚未核实。SDK 在存储确认后默认返回 HTTP 200 和空正文，可通过 `model_ack` 指定正文字节。接入前请在设备型号的测试环境核对应答。

处理票据后，`result.ticket_update` 为 `saved`、`duplicate` 或 `stale`，分别表示已写入、重复或早于已有记录。其他回调的该字段为 `None`。票据从签发时间起有效 30 分钟。收到新票据不会强制刷新已有访问令牌。使用票据存储取证且无有效票据时抛出 `TicketError`。

内存存储只在当前进程中有效。多进程服务可实现 `TicketStore` 的 `get` 和 `put`，在同一事务内调用 `record.compare(current)` 并按结果写入。参见[SQLite 共享存储和工单去重示例](https://github.com/iDigimon/wecom-py/blob/main/examples/callback.py)。示例数据库保存票据明文，请限制文件访问权限。

### 处理错误与重复推送

- 从 `wecom_py.exceptions` 导入 `CallbackError`，可分别捕获 `CallbackConfigError`、`CallbackSignatureError`、`CallbackDecryptError`、`CallbackIdentityError`、`CallbackFormatError` 和 `TicketError`。向请求方返回统一的失败响应，避免泄露错误细节、消息正文或凭据。
- 处理函数返回 `None` 或没有匹配函数时，SDK 按端点生成默认应答。业务异常直接向调用方传播。需要耗时处理时，可先可靠保存任务，再确认接收。
- 普通事件每次投递都会分发。建议将企业、应用和消息 ID 与业务写入放入同一事务。缺少唯一消息 ID 的事件应结合业务状态判断是否重复。

## 直接调用 JSON 接口

在[接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md)中找不到需要的普通 JSON 接口时，可复用客户端的凭据、连接和错误处理。传入 `GET` 或 `POST` 和以单个 `/` 开头的相对路径，查询参数用 `params`，POST 请求体用 `json`，字段保留协议拼写。以下以已有的读取成员接口演示。

```python
import os

from wecom_py import Client

with Client(corp_id=os.environ["CORPID"], secret=os.environ["APP_SECRET"]) as client:
    raw = client.request(
        "GET", "/cgi-bin/user/get", params={"userid": os.environ["USER_ID"]}
    )
```

异步客户端使用 `await client.request(...)`。已收录的路径仍会检查可用身份。需要签名、文件传输或获取凭据时，请使用对应的资源方法。未收录的路径不会自动重试。

密钥、永久授权码和取证票据只在对应客户端配置。不要把它们放进 HTTPX 的默认查询参数、业务查询串或顶层扩展字段。Webhook 的 `key`、机器人的 `response_code` 等专用参数按对应方法的签名传入。

## 连接和异常处理

同步调用使用 `with` 或 `client.close()`。使用异步资源时，在同一个事件循环中复用客户端，通过 `async with` 或 `await client.aclose()` 释放 SDK 创建的连接。同步和异步客户端均通过 `http_client` 分别传入 `httpx.Client` 和 `httpx.AsyncClient`。自行传入的连接池由调用方关闭。

可从 `wecom_py` 导入 `WorkAPIError`、`WorkNetworkError`、`WorkSystemError` 和 `WorkTransportError`，从 `pydantic` 导入 `ValidationError`。

| 情况 | 如何处理 |
| --- | --- |
| 参数或凭据无效 | 遇到 `TypeError`、`ValueError` 或 `ValidationError` 时，检查参数类型、必填字段和身份配置。 |
| 企业微信拒绝请求 | 捕获 `WorkAPIError`，根据 `code` 和 `status_code` 检查授权和可见范围。令牌失效时只作废匹配的缓存版本。若异常的 `credential_discard_failed` 为 `True`，请检查缓存后端，旧凭据可能仍在缓存中。 |
| 业务响应格式不符 | 响应字段不符合声明的模型时也可能抛出 `ValidationError`。结合错误中的字段位置检查返回值，写操作应先核实执行结果。 |
| 超时、网络或服务异常 | 捕获 `WorkNetworkError` 或 `WorkSystemError`，也可用 `WorkTransportError` 统一处理。 |

默认超时为 10 秒，默认关闭重试（`max_retries=0`）。例如，创建客户端时传入 `max_retries=3`，明确允许重试的 GET 请求最多发送 4 次。只有遇到可重试的网络异常或未携带业务错误的 HTTP 502、503、504 响应时，客户端才会重试。POST、一次性登录码兑换和删除成员等有副作用的 GET 不会自动重放。

同步和异步请求都采用指数退避。首次重试前最多等待 0.5 秒，之后上限逐次翻倍，单次最多等待 8 秒。每次等待时长都在 0 到当次上限之间均匀随机选取。异步等待不会阻塞事件循环。

发送消息等写操作超时后，先确认执行结果，以免重复发送。请勿将密钥、令牌或含凭据的请求地址写入日志。

## 保护 HTTP 请求日志

HTTPX 在 INFO 级别会记录完整请求地址，其中可能含应用密钥、访问令牌、成员标识、Webhook 密钥或一次性登录码。SDK 不修改宿主的日志配置。同步、异步和自行传入连接池时都应在首次请求前配置日志。

如果无需记录每次请求，在应用完成日志初始化后提高 HTTPX 的日志级别。

```python
import logging

logging.getLogger("httpx").setLevel(logging.WARNING)
```

如果需要保留请求路径和状态码，可以在输出前移除企业微信 API 的整个查询串。下面的独立示例假设 `httpx` 日志器还没有自己的处理器，配置一次即可。若已有多个处理器，请保护每个输出位置，包括转发到其他日志服务的处理器。

```python
import logging
import re


class WeComFormatter(logging.Formatter):
    """从 HTTPX 请求日志中移除企业微信 API 的查询串."""

    def format(self, record):
        """保留请求路径和响应状态.

        Args:
            record: HTTPX 产生的日志记录。

        Returns:
            脱敏后的日志文本。
        """
        text = super().format(record)
        return re.sub(r"(https://qyapi\.weixin\.qq\.com/[^?\s]*)\?\S+", r"\1", text)


handler = logging.StreamHandler()
handler.setFormatter(WeComFormatter())
httpx_logger = logging.getLogger("httpx")
httpx_logger.addHandler(handler)
httpx_logger.propagate = False
httpx_logger.setLevel(logging.INFO)
```

这个示例仅处理该输出中的企业微信请求地址。请另外检查代理、调试跟踪和异常上报的采集范围，避免记录原始请求和响应。
