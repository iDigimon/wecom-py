# wecom-py

[![PyPI version](https://badge.fury.io/py/wecom-py.svg)](https://badge.fury.io/py/wecom-py)
[![Download count](https://img.shields.io/pypi/dm/wecom-py)](https://img.shields.io/pypi/dm/wecom-py)
[![Supported Python versions](https://img.shields.io/pypi/pyversions/wecom-py.svg)](https://pypi.org/project/wecom-py/)

用 Python 调用企业微信服务端接口、接收回调并发送被动回复。同步和异步调用使用相同的参数和响应模型。需要 Python 3.9 或更高版本。

[完整接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md) ·
[通讯录](https://github.com/iDigimon/wecom-py/blob/main/API.md#user) ·
[应用消息](https://github.com/iDigimon/wecom-py/blob/main/API.md#message) ·
[接收回调](https://github.com/iDigimon/wecom-py/blob/main/API.md#callback) ·
[群机器人](https://github.com/iDigimon/wecom-py/blob/main/API.md#webhook) ·
[客户联系](https://github.com/iDigimon/wecom-py/blob/main/API.md#external_contact) ·
[文档](https://github.com/iDigimon/wecom-py/blob/main/API.md#we_doc) ·
[会议](https://github.com/iDigimon/wecom-py/blob/main/API.md#meeting)

## 安装

本文示例适用于 **wecom-py 1.1.1**。使用 pip 从 [PyPI](https://pypi.org/project/wecom-py/) 安装。

```sh
python -m pip install wecom-py==1.1.1
```

如果使用 uv 管理项目依赖，在你的项目目录执行以下命令。

```sh
uv add wecom-py==1.1.1
```

安装时使用包名 `wecom-py`，导入时使用 `wecom_py`。下面的命令可以确认当前 Python 环境实际加载的版本。

```sh
python -c "import wecom_py; print(wecom_py.__version__)"
```

也可以从 [PyPI 下载页](https://pypi.org/project/wecom-py/#files)获取对应版本的源码包（`.tar.gz`），解压后查看根目录的 `API.md`。

## 读取通讯录成员

使用自建应用时，在运行环境中设置以下变量。请确认目标成员在应用可见范围内。

| 环境变量 | 含义 | 对应参数 |
| --- | --- | --- |
| `CORPID` | 企业 ID | `Client` 的 `app_id` |
| `APP_SECRET` | 自建应用的 Secret | `Client` 的 `secret_id` |
| `USER_ID` | 要查询的成员 UserID | `UserAPI.get` 的 `user_id` |

### 同步调用

```python
import os

from wecom_py import Client
from wecom_py.api.user import UserAPI

with Client(app_id=os.environ["CORPID"], secret_id=os.environ["APP_SECRET"]) as client:
    member = UserAPI(client).get(user_id=os.environ["USER_ID"])
```

客户端会自动获取并缓存访问令牌。可通过 `member.user_id` 读取成员标识。若需要企业微信返回的原始字段名，可调用 `member.model_dump(by_alias=True, exclude_unset=True)`。

### 异步调用

将资源从 `wecom_py.aio_api` 导入，使用 `async with` 管理连接，并通过 `await` 获取结果。

```python
import asyncio
import os

from wecom_py import Client
from wecom_py.aio_api.user import UserAPI
from wecom_py.models.user import GetResponse


async def read_member() -> GetResponse:
    """读取指定成员的通讯录资料.

    Returns:
        当前应用可见的成员字段。
    """
    async with Client(
        app_id=os.environ["CORPID"], secret_id=os.environ["APP_SECRET"]
    ) as client:
        return await UserAPI(client).get(user_id=os.environ["USER_ID"])


member = asyncio.run(read_member())
```

在已有事件循环的异步函数中，直接使用 `member = await read_member()`。

## 按业务选择资源

在[接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md)中按业务查找，也可以搜索中文接口名或 HTTP 路径。方法路径的最后两段是类名和方法名，前面的部分是相对于 `wecom_py.api` 或 `wecom_py.aio_api` 的模块路径。

| 业务 | 同步导入 | 调用 |
| --- | --- | --- |
| [成员 ID 列表](https://github.com/iDigimon/wecom-py/blob/main/API.md#user) | `from wecom_py.api.user import UserAPI` | `UserAPI(client).list_id()` |
| [商品图册](https://github.com/iDigimon/wecom-py/blob/main/API.md#external_contact) | `from wecom_py.api.external_contact.product import ProductAPI` | `ProductAPI(client).get_product_album_list()` |
| [审批详情](https://github.com/iDigimon/wecom-py/blob/main/API.md#oa) | `from wecom_py.api.oa.approval import ApprovalAPI` | `ApprovalAPI(client).get_approval_detail(sp_no=sp_no)` |
| [微盘文件](https://github.com/iDigimon/wecom-py/blob/main/API.md#we_drive) | `from wecom_py.api.we_drive.file import FileAPI` | `FileAPI(client).get_file_info(file_id=file_id)` |

例如，查询[客户联系](https://github.com/iDigimon/wecom-py/blob/main/API.md#external_contact)中的商品图册和获客额度，可以用同一个客户端分别调用两个资源。应用需要具备对应权限。

```python
import os

from wecom_py import Client
from wecom_py.api.external_contact.customer_acquisition import CustomerAcquisitionAPI
from wecom_py.api.external_contact.product import ProductAPI

with Client(app_id=os.environ["CORPID"], secret_id=os.environ["APP_SECRET"]) as client:
    page = ProductAPI(client).get_product_album_list(limit=20)
    quota = CustomerAcquisitionAPI(client).get_quota()
```

`page.product_list` 是当前页的商品列表。若 `page.next_cursor` 非空，下次查询时将它传给 `cursor`。通过 `quota.balance` 读取剩余获客额度。

用 `help(ProductAPI.get_product_album_list)` 查看必填字段、条件限制和返回类型。顶层参数按方法签名填写，例如 `user_id` 会转换为协议字段 `userid`。嵌套字典按对应模型的字段填写，未建模的扩展字段保留协议拼写。

## 下载临时素材

将临时素材标识放入环境变量 `MEDIA_ID`。以下示例请求前 1024 个字节，同时读取响应状态和范围，便于判断服务器实际返回的内容。

```python
import os

from wecom_py import Client
from wecom_py.api.media import MediaAPI

with Client(app_id=os.environ["CORPID"], secret_id=os.environ["APP_SECRET"]) as client:
    download = MediaAPI(client).get(
        media_id=os.environ["MEDIA_ID"], byte_range="bytes=0-1023", with_metadata=True
    )
    content = download.content
    content_range = download.headers.get("Content-Range")
```

`download.status_code` 为 `206` 时，按 `Content-Range` 确认分段位置。省略 `byte_range` 可请求完整文件。省略 `with_metadata` 时，方法直接返回 `bytes`。上传时使用 `MediaAPI(client).upload(media_type="file", media=...)`，可传字节、二进制文件对象或含文件名的元组，从返回值读取 `media_id`。

## 发送应用消息

以下示例会向 `USER_ID` 指定的成员发送一条文本消息。另需设置 `AGENT_ID`（应用的数字 ID）和 `MESSAGE_TEXT`（消息正文）。发送前请确认接收人和内容。

```python
import os

from wecom_py import Client
from wecom_py.api.message import MessageAPI

with Client(app_id=os.environ["CORPID"], secret_id=os.environ["APP_SECRET"]) as client:
    result = MessageAPI(client).send(
        agent_id=int(os.environ["AGENT_ID"]),
        to_user=os.environ["USER_ID"],
        msg_type="text",
        text={"content": os.environ["MESSAGE_TEXT"]},
    )
```

`to_user`、`to_party` 和 `to_tag` 至少传一个。`msg_type` 决定内容字段，例如文本消息传 `text={"content": "你好"}`，图片消息传 `image={"media_id": media_id}`。先组装字典再调用 `send(**body)` 时，可将 `body` 标注为 `wecom_py.models.message.SendBody`，方便编辑器补全字段和检查类型。

发送后可查看 `result.msg_id`。向多人发送时，检查 `result.invalid_user`、`result.invalid_party` 和 `result.invalid_tag`，识别无效的成员、部门和标签。这些字段不能用来判断对方是否已读。

## 选择调用身份

以下客户端都从 `wecom_py` 导入。请按[接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md)中列出的凭据和身份限制选择客户端。

| 调用场景 | 客户端 | 初始化参数 |
| --- | --- | --- |
| 企业自建应用 | `Client` | `app_id`、`secret_id` |
| 代开发应用 | `CustomizedClient` | `app_id`、`secret_id`（永久授权码） |
| 第三方应用 | `ThirdPartyClient` | 提供 `suite_id`、`suite_secret`，再从 `suite_ticket` 和 `ticket_store` 中选一项。代企业调用另需 `auth_corp_id`、`permanent_code` |
| 服务商 | `ProviderClient` | `corp_id`、`provider_secret`。签名订单另需 `pay_key` |
| 智能机器人 | `BotClient` | `bot_id`、`secret_id` |
| 智能硬件 | `HardwareClient` | 提供 `model_id`、`model_secret`，再从 `model_ticket` 和 `ticket_store` 中选一项。访问设备另需 `device_sn`、`device_secret` |

客户端默认在进程内缓存访问令牌。同一身份可以复用客户端。需要直接读取令牌时，自建应用可用 `client.get_access_token()` 或 `await client.aget_access_token()`。第三方应用获取套件令牌用 `get_suite_access_token()`，服务商获取服务商令牌用 `get_provider_access_token()`。常规资源调用会自动取证。

- **下游企业**可用上游应用的 `client.for_downstream(corp_id=..., agent_id=..., business_type=1)` 绑定目标应用。`business_type=1` 表示上下游，默认值 `0` 表示企业或局校互联。在上游连接关闭前使用派生客户端。
- **群机器人 Webhook** 可使用无应用配置的 `Client()`。从 `wecom_py.api.webhook` 导入 `WebhookAPI`，调用 `WebhookAPI(client).send(...)` 时传入群机器人地址中的 `key`、`msg_type` 和对应消息内容。
- **智能机器人主动回复**从 `wecom_py.api.ai_bot` 导入 `AiBotAPI`。调用 `AiBotAPI(client).reply(response_code=code, msg_type="markdown", markdown={"content": "已收到"})` 时，`code` 为本次回复的响应码，无需额外传访问令牌。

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
| 第三方授权企业数据 | `Callback.for_corp`，传 `corp_id` 和 `role="third-party"` | 绑定了 `auth_corp_id` 的 `ThirdPartyClient.callback` |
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

## 自行封装尚未支持的接口

如果[接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md)中找不到需要的企业微信接口，可以在自己的项目中继承 `WorkAPI`，复用客户端的令牌缓存、连接和错误处理。

以 SDK 已支持的“读取成员”接口为例。临时查询时，可以直接调用 `client.request("GET", "/cgi-bin/user/get", params={"userid": user_id})`。异步调用使用 `await client.arequest(...)`。对于普通 JSON 接口，省略 `result_processor` 时会得到通过错误检查的字典。

如果要在多处调用，可以把参数校验、字段映射和响应解析封装在一个资源类中。下面的示例沿用前文的环境变量，将 Python 参数 `user_id` 映射为企业微信要求的 `userid`，并用自定义模型接收结果。

```python
import os

from pydantic import Field

from wecom_py import Client
from wecom_py.api import WorkAPI
from wecom_py.core.models import StatusResponse
from wecom_py.core.responses import response_parser


class MemberResponse(StatusResponse):
    """读取成员的结果.

    Attributes:
        user_id: 成员标识，对应响应中的 userid。
    """

    user_id: str = Field(alias="userid")


class DirectoryAPI(WorkAPI):
    """自建应用的通讯录查询接口."""

    def get(self, *, user_id: str) -> MemberResponse:
        """接口英文名：get.

        该接口用于读取应用可见范围内的成员资料。

        Args:
            user_id: 企业通讯录中的成员标识。

        Returns:
            成员标识及企业微信返回的其他字段。

        Raises:
            ValueError: 成员标识为空或缺少企业凭据。
            WorkAPIError: 企业微信拒绝读取成员。
        """
        if not user_id:
            raise ValueError("user_id 不能为空")
        return self._request(
            "GET",
            "/cgi-bin/user/get",
            credential="corp",
            params={"userid": user_id},
            result_processor=response_parser(MemberResponse),
        )


with Client(app_id=os.environ["CORPID"], secret_id=os.environ["APP_SECRET"]) as client:
    member = DirectoryAPI(client).get(user_id=os.environ["USER_ID"])
```

封装新接口时，请根据企业微信官方文档调整示例。

- 替换 HTTP 方法和路径。路径以单个 `/` 开头，省略域名。查询参数用 `params`，JSON 请求体用 `json`，字典键保留协议拼写。按实际响应调整模型。
- 核对应用权限和凭据类型。示例中的 `credential="corp"` 表示由客户端自动获取并注入企业 `access_token`，无需手动拼接令牌。
- 对于消耗一次性凭证或有副作用的 GET 请求，传入 `allow_retry=False`，避免启用重试后重复执行。

封装异步接口时，从 `wecom_py.aio_api` 导入 `WorkAPI`，将方法改为 `async def`，并用 `return await self._arequest(...)` 发送请求。调用时使用 `async with` 和 `await`。

## 连接和异常处理

同步调用使用 `with` 或 `client.close()`。使用异步资源时，在同一个事件循环中复用客户端，通过 `async with` 或 `await client.aclose()` 释放 SDK 创建的连接。自行传入的 `http_client` 和 `async_http_client` 由调用方关闭。

可从 `wecom_py` 导入 `WorkAPIError`、`WorkNetworkError`、`WorkSystemError` 和 `WorkTransportError`，从 `pydantic` 导入 `ValidationError`。

| 情况 | 如何处理 |
| --- | --- |
| 参数或凭据无效 | 遇到 `TypeError`、`ValueError` 或 `ValidationError` 时，检查参数类型、必填字段和身份配置。 |
| 企业微信拒绝请求 | 捕获 `WorkAPIError`，根据 `code` 和 `status_code` 检查授权和可见范围。令牌失效时，客户端只作废与本次请求匹配的缓存记录，下次调用再取证。 |
| 业务响应格式不符 | 响应字段不符合声明的模型时也可能抛出 `ValidationError`。结合错误中的字段位置检查返回值，写操作应先核实执行结果。 |
| 超时、网络或服务异常 | 捕获 `WorkNetworkError` 或 `WorkSystemError`，也可用 `WorkTransportError` 统一处理。 |

默认超时为 10 秒，默认关闭重试（`max_retries=0`）。例如，创建客户端时传入 `max_retries=3`，允许重试的 GET、HEAD 请求最多发送 4 次。只有遇到可重试的网络异常或未携带业务错误的 HTTP 502、503、504 响应时，客户端才会重试。POST、一次性登录码兑换和删除成员等有副作用的 GET 不会自动重放。

同步和异步请求都采用指数退避。首次重试前最多等待 0.5 秒，之后上限逐次翻倍，单次最多等待 8 秒。每次等待时长都在 0 到当次上限之间均匀随机选取。异步等待不会阻塞事件循环。

发送消息等写操作超时后，先确认执行结果，以免重复发送。请勿将密钥、令牌或含凭据的请求地址写入日志。
