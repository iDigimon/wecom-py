# wecom-py

[![PyPI version](https://badge.fury.io/py/wecom-py.svg)](https://badge.fury.io/py/wecom-py)
[![Download count](https://img.shields.io/pypi/dm/wecom-py)](https://img.shields.io/pypi/dm/wecom-py)

用 Python 调用企业微信服务端接口，支持同步和异步调用。需要 Python 3.9 或更高版本。

[完整接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md) ·
[通讯录](https://github.com/iDigimon/wecom-py/blob/main/API.md#user) ·
[应用消息](https://github.com/iDigimon/wecom-py/blob/main/API.md#message) ·
[群机器人](https://github.com/iDigimon/wecom-py/blob/main/API.md#webhook) ·
[客户联系](https://github.com/iDigimon/wecom-py/blob/main/API.md#external_contact) ·
[文档](https://github.com/iDigimon/wecom-py/blob/main/API.md#we_doc) ·
[会议](https://github.com/iDigimon/wecom-py/blob/main/API.md#meeting)

如无法访问 GitHub，可从 [PyPI 下载页](https://pypi.org/project/wecom-py/#files) 获取对应版本的源码包（`.tar.gz`），解压后打开根目录的 `API.md` 查看完整索引。

## 安装

使用 pip 从 [PyPI](https://pypi.org/project/wecom-py/) 安装。

```sh
python -m pip install wecom-py
```

如果使用 uv 管理项目依赖，在你的项目目录执行以下命令。

```sh
uv add wecom-py
```

安装时使用包名 `wecom-py`，在 Python 中使用 `from wecom_py import Client` 导入客户端。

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

`to_user`、`to_party` 和 `to_tag` 至少传一个。`msg_type` 决定内容字段，例如文本消息传 `text={"content": "你好"}`，图片消息传 `image={"media_id": media_id}`。先组装字典再调用 `send(**body)` 时，可将 `body` 标注为 `wecom_py.models.message.SendBody`，方便编辑器补全字段和检查类型。

发送后可查看 `result.msg_id`。向多人发送时，检查 `result.invalid_user`、`result.invalid_party` 和 `result.invalid_tag`，确认是否有未送达的接收对象。

## 选择调用身份

以下客户端都从 `wecom_py` 导入。请按[接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md)中列出的凭据和身份限制选择客户端。

从 `0.1.0` 升级时，请去掉以下五个专用客户端类名中的 `Work` 前缀。默认客户端 `Client` 和各客户端的初始化参数保持不变。

| 调用场景 | 客户端 | 初始化参数 |
| --- | --- | --- |
| 企业自建应用 | `Client` | `app_id`、`secret_id` |
| 代开发应用 | `CustomizedClient` | `app_id`、`secret_id`（永久授权码） |
| 第三方应用 | `ThirdPartyClient` | `suite_id`、`suite_secret`、`suite_ticket`。代企业调用另需 `auth_corp_id`、`permanent_code` |
| 服务商 | `ProviderClient` | `corp_id`、`provider_secret`。签名订单另需 `pay_key` |
| 智能机器人 | `BotClient` | `bot_id`、`secret_id` |
| 智能硬件 | `HardwareClient` | `model_id`、`model_secret`、`model_ticket`。访问设备另需 `device_sn`、`device_secret` |

- **下游企业**可用上游应用的 `client.for_downstream(corp_id=..., agent_id=...)` 绑定目标应用。在上游连接关闭前使用派生客户端。
- **群机器人 Webhook** 可使用无应用配置的 `Client()`。从 `wecom_py.api.webhook` 导入 `WebhookAPI`，调用 `WebhookAPI(client).send(...)` 时传入群机器人地址中的 `key`、`msg_type` 和对应消息内容。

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

同一身份的多次调用可以复用客户端。异步客户端应在同一个事件循环内使用。`with` 和 `async with` 会关闭 SDK 创建的连接。自行传入的 `http_client` 或 `async_http_client` 由调用方关闭。

| 情况 | 如何处理 |
| --- | --- |
| 参数或凭据无效 | 遇到 `TypeError`、`ValueError` 或 Pydantic `ValidationError` 时，检查参数类型、必填字段和身份配置。 |
| 企业微信拒绝请求 | 捕获 `WorkAPIError`，根据 `code` 和 `status_code` 检查授权和可见范围。令牌失效时，客户端会清除对应缓存，下一次调用再获取令牌。 |
| 超时、网络或服务异常 | 捕获 `WorkNetworkError` 或 `WorkSystemError`，也可用 `WorkTransportError` 统一处理。 |

默认超时为 10 秒，`max_retries=0`。开启重试仅对允许重试的读取请求生效。发送消息等写操作超时后，先确认执行结果，以免重复发送。请勿将密钥、令牌或含凭据的请求地址写入日志。
