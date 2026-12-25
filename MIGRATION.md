# 从 wecom-py 1.x 迁移到 2.0

2.0 将同步和异步客户端分开，业务方法直接挂在对应身份的客户端上。发行名仍为 `wecom-py`，导入名仍为 `wecom_py`，最低支持 Python 3.9。升级前请逐一检查项目中的客户端创建、资源导入、异步调用和令牌缓存配置。

[安装及完整示例](https://github.com/iDigimon/wecom-py/blob/main/README.md) · [按业务和身份查找方法](https://github.com/iDigimon/wecom-py/blob/main/API.md)

## 1. 改用实例上的资源

删除业务代码中对 `wecom_py.api` 和 `wecom_py.aio_api` 的资源类导入。同步或异步客户端都从 `wecom_py` 导入。以下示例将原有的同步和异步调用分别迁移到对应客户端。

| 1.x | 2.0 |
| --- | --- |
| `with Client(app_id=corp_id, secret_id=secret) as client:` | `with Client(corp_id=corp_id, secret=secret) as client:` |
| `UserAPI(client).get(user_id=user_id)` | `client.user.get(user_id=user_id)` |
| `async with Client(...) as client:` | `async with AsyncClient(...) as client:` |
| `await AsyncUserAPI(client).get(user_id=user_id)` | `await client.user.get(user_id=user_id)` |
| `await client.aget_access_token()` | `await client.get_access_token()` |
| `await client.arequest(method, path, params=params)` | `await client.request(method, path, params=params)` |
| `ProductAPI(client).get_product_album_list()` | `client.external_contact.product.get_product_album_list()` |

根据[接口索引](https://github.com/iDigimon/wecom-py/blob/main/API.md)中的“方法路径”查找其他资源。保留方法的 Python 参数名，例如 `user_id`。子模块名和文件名相同时只写一次，如 `client.meeting.create(...)`。

同步客户端用 `with` 或 `close()`。异步客户端用 `async with` 或 `await client.aclose()`。原来向同一个客户端传入两个连接池时，请拆成两个实例。两端的构造参数都叫 `http_client`，分别传入 `httpx.Client` 和 `httpx.AsyncClient`。注入的连接池仍由调用方关闭。

## 2. 按调用身份选择客户端

下表给出同步入口。需要异步调用时，给类名加上 `Async` 前缀，例如 `AsyncThirdPartyClient`。创建派生客户端时无需 `await`。

| 使用场景 | 2.0 入口 | 相对 1.x 的调整 |
| --- | --- | --- |
| 自建应用 | `Client(corp_id=..., secret=...)` | `app_id` 改为 `corp_id`，`secret_id` 改为 `secret` |
| 代开发应用 | `CustomizedClient(corp_id=..., permanent_code=...)` | 永久授权码使用专用的 `permanent_code` 参数 |
| 通讯录同步 | `Client.for_contact_sync(corp_id=..., secret=...)` | 使用通讯录同步 Secret 和独立入口 |
| 第三方应用 | `suite = ThirdPartyClient(suite_id=..., suite_secret=..., suite_ticket=...)` | 只在套件客户端提供套件凭据。仍可用 `ticket_store` 代替 `suite_ticket` |
| 授权企业 | `corp = suite.for_corp(auth_corp_id=..., permanent_code=...)` | 将企业 ID 和永久授权码从套件构造器移至派生方法 |
| 服务商 | `ProviderClient(corp_id=..., provider_secret=...)` | 继续按需传 `pay_key` |
| 智能机器人 | `BotClient(bot_id=..., secret=...)` | `secret_id` 改为 `secret` |
| 硬件型号 | `hardware = HardwareClient(model_id=..., model_secret=..., model_ticket=...)` | 只在型号客户端提供型号凭据。仍可用 `ticket_store` 代替 `model_ticket` |
| 硬件设备 | `device = hardware.for_device(device_sn=..., device_secret=...)` | 将设备参数移至派生方法 |
| 下游企业 | `client.for_downstream(corp_id=..., agent_id=...)` | 在自建或代开发应用上调用。按需指定 `business_type` |
| 群机器人 | `client.webhook.send(key=key, **message)` | 用 `with Client() as client:` 创建客户端，请求时传入群机器人的 `key` |

派生客户端借用上游的连接，在上游客户端关闭前完成请求。套件指令回调继续使用 `suite.suite_callback(...)`，第三方授权企业的数据回调改用 `corp.callback(...)`。独立的 `Callback` 接口可以继续使用。

客户端只提供该身份可用的方法。应用有权读取通讯录成员并不代表有权遍历成员 ID。若原有代码在两个身份间切换复用同一个变量，请按业务拆分调用，并分别检查授权范围。

原来用普通应用管理通讯录规则时，请把 `contact_rule.create`、`list`、`update` 和 `delete` 改到通讯录同步客户端上调用。这个客户端也提供 `department.simple_list` 和 `tag.list`。获取入企二维码请用具备通讯录管理权限的同步助手调用 `corp.get_join_qr_code()`。读取成员详情仍需单独的应用授权。

`agent.get_admin_list` 和 `agent.get_permissions` 需要代开发客户端或第三方应用绑定的授权企业客户端。获客助手组件查询权限、查询组件授权信息或创建一次性密钥时，使用 `suite.for_corp(...)` 返回的企业客户端，并核对企业授予组件的权限与支付模式。

创建、修改或删除部门，以及批量导入成员和部门时，请使用已开启编辑权限的通讯录同步助手或获得相应授权的第三方通讯录应用。提交批量任务前，可先用同一企业的应用上传 CSV，取得有效的 `media_id`。管理标签时还须满足标签归属和可见范围要求。

下游客户端按上游的自建或代开发身份分别提供方法。代开发下游不能使用 `agent.set`、`hr.get_fields` 等仅限自建应用的能力。缺少权限的资源属性抛出 `AttributeError`，通过 `request` 调用对应的已知路径会在发送前抛出 `ValueError`。

请在有权调用的上游应用上执行上下游分组查询、应用共享列表查询和移除下游企业等操作。SDK 不会把派生客户端收到的请求转交给上游。绑定下游和直接获取下游令牌时，`corp_id` 须包含非空白字符，`agent_id` 须为正整数。

## 3. 核对写入参数

- 创建和更新日程都要传入 `schedule.start_time`、`schedule.end_time`，结束时间不能早于开始时间。更新时还要传 `schedule.schedule_id`。第三方应用创建时须指定 `schedule.cal_id`。修改重复日程的本次或后续日程时，请同时提供 `op_mode` 和原周期的 `op_start_time`。
- 创建应用菜单时提供 1 到 3 个一级菜单项。发送应用消息至少指定成员、部门或标签中的一种。文本内容按 UTF-8 计为 1 到 2,048 字节。发送按钮交互型模板卡片时提供主标题、任务 ID 和 1 到 6 个按钮。回调按钮使用互不重复的 `key`，跳转按钮提供 `url`。
- 上传客户朋友圈附件时，`attachment_type=1` 支持图片和视频。商品图册使用 `attachment_type=2`，只接受图片。
- 二级菜单包含 1 至 5 项，点击项传 `key`，网页项传 `url`。投票和多项选择卡片都要提供主标题、任务 ID 和提交按钮，选择内容分别使用 `checkbox` 和 `select_list`。
- 普通应用消息须提供 `agent_id`。小程序通知可省略此项，但不能发给 `@all`。其他支持全员发送的消息在 `to_user="@all"` 时忽略部门和标签。
- 创建文档指定 `space_id` 时须同时指定 `father_id`。按手机号查询成员时，号码按 UTF-8 计为 5 至 32 字节。购买会话存档接口时提供 `chat_archive_api.edition`，续期以外的订单还需指定购买人数。
- HTTPX 连接池默认参数和业务请求的顶层扩展字段不可传入未声明的令牌、密钥或临时凭据。嵌套扩展仍使用协议字段名。

## 4. 检查响应和错误处理

`user.list_id` 每次返回一页成员与部门的关系，同一成员可能对应多个部门。通讯录同步得到 `ContactListIdResponse`，读取 `item.user_id`。第三方授权企业得到 `AuthorizedListIdResponse`，读取 `item.open_user_id`。这两个属性分别对应 `userid` 和 `open_userid`。`next_cursor` 为空时结束。

按模型属性读取结果。若原先按字典处理嵌套结果，可用 `result.model_dump(by_alias=True, exclude_unset=True)` 还原协议字段。模拟响应请使用协议拼写。例如，成员关系中的 `user_id` 会作为未知扩展保留，不能代替必需的 `userid`。已声明字段类型错误时，解析可能更早抛出 `pydantic.ValidationError`。发送、创建等操作先核实实际结果，避免直接重放。

调用 `suite.service.agent.get_app_qr_code()` 默认返回图片字节。传入 `result_type=2` 时，通过返回模型的 `qr_code` 读取经过域名校验的地址。请检查代理和模拟服务是否按协议返回 `qrcode`，避免混用同名 Python 属性或返回另一种格式。

## 5. 检查手写请求和令牌存储

- **自定义 JSON 接口**使用 `client.request(method, path, params=..., json=...)`，传入相对路径和协议字段名。异步调用加 `await`。原有 `WorkAPI` 子类应迁移到业务代码中，分别负责输入校验和响应模型转换。对已收录的路径仍执行身份检查。签名、取证及文件操作使用相应资源方法。
- **并发取证**由 `TokenManager` 协调。原来在同一个客户端上混用两种调用方式时，可向两个新客户端传入同一个 `token_manager`。同一凭据的并发等待者共享本轮成功或失败的结果，失败后新调用可以重新取证。
- **外部缓存**使用新的分身份键和版本记录。请预留首次获取令牌的请求量，避免直接复制旧记录或依赖共享的 `access_token` 键。只共享存储不会合并跨客户端进行中的请求。跨进程部署需要存储层自行协调，建议实现原子的 `discard_if_equal`，防止晚到的拒绝通知删除新记录。
- **缓存作废失败**时仍可捕获原有 `WorkAPIError`。检查 `credential_discard_failed`，为真时先处理存储故障，旧凭据可能仍被后续调用读到。
- **票据与有效期**。套件和型号的票据读取函数失败或返回空白值时，捕获 `TicketError`。模拟取证时，显式提供的 `expires_in` 必须为正整数秒，不能使用布尔值。
