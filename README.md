# wecom-py

用 Python 调用企业微信服务端接口，支持同步和异步调用。需要 Python 3.9 或更高版本。

[完整接口索引](API.md) · [通讯录](API.md#user) · [应用消息](API.md#message) · [群机器人](API.md#webhook) · [客户联系](API.md#external_contact) · [文档](API.md#we_doc) · [会议](API.md#meeting)

## 安装

如果已下载 wheel 文件，在文件所在目录执行以下命令。请将文件名替换为实际下载的版本。

```sh
python -m pip install ./wecom_py-0.1.0-py3-none-any.whl
```

如果拿到的是源码包，解压后进入包含 `pyproject.toml` 的目录，执行 `python -m pip install .`。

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

发送后可查看 `result.msg_id`。向多人发送时，检查 `result.invalid_user`、`result.invalid_party` 和 `result.invalid_tag`，确认是否有未送达的接收对象。

## 选择调用身份

以下客户端都从 `wecom_py` 导入。请按[接口索引](API.md)中列出的凭据和身份限制选择客户端。

| 调用场景 | 客户端 | 初始化参数 |
| --- | --- | --- |
| 企业自建应用 | `Client` | `app_id`、`secret_id` |
| 代开发应用 | `WorkCustomizedClient` | `app_id`、`secret_id`（永久授权码） |
| 第三方应用 | `WorkThirdPartyClient` | `suite_id`、`suite_secret`、`suite_ticket`。代企业调用另需 `auth_corp_id`、`permanent_code` |
| 服务商 | `WorkProviderClient` | `corp_id`、`provider_secret`。签名订单另需 `pay_key` |
| 智能机器人 | `WorkBotClient` | `bot_id`、`secret_id` |
| 智能硬件 | `WorkHardwareClient` | `model_id`、`model_secret`、`model_ticket`。访问设备另需 `device_sn`、`device_secret` |

- **下游企业**可用上游应用的 `client.for_downstream(corp_id=..., agent_id=...)` 绑定目标应用。在上游连接关闭前使用派生客户端。
- **群机器人 Webhook** 可使用无应用配置的 `Client()`。从 `wecom_py.api.webhook` 导入 `WebhookAPI`，调用 `WebhookAPI(client).send(...)` 时传入群机器人地址中的 `key`、`msg_type` 和对应消息内容。

## 连接和异常处理

同一身份的多次调用可以复用客户端。异步客户端应在同一个事件循环内使用。`with` 和 `async with` 会关闭 SDK 创建的连接。自行传入的 `http_client` 或 `async_http_client` 由调用方关闭。

| 情况 | 如何处理 |
| --- | --- |
| 参数或凭据无效 | 遇到 `TypeError`、`ValueError` 或 Pydantic `ValidationError` 时，检查参数类型、必填字段和身份配置。 |
| 企业微信拒绝请求 | 捕获 `WorkAPIError`，根据 `code` 和 `status_code` 检查授权和可见范围。令牌失效时，客户端会清除对应缓存，下一次调用再获取令牌。 |
| 超时、网络或服务异常 | 捕获 `WorkNetworkError` 或 `WorkSystemError`，也可用 `WorkTransportError` 统一处理。 |

默认超时为 10 秒，`max_retries=0`。开启重试仅对允许重试的读取请求生效。发送消息等写操作超时后，先确认执行结果，以免重复发送。请勿将密钥、令牌或含凭据的请求地址写入日志。
