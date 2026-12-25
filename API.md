# 企业微信接口索引

[安装与快速上手](README.md) · 51 个一级模块 · 144 个资源 · 828 个 HTTP 接口

[按业务查找](#按业务查找) · [凭据与身份](#凭据与身份) · [接收回调](#callback) · [被动回复](#被动回复)

按业务选择模块，或搜索中文名称、Python 方法名和请求路径。点击接口名称查看企业微信官方文档，点击方法路径查看参数和调用限制，点击返回类型查看对应模型的字段。纯字节响应 `bytes` 没有模型。

方法路径省略了客户端实例名。例如，使用 `Client` 时调用 `client.external_contact.product.get_product_album_list()` 获取商品图册列表。使用 `AsyncClient` 时调用 `await client.external_contact.product.get_product_album_list()`。

## 按业务查找

| 业务 | 模块 | 接口数 |
| --- | --- | ---: |
| [通讯录与应用消息](#通讯录与应用消息) | [成员](#user)、[部门](#department)、[通讯录同步](#contact_sync)、[通讯录导出](#contact_export)、[个人聊天](#chat)、[应用群聊](#app_chat)、[应用消息](#message)、[素材](#media)、[群机器人](#webhook) | 54 |
| [身份与授权](#身份与授权) | [应用凭据与用户身份](#auth)、[签名票据](#ticket)、[服务商与第三方应用](#service)、[上下游与企业互联](#corp_group)、[智能机器人](#ai_bot)、[智能硬件](#open_hw)、[小程序登录](#mini_program) | 114 |
| [企业与应用管理](#企业与应用管理) | [应用管理](#agent)、[企业信息](#corp)、[通讯录查看权限](#contact_rule)、[标识转换](#id_convert)、[通讯录标签](#tag)、[应用菜单](#menu) | 41 |
| [客户联系与客服](#客户联系与客服) | [客户联系](#external_contact)、[微信客服](#kf)、[数据与智能专区](#chat_data)、[会话内容存档](#msg_audit) | 149 |
| [办公与行业应用](#办公与行业应用) | [审批、日程与办公](#oa)、[打卡](#check_in)、[员工花名册](#hr)、[家校沟通](#school)、[健康上报](#health)、[网格与上报](#report)、[企业邮箱](#exmail)、[待办](#todo) | 158 |
| [文档与存储](#文档与存储) | [文档与智能表格](#we_doc)、[微盘](#we_drive)、[文件内容存档](#doc_data) | 106 |
| [会议与通话](#会议与通话) | [会议与网络研讨会](#meeting)、[直播](#living)、[公费电话](#dial)、[紧急语音通知](#pstn_cc) | 118 |
| [服务与收款](#服务与收款) | [高级接口](#advanced_api)、[高级功能申请](#advanced_feature)、[电子发票](#card)、[接口许可](#license)、[对外收款](#external_pay)、[小程序收款](#mini_app_pay)、[服务商收款](#pay_tool) | 60 |
| [设备与安全](#设备与安全) | [门禁与考勤数据](#device_data)、[硬件参数与打卡](#hardware)、[企业安全](#security) | 28 |

## 凭据与身份

HTTP 请求使用 `https://qyapi.weixin.qq.com`。按“可用身份”选择[客户端](README.md#选择调用身份)，再根据“凭据”确认配置。实际调用还需满足企业授权和应用可见范围。异步客户端的类名加 `Async` 前缀，派生方法相同。

| 可用身份 | 同步客户端或创建方法 |
| --- | --- |
| 自建 | `Client`。仅使用 Webhook 时可创建无凭据的 `Client()` |
| 代开发 | `CustomizedClient` |
| 通讯录同步 | `Client.for_contact_sync(...)` |
| 套件 | `ThirdPartyClient` |
| 授权企业 | `suite.for_corp(...)`，由第三方应用绑定授权企业 |
| 服务商 | `ProviderClient` |
| 型号 | `HardwareClient` |
| 设备 | `hardware.for_device(...)`，由型号绑定设备 |
| 智能机器人 | `BotClient` |
| 自建下游 | `Client.for_downstream(...)`，由自建应用绑定下游企业和应用 |
| 代开发下游 | `CustomizedClient.for_downstream(...)`，保留代开发应用的调用限制 |

标有 `Webhook key`、`response_code` 或“注册同步”的方法分别传入 `key`、`response_code` 或注册状态返回的临时 `access_token`。其余方法由客户端管理凭据。

## 通讯录与应用消息

### user

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [登录二次验证](https://developer.work.weixin.qq.com/document/path/90203) | [`user.auth_succ`](wecom_py/api/user.py#L61) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/user/authsucc` |
| [批量删除成员](https://developer.work.weixin.qq.com/document/path/90199) | [`user.batch_delete`](wecom_py/api/user.py#L87) | 企业 | 通讯录同步、授权企业 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/user/batchdelete` |
| [查询成员用户是否已授权](https://developer.work.weixin.qq.com/document/path/94514) | [`user.check_member_auth`](wecom_py/api/user.py#L120) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CheckMemberAuthResponse`](wecom_py/models/user.py#L219) | `POST /cgi-bin/user/check_member_auth` |
| [userid转openid](https://developer.work.weixin.qq.com/document/path/90202) | [`user.convert_to_open_id`](wecom_py/api/user.py#L150) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ConvertToOpenIdResponse`](wecom_py/models/user.py#L231) | `POST /cgi-bin/user/convert_to_openid` |
| [openid转userid](https://developer.work.weixin.qq.com/document/path/90202) | [`user.convert_to_user_id`](wecom_py/api/user.py#L180) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ConvertToUserIdResponse`](wecom_py/models/user.py#L243) | `POST /cgi-bin/user/convert_to_userid` |
| [创建成员](https://developer.work.weixin.qq.com/document/path/90195) | [`user.create`](wecom_py/api/user.py#L210) | 企业 | 通讯录同步、授权企业 | [`CreateResponse`](wecom_py/models/user.py#L301) | `POST /cgi-bin/user/create` |
| [删除成员](https://developer.work.weixin.qq.com/document/path/90198) | [`user.delete`](wecom_py/api/user.py#L272) | 企业 | 通讯录同步、授权企业 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/user/delete` |
| [读取成员](https://developer.work.weixin.qq.com/document/path/90196) | [`user.get`](wecom_py/api/user.py#L302) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/user.py#L313) | `GET /cgi-bin/user/get` |
| [手机号获取userid](https://developer.work.weixin.qq.com/document/path/95402) | [`user.get_user_id`](wecom_py/api/user.py#L327) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserIdResponse`](wecom_py/models/user.py#L447) | `POST /cgi-bin/user/getuserid` |
| [邮箱获取userid](https://developer.work.weixin.qq.com/document/path/95895) | [`user.get_user_id_by_email`](wecom_py/api/user.py#L352) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserIdByEmailResponse`](wecom_py/models/user.py#L410) | `POST /cgi-bin/user/get_userid_by_email` |
| [通过授权码获取企业成员身份（iOS）](https://developer.work.weixin.qq.com/document/path/91193)、[Android](https://developer.work.weixin.qq.com/document/path/91194)、[Harmony](https://developer.work.weixin.qq.com/document/path/101021) | [`user.get_user_info`](wecom_py/api/user.py#L380) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserInfoResponse`](wecom_py/models/user.py#L457) | `GET /cgi-bin/user/getuserinfo` |
| [邀请成员](https://developer.work.weixin.qq.com/document/path/90975) | [`user.invite`](wecom_py/api/user.py#L407) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`InviteResponse`](wecom_py/models/user.py#L33) | `POST /cgi-bin/batch/invite` |
| [获取部门成员详情](https://developer.work.weixin.qq.com/document/path/90201) | [`user.list`](wecom_py/api/user.py#L440) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/user.py#L563) | `GET /cgi-bin/user/list` |
| [获取成员ID列表](https://developer.work.weixin.qq.com/document/path/96021)、[通讯录同步](https://developer.work.weixin.qq.com/document/path/96067) | [`user.list_id`](wecom_py/api/user.py#L465) | 企业 | 通讯录同步、授权企业 | 通讯录同步 [`ContactListIdResponse`](wecom_py/models/user.py#L526)、授权企业 [`AuthorizedListIdResponse`](wecom_py/models/user.py#L530) | `POST /cgi-bin/user/list_id` |
| [获取成员授权列表](https://developer.work.weixin.qq.com/document/path/94513) | [`user.list_member_auth`](wecom_py/api/user.py#L500) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListMemberAuthResponse`](wecom_py/models/user.py#L546) | `POST /cgi-bin/user/list_member_auth` |
| [获取选人ticket对应的用户](https://developer.work.weixin.qq.com/document/path/94894) | [`user.list_selected_ticket_user`](wecom_py/api/user.py#L528) | 企业 | 授权企业 | [`ListSelectedTicketUserResponse`](wecom_py/models/user.py#L585) | `POST /cgi-bin/user/list_selected_ticket_user` |
| [将服务商的密文成员 ID 转为企业 userid](https://developer.work.weixin.qq.com/document/path/95884)、[机器人场景](https://developer.work.weixin.qq.com/document/path/101521) | [`user.open_user_id_to_user_id`](wecom_py/api/user.py#L556) | 企业 | 自建、自建下游 | [`OpenUserIdToUserIdResponse`](wecom_py/models/user.py#L67) | `POST /cgi-bin/batch/openuserid_to_userid` |
| [获取部门成员](https://developer.work.weixin.qq.com/document/path/90200) | [`user.simple_list`](wecom_py/api/user.py#L589) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SimpleListResponse`](wecom_py/models/user.py#L611) | `GET /cgi-bin/user/simplelist` |
| [使用二次验证](https://developer.work.weixin.qq.com/document/path/99500) | [`user.tfa_succ`](wecom_py/api/user.py#L614) | 企业 | 自建、通讯录同步 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/user/tfa_succ` |
| [更新成员](https://developer.work.weixin.qq.com/document/path/90197) | [`user.update`](wecom_py/api/user.py#L643) | 企业 | 通讯录同步、授权企业 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/user/update` |
| [将企业 userid 转为服务商的 open_userid](https://developer.work.weixin.qq.com/document/path/96516) | [`user.user_id_to_open_user_id`](wecom_py/api/user.py#L699) | 企业 | 代开发、授权企业 | [`UserIdToOpenUserIdResponse`](wecom_py/models/user.py#L95) | `POST /cgi-bin/batch/userid_to_openuserid` |

### department

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建部门](https://developer.work.weixin.qq.com/document/path/90205) | [`department.create`](wecom_py/api/department.py#L28) | 企业 | 通讯录同步、授权企业 | [`CreateResponse`](wecom_py/models/department.py#L26) | `POST /cgi-bin/department/create` |
| [删除部门](https://developer.work.weixin.qq.com/document/path/90207) | [`department.delete`](wecom_py/api/department.py#L66) | 企业 | 通讯录同步、授权企业 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/department/delete` |
| [获取单个部门详情](https://developer.work.weixin.qq.com/document/path/95351) | [`department.get`](wecom_py/api/department.py#L96) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/department.py#L36) | `GET /cgi-bin/department/get` |
| [获取部门列表](https://developer.work.weixin.qq.com/document/path/90208) | [`department.list`](wecom_py/api/department.py#L122) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/department.py#L46) | `GET /cgi-bin/department/list` |
| [获取子部门ID列表](https://developer.work.weixin.qq.com/document/path/95350) | [`department.simple_list`](wecom_py/api/department.py#L148) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游、通讯录同步 | [`SimpleListResponse`](wecom_py/models/department.py#L56) | `GET /cgi-bin/department/simplelist` |
| [更新部门](https://developer.work.weixin.qq.com/document/path/90206) | [`department.update`](wecom_py/api/department.py#L182) | 企业 | 通讯录同步、授权企业 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/department/update` |

### contact_sync

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [设置通讯录同步完成](https://developer.work.weixin.qq.com/document/path/90584) | [`contact_sync.finish_contact_sync`](wecom_py/api/contact_sync.py#L24) | 注册同步 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/sync/contact_sync_success` |
| [获取异步任务结果](https://developer.work.weixin.qq.com/document/path/90983) | [`contact_sync.get_result`](wecom_py/api/contact_sync.py#L55) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游、通讯录同步 | [`GetResultResponse`](wecom_py/models/contact_sync.py#L25) | `GET /cgi-bin/batch/getresult` |
| [全量覆盖部门](https://developer.work.weixin.qq.com/document/path/90982) | [`contact_sync.replace_party`](wecom_py/api/contact_sync.py#L90) | 企业 | 通讯录同步、授权企业 | [`ReplacePartyResponse`](wecom_py/models/contact_sync.py#L65) | `POST /cgi-bin/batch/replaceparty` |
| [全量覆盖成员](https://developer.work.weixin.qq.com/document/path/90981) | [`contact_sync.replace_user`](wecom_py/api/contact_sync.py#L120) | 企业 | 通讯录同步、授权企业 | [`ReplaceUserResponse`](wecom_py/models/contact_sync.py#L91) | `POST /cgi-bin/batch/replaceuser` |
| [增量更新成员](https://developer.work.weixin.qq.com/document/path/90980) | [`contact_sync.sync_user`](wecom_py/api/contact_sync.py#L152) | 企业 | 通讯录同步、授权企业 | [`SyncUserResponse`](wecom_py/models/contact_sync.py#L117) | `POST /cgi-bin/batch/syncuser` |

### contact_export

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [导出部门](https://developer.work.weixin.qq.com/document/path/94852) | [`contact_export.export_department`](wecom_py/api/contact_export.py#L25) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`DepartmentResponse`](wecom_py/models/contact_export.py#L23) | `POST /cgi-bin/export/department` |
| [导出成员](https://developer.work.weixin.qq.com/document/path/94849) | [`contact_export.export_simple_user`](wecom_py/api/contact_export.py#L51) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SimpleUserResponse`](wecom_py/models/contact_export.py#L61) | `POST /cgi-bin/export/simple_user` |
| [导出标签成员](https://developer.work.weixin.qq.com/document/path/94853) | [`contact_export.export_tag_user`](wecom_py/api/contact_export.py#L79) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`TagUserResponse`](wecom_py/models/contact_export.py#L87) | `POST /cgi-bin/export/taguser` |
| [导出成员详情](https://developer.work.weixin.qq.com/document/path/94851) | [`contact_export.export_user`](wecom_py/api/contact_export.py#L106) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UserResponse`](wecom_py/models/contact_export.py#L111) | `POST /cgi-bin/export/user` |
| [获取导出结果](https://developer.work.weixin.qq.com/document/path/94854) | [`contact_export.get_result`](wecom_py/api/contact_export.py#L133) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResultResponse`](wecom_py/models/contact_export.py#L35) | `GET /cgi-bin/export/get_result` |

### chat

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [打开个人聊天窗口schema](https://developer.work.weixin.qq.com/document/path/94345) | [`chat.get_launch_code`](wecom_py/api/chat.py#L13) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetLaunchCodeResponse`](wecom_py/models/chat.py#L33) | `POST /cgi-bin/get_launch_code` |

### app_chat

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建群聊会话](https://developer.work.weixin.qq.com/document/path/90245) | [`app_chat.create`](wecom_py/api/app_chat.py#L22) | 企业 | 自建 | [`CreateResponse`](wecom_py/models/app_chat.py#L50) | `POST /cgi-bin/appchat/create` |
| [获取群聊会话](https://developer.work.weixin.qq.com/document/path/98914) | [`app_chat.get`](wecom_py/api/app_chat.py#L54) | 企业 | 自建 | [`GetResponse`](wecom_py/models/app_chat.py#L60) | `GET /cgi-bin/appchat/get` |
| [应用推送消息](https://developer.work.weixin.qq.com/document/path/90248) | [`app_chat.send`](wecom_py/api/app_chat.py#L81) | 企业 | 自建 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/appchat/send` |
| [修改群聊会话](https://developer.work.weixin.qq.com/document/path/98913) | [`app_chat.update`](wecom_py/api/app_chat.py#L122) | 企业 | 自建 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/appchat/update` |

### message

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [撤回应用消息](https://developer.work.weixin.qq.com/document/path/94867) | [`message.recall`](wecom_py/api/message.py#L27) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/message/recall` |
| [向指定成员、部门或标签发送应用消息](https://developer.work.weixin.qq.com/document/path/90236) | [`message.send`](wecom_py/api/message.py#L68) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SendResponse`](wecom_py/models/message.py#L34) | `POST /cgi-bin/message/send` |
| [更新模版卡片消息](https://developer.work.weixin.qq.com/document/path/94888) | [`message.update_template_card`](wecom_py/api/message.py#L131) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdateTemplateCardResponse`](wecom_py/models/message.py#L105) | `POST /cgi-bin/message/update_template_card` |

### media

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [下载指定的临时素材](https://developer.work.weixin.qq.com/document/path/90254) | [`media.get`](wecom_py/api/media.py#L50) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`Union[bytes, MediaDownload]`](wecom_py/models/media.py#L19) | `GET /cgi-bin/media/get` |
| [获取高清语音素材](https://developer.work.weixin.qq.com/document/path/90255) | [`media.get_js_sdk`](wecom_py/api/media.py#L91) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | `bytes` | `GET /cgi-bin/media/get/jssdk` |
| [查询异步任务结果](https://developer.work.weixin.qq.com/document/path/96219) | [`media.get_upload_by_url_result`](wecom_py/api/media.py#L119) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUploadByUrlResultResponse`](wecom_py/models/media.py#L43) | `POST /cgi-bin/media/get_upload_by_url_result` |
| [上传临时素材](https://developer.work.weixin.qq.com/document/path/90253) | [`media.upload`](wecom_py/api/media.py#L148) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`MediaUploadResponse`](wecom_py/models/multipart.py#L10) | `POST /cgi-bin/media/upload` |
| [上传附件资源](https://developer.work.weixin.qq.com/document/path/95098) | [`media.upload_attachment`](wecom_py/api/media.py#L194) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`MediaUploadResponse`](wecom_py/models/multipart.py#L10) | `POST /cgi-bin/media/upload_attachment` |
| [生成异步上传任务](https://developer.work.weixin.qq.com/document/path/96219) | [`media.upload_by_url`](wecom_py/api/media.py#L228) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UploadByUrlResponse`](wecom_py/models/media.py#L73) | `POST /cgi-bin/media/upload_by_url` |
| [上传图片](https://developer.work.weixin.qq.com/document/path/90256) | [`media.upload_img`](wecom_py/api/media.py#L259) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UploadImgResponse`](wecom_py/models/media.py#L83) | `POST /cgi-bin/media/uploadimg` |

### webhook

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [通过群机器人 Webhook 发送消息](https://developer.work.weixin.qq.com/document/path/99110) | [`webhook.send`](wecom_py/api/webhook.py#L19) | Webhook key | 自建 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/webhook/send` |
| [为群机器人上传临时文件或语音素材](https://developer.work.weixin.qq.com/document/path/99110) | [`webhook.upload_media`](wecom_py/api/webhook.py#L63) | Webhook key | 自建 | [`MediaUploadResponse`](wecom_py/models/multipart.py#L10) | `POST /cgi-bin/webhook/upload_media` |

## 身份与授权

### auth

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取用户二次验证信息](https://developer.work.weixin.qq.com/document/path/99499) | [`auth.get_tfa_info`](wecom_py/api/auth.py#L21) | 企业 | 自建、通讯录同步 | [`GetTfaInfoResponse`](wecom_py/models/auth.py#L21) | `POST /cgi-bin/auth/get_tfa_info` |
| [获取当前企业应用的接口调用凭据](https://developer.work.weixin.qq.com/document/path/91039) | [`auth.get_token`](wecom_py/api/auth.py#L51) | 企业 secret | 自建、代开发、通讯录同步 | [`AccessTokenResponse`](wecom_py/core/models.py#L136) | `GET /cgi-bin/gettoken` |
| [获取访问用户敏感信息](https://developer.work.weixin.qq.com/document/path/95833) | [`auth.get_user_detail`](wecom_py/api/auth.py#L78) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserDetailResponse`](wecom_py/models/auth.py#L46) | `POST /cgi-bin/auth/getuserdetail` |
| [获取访问用户身份](https://developer.work.weixin.qq.com/document/path/91023) | [`auth.get_user_info`](wecom_py/api/auth.py#L105) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserInfoResponse`](wecom_py/models/auth.py#L84) | `GET /cgi-bin/auth/getuserinfo` |

### ticket

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [按类型获取应用 JS-SDK 或微信卡券签名票据](https://developer.work.weixin.qq.com/document/path/90506) | [`ticket.get`](wecom_py/api/ticket.py#L16) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/ticket.py#L24) | `GET /cgi-bin/ticket/get` |
| [获取企业的 JS-SDK 签名票据](https://developer.work.weixin.qq.com/document/path/90506) | [`ticket.get_js_api_ticket`](wecom_py/api/ticket.py#L41) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetJsApiTicketResponse`](wecom_py/models/ticket.py#L10) | `GET /cgi-bin/get_jsapi_ticket` |

### service

[agent（2）](#serviceagent) · [auth（14）](#serviceauth) · [contact（8）](#servicecontact) · [customer_acquisition（1）](#servicecustomer_acquisition) · [device（7）](#servicedevice) · [external_contact（1）](#serviceexternal_contact) · [media（1）](#servicemedia) · [mini_program（1）](#servicemini_program) · [order（4）](#serviceorder) · [register（2）](#serviceregister) · [school（2）](#serviceschool) · [user（2）](#serviceuser)

#### service.agent

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取应用的管理员列表](https://developer.work.weixin.qq.com/document/path/90791) | [`service.agent.get_admin_list`](wecom_py/api/service/agent.py#L22) | 套件 | 套件、授权企业 | [`GetAdminListResponse`](wecom_py/models/service/agent.py#L23) | `POST /cgi-bin/service/get_admin_list` |
| [获取应用二维码](https://developer.work.weixin.qq.com/document/path/95430) | [`service.agent.get_app_qr_code`](wecom_py/api/service/agent.py#L61) | 套件 | 套件、授权企业 | [`Union[bytes, GetAppQrCodeResponse]`](wecom_py/models/service/agent.py#L70) | `POST /cgi-bin/service/get_app_qrcode` |

#### service.auth

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [安装第三方应用](https://developer.work.weixin.qq.com/document/path/92823) | [`service.auth.batch_auth`](wecom_py/api/service/auth.py#L35) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchAuthResponse`](wecom_py/models/service/auth.py#L107) | `POST /cgi-bin/service/batch_auth` |
| [取消授权通讯录应用](https://developer.work.weixin.qq.com/document/path/92824) | [`service.auth.del_contact_auth`](wecom_py/api/service/auth.py#L60) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/service/del_contact_auth` |
| [查询企业授权信息及微信插件关注二维码](https://developer.work.weixin.qq.com/document/path/90604) | [`service.auth.get_auth_info`](wecom_py/api/service/auth.py#L80) | 套件 | 授权企业 | [`GetAuthInfoResponse`](wecom_py/models/service/auth.py#L117) | `POST /cgi-bin/service/get_auth_info` |
| [查询企业授权信息（V2，不获取插件二维码）](https://developer.work.weixin.qq.com/document/path/100779) | [`service.auth.get_auth_info_v2`](wecom_py/api/service/auth.py#L104) | 套件 | 授权企业 | [`GetAuthInfoV2Response`](wecom_py/models/service/auth.py#L237) | `POST /cgi-bin/service/v2/get_auth_info` |
| [获取第三方应用在授权企业的调用凭据](https://developer.work.weixin.qq.com/document/path/90605) | [`service.auth.get_corp_token`](wecom_py/api/service/auth.py#L128) | 套件 | 授权企业 | [`AccessTokenResponse`](wecom_py/core/models.py#L136) | `POST /cgi-bin/service/get_corp_token` |
| [获取带参授权链接](https://developer.work.weixin.qq.com/document/path/98744) | [`service.auth.get_customized_auth_url`](wecom_py/api/service/auth.py#L152) | 服务商 | 服务商 | [`GetCustomizedAuthUrlResponse`](wecom_py/models/service/auth.py#L147) | `POST /cgi-bin/service/get_customized_auth_url` |
| [获取企业永久授权码](https://developer.work.weixin.qq.com/document/path/90603) | [`service.auth.get_permanent_code`](wecom_py/api/service/auth.py#L181) | 套件 | 套件、授权企业 | [`GetPermanentCodeResponse`](wecom_py/models/service/auth.py#L163) | `POST /cgi-bin/service/get_permanent_code` |
| [用临时授权码换取企业永久授权码及授权信息](https://developer.work.weixin.qq.com/document/path/100776) | [`service.auth.get_permanent_code_v2`](wecom_py/api/service/auth.py#L211) | 套件 | 套件、授权企业 | [`GetPermanentCodeV2Response`](wecom_py/models/service/auth.py#L253) | `POST /cgi-bin/service/v2/get_permanent_code` |
| [获取预授权码](https://developer.work.weixin.qq.com/document/path/90601) | [`service.auth.get_pre_auth_code`](wecom_py/api/service/auth.py#L241) | 套件 | 套件、授权企业 | [`GetPreAuthCodeResponse`](wecom_py/models/service/auth.py#L203) | `GET /cgi-bin/service/get_pre_auth_code` |
| [获取服务商的接口调用凭据](https://developer.work.weixin.qq.com/document/path/91200) | [`service.auth.get_provider_token`](wecom_py/api/service/auth.py#L262) | 服务商 secret | 服务商 | [`ProviderTokenResponse`](wecom_py/models/credentials.py#L121) | `POST /cgi-bin/service/get_provider_token` |
| [获取第三方应用凭据](https://developer.work.weixin.qq.com/document/path/90600)、[代开发模板凭据](https://developer.work.weixin.qq.com/document/path/97162) | [`service.auth.get_suite_token`](wecom_py/api/service/auth.py#L288) | 套件 ticket | 套件、授权企业 | [`SuiteTokenResponse`](wecom_py/models/credentials.py#L109) | `POST /cgi-bin/service/get_suite_token` |
| [获取访问用户敏感信息](https://developer.work.weixin.qq.com/document/path/91122) | [`service.auth.get_user_detail_3rd`](wecom_py/api/service/auth.py#L314) | 套件 | 套件、授权企业 | [`GetUserDetail3rdResponse`](wecom_py/models/service/auth.py#L21) | `POST /cgi-bin/service/auth/getuserdetail3rd` |
| [获取访问用户身份](https://developer.work.weixin.qq.com/document/path/91121) | [`service.auth.get_user_info_3rd`](wecom_py/api/service/auth.py#L342) | 套件 | 套件、授权企业 | [`GetUserInfo3rdResponse`](wecom_py/models/service/auth.py#L49) | `GET /cgi-bin/service/auth/getuserinfo3rd` |
| [设置授权配置](https://developer.work.weixin.qq.com/document/path/90602) | [`service.auth.set_session_info`](wecom_py/api/service/auth.py#L368) | 套件 | 套件、授权企业 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/service/set_session_info` |

#### service.contact

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [通讯录批量搜索](https://developer.work.weixin.qq.com/document/path/91844) | [`service.contact.batch_search`](wecom_py/api/service/contact.py#L32) | 服务商 | 服务商 | [`BatchSearchResponse`](wecom_py/models/service/contact.py#L114) | `POST /cgi-bin/service/contact/batchsearch` |
| [corpid转换](https://developer.work.weixin.qq.com/document/path/96516) | [`service.contact.corp_id_to_open_corp_id`](wecom_py/api/service/contact.py#L61) | 服务商 | 服务商 | [`CorpIdToOpenCorpIdResponse`](wecom_py/models/service/contact.py#L249) | `POST /cgi-bin/service/corpid_to_opencorpid` |
| [代开发应用设置迁移完成](https://developer.work.weixin.qq.com/document/path/96518) | [`service.contact.finish_open_id_migration`](wecom_py/api/service/contact.py#L89) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/service/finish_openid_migration` |
| [获取异步任务结果](https://developer.work.weixin.qq.com/document/path/91882) | [`service.contact.get_result`](wecom_py/api/service/contact.py#L121) | 服务商 | 服务商 | [`GetResultResponse`](wecom_py/models/service/contact.py#L17) | `GET /cgi-bin/service/batch/getresult` |
| [异步通讯录id转译](https://developer.work.weixin.qq.com/document/path/91846) | [`service.contact.id_translate`](wecom_py/api/service/contact.py#L147) | 服务商 | 服务商 | [`IdTranslateResponse`](wecom_py/models/service/contact.py#L142) | `POST /cgi-bin/service/contact/id_translate` |
| [通讯录单个搜索](https://developer.work.weixin.qq.com/document/path/91844) | [`service.contact.search`](wecom_py/api/service/contact.py#L183) | 服务商 | 服务商 | [`SearchResponse`](wecom_py/models/service/contact.py#L178) | `POST /cgi-bin/service/contact/search` |
| [通讯录userid排序](https://developer.work.weixin.qq.com/document/path/92093) | [`service.contact.sort`](wecom_py/api/service/contact.py#L220) | 服务商 | 服务商 | [`SortResponse`](wecom_py/models/service/contact.py#L214) | `POST /cgi-bin/service/contact/sort` |
| [批量将成员 userid 转为服务商的 open_userid](https://developer.work.weixin.qq.com/document/path/97062) | [`service.contact.user_id_to_open_user_id`](wecom_py/api/service/contact.py#L249) | 服务商 | 服务商 | [`UserIdToOpenUserIdResponse`](wecom_py/models/service/contact.py#L50) | `POST /cgi-bin/service/batch/userid_to_openuserid` |

#### service.customer_acquisition

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取代支付流水](https://developer.work.weixin.qq.com/document/path/99602) | [`service.customer_acquisition.get_bill_list`](wecom_py/api/service/customer_acquisition.py#L16) | 套件 | 套件、授权企业 | [`GetBillListResponse`](wecom_py/models/service/customer_acquisition.py#L29) | `POST /cgi-bin/service/customer_acquisition/get_bill_list` |

#### service.device

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加设备实例](https://developer.work.weixin.qq.com/document/path/90626) | [`service.device.add_device`](wecom_py/api/service/device.py#L26) | 服务商 | 服务商 | [`AddDeviceResponse`](wecom_py/models/service/device.py#L23) | `POST /cgi-bin/service/add_device` |
| [删除设备实例](https://developer.work.weixin.qq.com/document/path/92770) | [`service.device.del_device`](wecom_py/api/service/device.py#L53) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/service/del_device` |
| [上传设备日志](https://developer.work.weixin.qq.com/document/path/91475) | [`service.device.fetch_device_log`](wecom_py/api/service/device.py#L79) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/service/fetch_device_log` |
| [查询设备绑定信息](https://developer.work.weixin.qq.com/document/path/90753) | [`service.device.get_device_auth_info`](wecom_py/api/service/device.py#L107) | 服务商 | 服务商 | [`GetDeviceAuthInfoResponse`](wecom_py/models/service/device.py#L65) | `POST /cgi-bin/service/get_device_auth_info` |
| [获取设备列表](https://developer.work.weixin.qq.com/document/path/91346) | [`service.device.list_device`](wecom_py/api/service/device.py#L135) | 服务商 | 服务商 | [`ListDeviceResponse`](wecom_py/models/service/device.py#L89) | `POST /cgi-bin/service/list_device` |
| [重置设备SecretNo](https://developer.work.weixin.qq.com/document/path/90631) | [`service.device.reset_secret_no`](wecom_py/api/service/device.py#L162) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/service/reset_secret_no` |
| [设置打印机支持状态](https://developer.work.weixin.qq.com/document/path/92782) | [`service.device.set_printer_support_state`](wecom_py/api/service/device.py#L188) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/service/set_printer_support_state` |

#### service.external_contact

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [设置迁移完成](https://developer.work.weixin.qq.com/document/path/96516) | [`service.external_contact.finish_external_user_id_migration`](wecom_py/api/service/external_contact.py#L16) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/service/externalcontact/finish_external_userid_migration` |

#### service.media

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [服务商上传临时素材](https://developer.work.weixin.qq.com/document/path/99310) | [`service.media.upload`](wecom_py/api/service/media.py#L17) | 服务商 | 服务商 | [`MediaUploadResponse`](wecom_py/models/multipart.py#L10) | `POST /cgi-bin/service/media/upload` |

#### service.mini_program

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [用小程序临时登录码换取用户身份和会话密钥](https://developer.work.weixin.qq.com/document/path/92423) | [`service.mini_program.js_code_to_session`](wecom_py/api/service/mini_program.py#L12) | 套件 | 套件、授权企业 | [`JsCodeToSessionResponse`](wecom_py/models/service/mini_program.py#L10) | `GET /cgi-bin/service/miniprogram/jscode2session` |

#### service.order

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [充值账户余额查询](https://developer.work.weixin.qq.com/document/path/100137) | [`service.order.get_account_balance`](wecom_py/api/service/order.py#L21) | 服务商 | 服务商 | [`GetAccountBalanceResponse`](wecom_py/models/service/order.py#L11) | `GET /cgi-bin/service/get_account_balance` |
| [获取订单详情](https://developer.work.weixin.qq.com/document/path/91909) | [`service.order.get_order`](wecom_py/api/service/order.py#L42) | 套件 | 套件、授权企业 | [`GetOrderResponse`](wecom_py/models/service/order.py#L55) | `POST /cgi-bin/service/get_order` |
| [获取订单列表](https://developer.work.weixin.qq.com/document/path/91910) | [`service.order.get_order_list`](wecom_py/api/service/order.py#L68) | 套件 | 套件、授权企业 | [`GetOrderListResponse`](wecom_py/models/service/order.py#L45) | `POST /cgi-bin/service/get_order_list` |
| [延长试用期](https://developer.work.weixin.qq.com/document/path/91913) | [`service.order.prolong_try`](wecom_py/api/service/order.py#L98) | 套件 | 套件、授权企业 | [`ProlongTryResponse`](wecom_py/models/service/order.py#L139) | `POST /cgi-bin/service/prolong_try` |

#### service.register

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取注册码](https://developer.work.weixin.qq.com/document/path/90581) | [`service.register.get_register_code`](wecom_py/api/service/register.py#L18) | 服务商 | 服务商 | [`GetRegisterCodeResponse`](wecom_py/models/service/register.py#L31) | `POST /cgi-bin/service/get_register_code` |
| [查询注册状态](https://developer.work.weixin.qq.com/document/path/90582) | [`service.register.get_register_info`](wecom_py/api/service/register.py#L52) | 服务商 | 服务商 | [`GetRegisterInfoResponse`](wecom_py/models/service/register.py#L55) | `POST /cgi-bin/service/get_register_info` |

#### service.school

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取家校访问用户身份](https://developer.work.weixin.qq.com/document/path/95790) | [`service.school.get_user_info_3rd`](wecom_py/api/service/school.py#L16) | 套件 | 套件、授权企业 | [`GetUserInfo3rdResponse`](wecom_py/models/service/school.py#L11) | `GET /cgi-bin/service/school/getuserinfo3rd` |
| [设置企业相关配置](https://developer.work.weixin.qq.com/document/path/92821) | [`service.school.set_school_config`](wecom_py/api/service/school.py#L42) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/service/set_school_config` |

#### service.user

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取登录服务商网站的用户信息](https://developer.work.weixin.qq.com/document/path/91125) | [`service.user.get_login_info`](wecom_py/api/service/user.py#L18) | 服务商 | 服务商 | [`GetLoginInfoResponse`](wecom_py/models/service/user.py#L21) | `POST /cgi-bin/service/get_login_info` |
| [获取访问用户身份](https://developer.work.weixin.qq.com/document/path/91711) | [`service.user.get_user_info_3rd`](wecom_py/api/service/user.py#L49) | 套件 | 套件、授权企业 | [`GetUserInfo3rdResponse`](wecom_py/models/service/user.py#L48) | `GET /cgi-bin/service/getuserinfo3rd` |

### corp_group

[corp_group（6）](#corp_group) · [corp（8）](#corp_groupcorp) · [rule（5）](#corp_grouprule)

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [external_userid查询pending_id](https://developer.work.weixin.qq.com/document/path/97357) | [`corp_group.external_user_id_to_pending_id`](wecom_py/api/corp_group/corp_group.py#L28) | 企业 | 自建、代开发、自建下游、代开发下游 | [`ExternalUserIdToPendingIdResponse`](wecom_py/models/corp_group/corp_group.py#L23) | `POST /cgi-bin/corpgroup/batch/external_userid_to_pending_id` |
| [获取下级企业加入的上下游](https://developer.work.weixin.qq.com/document/path/97442) | [`corp_group.get_corp_shared_chain_list`](wecom_py/api/corp_group/corp_group.py#L58) | 企业 | 自建、代开发 | [`GetCorpSharedChainListResponse`](wecom_py/models/corp_group/corp_group.py#L75) | `POST /cgi-bin/corpgroup/get_corp_shared_chain_list` |
| [获取异步任务结果](https://developer.work.weixin.qq.com/document/path/95823) | [`corp_group.get_result`](wecom_py/api/corp_group/corp_group.py#L89) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResultResponse`](wecom_py/models/corp_group/corp_group.py#L85) | `GET /cgi-bin/corpgroup/getresult` |
| [批量导入上下游联系人](https://developer.work.weixin.qq.com/document/path/95821) | [`corp_group.import_chain_contact`](wecom_py/api/corp_group/corp_group.py#L114) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ImportChainContactResponse`](wecom_py/models/corp_group/corp_group.py#L112) | `POST /cgi-bin/corpgroup/import_chain_contact` |
| [将 unionid 转换为上下游已添加客户的 external_userid](https://developer.work.weixin.qq.com/document/path/95818) | [`corp_group.union_id_to_external_user_id`](wecom_py/api/corp_group/corp_group.py#L143) | 企业 | 自建、代开发 | [`UnionIdToExternalUserIdResponse`](wecom_py/models/corp_group/corp_group.py#L152) | `POST /cgi-bin/corpgroup/unionid_to_external_userid` |
| [unionid查询pending_id](https://developer.work.weixin.qq.com/document/path/97357) | [`corp_group.union_id_to_pending_id`](wecom_py/api/corp_group/corp_group.py#L176) | 企业 | 自建、代开发 | [`UnionIdToPendingIdResponse`](wecom_py/models/corp_group/corp_group.py#L176) | `POST /cgi-bin/corpgroup/unionid_to_pending_id` |

#### corp_group.corp

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取企业上下游通讯录下的企业信息](https://developer.work.weixin.qq.com/document/path/95820) | [`corp_group.corp.get_chain_corp_info`](wecom_py/api/corp_group/corp.py#L29) | 企业 | 自建、代开发 | [`GetChainCorpInfoResponse`](wecom_py/models/corp_group/corp.py#L62) | `POST /cgi-bin/corpgroup/corp/get_chain_corpinfo` |
| [获取企业上下游通讯录分组下的企业详情列表](https://developer.work.weixin.qq.com/document/path/95820) | [`corp_group.corp.get_chain_corp_info_list`](wecom_py/api/corp_group/corp.py#L66) | 企业 | 自建、代开发 | [`GetChainCorpInfoListResponse`](wecom_py/models/corp_group/corp.py#L46) | `POST /cgi-bin/corpgroup/corp/get_chain_corpinfo_list` |
| [获取上下游通讯录分组](https://developer.work.weixin.qq.com/document/path/95820) | [`corp_group.corp.get_chain_group`](wecom_py/api/corp_group/corp.py#L100) | 企业 | 自建、代开发 | [`GetChainGroupResponse`](wecom_py/models/corp_group/corp.py#L102) | `POST /cgi-bin/corpgroup/corp/get_chain_group` |
| [获取上下游列表](https://developer.work.weixin.qq.com/document/path/95820) | [`corp_group.corp.get_chain_list`](wecom_py/api/corp_group/corp.py#L131) | 企业 | 自建、代开发 | [`GetChainListResponse`](wecom_py/models/corp_group/corp.py#L112) | `GET /cgi-bin/corpgroup/corp/get_chain_list` |
| [查询成员自定义id](https://developer.work.weixin.qq.com/document/path/97441) | [`corp_group.corp.get_chain_user_custom_id`](wecom_py/api/corp_group/corp.py#L154) | 企业 | 自建、代开发 | [`GetChainUserCustomIdResponse`](wecom_py/models/corp_group/corp.py#L136) | `POST /cgi-bin/corpgroup/corp/get_chain_user_custom_id` |
| [获取下级/下游企业的access_token](https://developer.work.weixin.qq.com/document/path/93359) | [`corp_group.corp.get_token`](wecom_py/api/corp_group/corp.py#L188) | 企业 | 自建、代开发 | [`AccessTokenResponse`](wecom_py/core/models.py#L136) | `POST /cgi-bin/corpgroup/corp/gettoken` |
| [获取应用共享信息](https://developer.work.weixin.qq.com/document/path/93403) | [`corp_group.corp.list_app_share_info`](wecom_py/api/corp_group/corp.py#L233) | 企业 | 自建、授权企业 | [`ListAppShareInfoResponse`](wecom_py/models/corp_group/corp.py#L164) | `POST /cgi-bin/corpgroup/corp/list_app_share_info` |
| [移除企业](https://developer.work.weixin.qq.com/document/path/95822) | [`corp_group.corp.remove_corp`](wecom_py/api/corp_group/corp.py#L267) | 企业 | 自建 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/corpgroup/corp/remove_corp` |

#### corp_group.rule

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [新增对接规则](https://developer.work.weixin.qq.com/document/path/95634) | [`corp_group.rule.add_rule`](wecom_py/api/corp_group/rule.py#L23) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddRuleResponse`](wecom_py/models/corp_group/rule.py#L60) | `POST /cgi-bin/corpgroup/rule/add_rule` |
| [删除对接规则](https://developer.work.weixin.qq.com/document/path/95632) | [`corp_group.rule.delete_rule`](wecom_py/api/corp_group/rule.py#L49) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/corpgroup/rule/delete_rule` |
| [获取对接规则详情](https://developer.work.weixin.qq.com/document/path/95633) | [`corp_group.rule.get_rule_info`](wecom_py/api/corp_group/rule.py#L75) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetRuleInfoResponse`](wecom_py/models/corp_group/rule.py#L94) | `POST /cgi-bin/corpgroup/rule/get_rule_info` |
| [获取对接规则id列表](https://developer.work.weixin.qq.com/document/path/95631) | [`corp_group.rule.list_ids`](wecom_py/api/corp_group/rule.py#L101) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListIdsResponse`](wecom_py/models/corp_group/rule.py#L114) | `POST /cgi-bin/corpgroup/rule/list_ids` |
| [更新对接规则](https://developer.work.weixin.qq.com/document/path/95635) | [`corp_group.rule.modify_rule`](wecom_py/api/corp_group/rule.py#L126) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/corpgroup/rule/modify_rule` |

### ai_bot

[ai_bot（7）](#ai_bot) · [topic（12）](#ai_bottopic)

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [查询群聊同步开关](https://developer.work.weixin.qq.com/document/path/101948) | [`ai_bot.get_compat_sync`](wecom_py/api/ai_bot/ai_bot.py#L25) | 机器人 | 智能机器人 | [`GetCompatSyncResponse`](wecom_py/models/ai_bot/ai_bot.py#L48) | `GET /cgi-bin/aibot/get_compat_sync` |
| [获取调用凭证](https://developer.work.weixin.qq.com/document/path/101910) | [`ai_bot.get_token`](wecom_py/api/ai_bot/ai_bot.py#L46) | 机器人签名 | 智能机器人 | [`BotTokenResponse`](wecom_py/models/credentials.py#L151) | `POST /cgi-bin/aibot/get_token` |
| [使用响应码主动回复机器人消息](https://developer.work.weixin.qq.com/document/path/101138) | [`ai_bot.reply`](wecom_py/api/ai_bot/ai_bot.py#L69) | response_code | 智能机器人 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/aibot/response` |
| [修改群聊同步开关](https://developer.work.weixin.qq.com/document/path/101948) | [`ai_bot.set_compat_sync`](wecom_py/api/ai_bot/ai_bot.py#L106) | 机器人 | 智能机器人 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/aibot/set_compat_sync` |
| [上传分片](https://developer.work.weixin.qq.com/document/path/101917) | [`ai_bot.upload_media_chunk`](wecom_py/api/ai_bot/ai_bot.py#L132) | 机器人 | 智能机器人 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/aibot/upload_media_chunk` |
| [完成上传](https://developer.work.weixin.qq.com/document/path/101917) | [`ai_bot.upload_media_finish`](wecom_py/api/ai_bot/ai_bot.py#L162) | 机器人 | 智能机器人 | [`UploadMediaFinishResponse`](wecom_py/models/ai_bot/ai_bot.py#L92) | `POST /cgi-bin/aibot/upload_media_finish` |
| [上传初始化](https://developer.work.weixin.qq.com/document/path/101917) | [`ai_bot.upload_media_init`](wecom_py/api/ai_bot/ai_bot.py#L190) | 机器人 | 智能机器人 | [`UploadMediaInitResponse`](wecom_py/models/ai_bot/ai_bot.py#L127) | `POST /cgi-bin/aibot/upload_media_init` |

#### ai_bot.topic

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [编辑帖子/评论](https://developer.work.weixin.qq.com/document/path/101924) | [`ai_bot.topic.edit`](wecom_py/api/ai_bot/topic.py#L84) | 机器人 | 智能机器人 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/aibot/topic/edit` |
| [获取聊天记录内容](https://developer.work.weixin.qq.com/document/path/101959) | [`ai_bot.topic.get_chat_record`](wecom_py/api/ai_bot/topic.py#L116) | 机器人 | 智能机器人 | [`GetChatRecordResponse`](wecom_py/models/ai_bot/topic.py#L111) | `POST /cgi-bin/aibot/topic/get_chat_record` |
| [获取帖子列表（被 @ 后）](https://developer.work.weixin.qq.com/document/path/101913)、[获取全部内容](https://developer.work.weixin.qq.com/document/path/101922) | [`ai_bot.topic.get_post_list`](wecom_py/api/ai_bot/topic.py#L147) | 机器人 | 智能机器人 | [`GetPostListResponse`](wecom_py/models/ai_bot/topic.py#L151) | `POST /cgi-bin/aibot/topic/get_post_list` |
| [获取评论列表（被 @ 后）](https://developer.work.weixin.qq.com/document/path/101913)、[获取全部内容](https://developer.work.weixin.qq.com/document/path/101922) | [`ai_bot.topic.get_reply_list`](wecom_py/api/ai_bot/topic.py#L183) | 机器人 | 智能机器人 | [`GetReplyListResponse`](wecom_py/models/ai_bot/topic.py#L191) | `POST /cgi-bin/aibot/topic/get_reply_list` |
| [获取搜索结果详情](https://developer.work.weixin.qq.com/document/path/101923) | [`ai_bot.topic.get_search_result`](wecom_py/api/ai_bot/topic.py#L222) | 机器人 | 智能机器人 | [`GetSearchResultResponse`](wecom_py/models/ai_bot/topic.py#L223) | `POST /cgi-bin/aibot/topic/get_search_result` |
| [获取频道列表](https://developer.work.weixin.qq.com/document/path/101925) | [`ai_bot.topic.get_topic_list`](wecom_py/api/ai_bot/topic.py#L253) | 机器人 | 智能机器人 | [`GetTopicListResponse`](wecom_py/models/ai_bot/topic.py#L255) | `POST /cgi-bin/aibot/topic/get_topic_list` |
| [获取频道成员列表](https://developer.work.weixin.qq.com/document/path/101925) | [`ai_bot.topic.get_topic_member_list`](wecom_py/api/ai_bot/topic.py#L292) | 机器人 | 智能机器人 | [`GetTopicMemberListResponse`](wecom_py/models/ai_bot/topic.py#L287) | `POST /cgi-bin/aibot/topic/get_topic_member_list` |
| [添加或取消表情（被 @ 后）](https://developer.work.weixin.qq.com/document/path/101915)、[主动发布](https://developer.work.weixin.qq.com/document/path/101924) | [`ai_bot.topic.post_emoji`](wecom_py/api/ai_bot/topic.py#L322) | 机器人 | 智能机器人 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/aibot/topic/post_emoji` |
| [撤回帖子/评论](https://developer.work.weixin.qq.com/document/path/101924) | [`ai_bot.topic.recall`](wecom_py/api/ai_bot/topic.py#L353) | 机器人 | 智能机器人 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/aibot/topic/recall` |
| [搜索频道列表](https://developer.work.weixin.qq.com/document/path/101923) | [`ai_bot.topic.search`](wecom_py/api/ai_bot/topic.py#L381) | 机器人 | 智能机器人 | [`SearchResponse`](wecom_py/models/ai_bot/topic.py#L363) | `POST /cgi-bin/aibot/topic/search` |
| [发送帖子](https://developer.work.weixin.qq.com/document/path/101924) | [`ai_bot.topic.send_post`](wecom_py/api/ai_bot/topic.py#L428) | 机器人 | 智能机器人 | [`SendPostResponse`](wecom_py/models/ai_bot/topic.py#L401) | `POST /cgi-bin/aibot/topic/send_post` |
| [发送评论（被 @ 后）](https://developer.work.weixin.qq.com/document/path/101915)、[主动发布](https://developer.work.weixin.qq.com/document/path/101924) | [`ai_bot.topic.send_reply`](wecom_py/api/ai_bot/topic.py#L459) | 机器人 | 智能机器人 | [`SendReplyResponse`](wecom_py/models/ai_bot/topic.py#L435) | `POST /cgi-bin/aibot/topic/send_reply` |

### open_hw

[device（14）](#open_hwdevice) · [model（3）](#open_hwmodel) · [printer（6）](#open_hwprinter)

#### open_hw.device

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取设备身份识别二维码](https://developer.work.weixin.qq.com/document/path/98024) | [`open_hw.device.gen_id_dynamic_qr_code`](wecom_py/api/open_hw/device.py#L39) | 型号 | 型号、设备 | [`GenIdDynamicQrCodeResponse`](wecom_py/models/open_hw/device.py#L93) | `POST /cgi-bin/openhw/device/gen_id_dynamic_qrcode` |
| [获取设备管理二维码](https://developer.work.weixin.qq.com/document/path/98023) | [`open_hw.device.gen_login_qr_code`](wecom_py/api/open_hw/device.py#L68) | 设备 | 设备 | [`GenLoginQrCodeResponse`](wecom_py/models/open_hw/device.py#L121) | `POST /cgi-bin/openhw/device/gen_login_qrcode` |
| [获取设备详情](https://developer.work.weixin.qq.com/document/path/95982) | [`open_hw.device.get_device_detail`](wecom_py/api/open_hw/device.py#L97) | 型号 | 型号、设备 | [`GetDeviceDetailResponse`](wecom_py/models/open_hw/device.py#L147) | `POST /cgi-bin/openhw/device/get_device_detail` |
| [获取设备授权密钥](https://developer.work.weixin.qq.com/document/path/95993) | [`open_hw.device.get_device_secret`](wecom_py/api/open_hw/device.py#L125) | 型号 | 型号、设备 | [`GetDeviceSecretResponse`](wecom_py/models/open_hw/device.py#L350) | `POST /cgi-bin/openhw/get_device_secret` |
| [获取设备调用凭证](https://developer.work.weixin.qq.com/document/path/96022) | [`open_hw.device.get_device_token`](wecom_py/api/open_hw/device.py#L153) | 型号 | 设备 | [`DeviceTokenResponse`](wecom_py/models/credentials.py#L141) | `POST /cgi-bin/openhw/get_device_token` |
| [获取设备中指定成员的信息](https://developer.work.weixin.qq.com/document/path/96037) | [`open_hw.device.get_user_info_by_ids`](wecom_py/api/open_hw/device.py#L177) | 设备 | 设备 | [`GetUserInfoByIdsResponse`](wecom_py/models/open_hw/device.py#L167) | `POST /cgi-bin/openhw/device/get_userinfo_by_ids` |
| [全量获取设备成员列表](https://developer.work.weixin.qq.com/document/path/95984) | [`open_hw.device.get_user_info_by_page`](wecom_py/api/open_hw/device.py#L205) | 设备 | 设备 | [`GetUserInfoByPageResponse`](wecom_py/models/open_hw/device.py#L193) | `POST /cgi-bin/openhw/device/get_userinfo_by_page` |
| [上报门禁通行记录](https://developer.work.weixin.qq.com/document/path/95997) | [`open_hw.device.report_access_data`](wecom_py/api/open_hw/device.py#L235) | 设备 | 设备 | [`ReportAccessDataResponse`](wecom_py/models/open_hw/device.py#L222) | `POST /cgi-bin/openhw/device/report_access_data` |
| [上报成员识别信息变化结果](https://developer.work.weixin.qq.com/document/path/96000) | [`open_hw.device.report_bio_info_result`](wecom_py/api/open_hw/device.py#L263) | 设备 | 设备 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/openhw/device/report_bio_info_result` |
| [上报考勤打卡记录](https://developer.work.weixin.qq.com/document/path/95985) | [`open_hw.device.report_check_in_data`](wecom_py/api/open_hw/device.py#L296) | 设备 | 设备 | [`ReportCheckInDataResponse`](wecom_py/models/open_hw/device.py#L262) | `POST /cgi-bin/openhw/device/report_checkin_data` |
| [更新设备状态](https://developer.work.weixin.qq.com/document/path/95983) | [`open_hw.device.report_device_status`](wecom_py/api/open_hw/device.py#L325) | 设备 | 设备 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/openhw/device/report_device_status` |
| [上报设备固件升级结果](https://developer.work.weixin.qq.com/document/path/95999) | [`open_hw.device.report_firmware_upgrade_result`](wecom_py/api/open_hw/device.py#L356) | 设备 | 设备 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/openhw/device/report_firmware_upgrade_result` |
| [上报远程开门结果](https://developer.work.weixin.qq.com/document/path/96048) | [`open_hw.device.report_remote_open_result`](wecom_py/api/open_hw/device.py#L387) | 设备 | 设备 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/openhw/device/report_remote_open_result` |
| [上报体温检测记录](https://developer.work.weixin.qq.com/document/path/95986) | [`open_hw.device.report_temperature_data`](wecom_py/api/open_hw/device.py#L418) | 设备 | 设备 | [`ReportTemperatureDataResponse`](wecom_py/models/open_hw/device.py#L330) | `POST /cgi-bin/openhw/device/report_temperature_data` |

#### open_hw.model

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取设备型号调用凭证](https://developer.work.weixin.qq.com/document/path/95992) | [`open_hw.model.get_model_token`](wecom_py/api/open_hw/model.py#L15) | 型号 ticket | 型号、设备 | [`ModelTokenResponse`](wecom_py/models/credentials.py#L131) | `POST /cgi-bin/openhw/get_model_token` |
| [录入设备](https://developer.work.weixin.qq.com/document/path/95980) | [`open_hw.model.register_sn`](wecom_py/api/open_hw/model.py#L40) | 型号 | 型号、设备 | [`RegisterSnResponse`](wecom_py/models/open_hw/model.py#L21) | `POST /cgi-bin/openhw/model/register_sn` |
| [删除设备](https://developer.work.weixin.qq.com/document/path/95981) | [`open_hw.model.unregister_sn`](wecom_py/api/open_hw/model.py#L66) | 型号 | 型号、设备 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/openhw/model/unregister_sn` |

#### open_hw.printer

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取打印文件](https://developer.work.weixin.qq.com/document/path/96408) | [`open_hw.printer.get_printer_job_download_url`](wecom_py/api/open_hw/printer.py#L23) | 设备 | 设备 | [`GetPrinterJobDownloadUrlResponse`](wecom_py/models/open_hw/printer.py#L27) | `POST /cgi-bin/openhw/device/get_printer_job_download_url` |
| [获取打印任务列表](https://developer.work.weixin.qq.com/document/path/96407) | [`open_hw.printer.get_printer_job_list`](wecom_py/api/open_hw/printer.py#L53) | 设备 | 设备 | [`GetPrinterJobListResponse`](wecom_py/models/open_hw/printer.py#L63) | `POST /cgi-bin/openhw/device/get_printer_job_list` |
| [上传扫描文件](https://developer.work.weixin.qq.com/document/path/96410) | [`open_hw.printer.push_scan_file`](wecom_py/api/open_hw/printer.py#L87) | 设备 | 设备 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/openhw/device/push_scan_file` |
| [上报打印任务状态](https://developer.work.weixin.qq.com/document/path/96409) | [`open_hw.printer.report_printer_job_status`](wecom_py/api/open_hw/printer.py#L118) | 设备 | 设备 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/openhw/device/report_printer_job_status` |
| [上报打印机状态变更](https://developer.work.weixin.qq.com/document/path/96411) | [`open_hw.printer.report_printer_status`](wecom_py/api/open_hw/printer.py#L155) | 设备 | 设备 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/openhw/device/report_printer_status` |
| [返回转码后的打印文件](https://developer.work.weixin.qq.com/document/path/96412) | [`open_hw.printer.set_printer_job_trans_result`](wecom_py/api/open_hw/printer.py#L190) | 设备 | 设备 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/openhw/device/set_printer_job_trans_result` |

### mini_program

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [用小程序临时登录码换取用户身份和会话密钥](https://developer.work.weixin.qq.com/document/path/91507) | [`mini_program.js_code_to_session`](wecom_py/api/mini_program.py#L18) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`JsCodeToSessionResponse`](wecom_py/models/mini_program.py#L11) | `GET /cgi-bin/miniprogram/jscode2session` |
| [获取下级/下游企业小程序session](https://developer.work.weixin.qq.com/document/path/93355) | [`mini_program.transfer_session`](wecom_py/api/mini_program.py#L43) | 下游企业 | 自建下游、代开发下游 | [`TransferSessionResponse`](wecom_py/models/mini_program.py#L43) | `POST /cgi-bin/miniprogram/transfer_session` |

## 企业与应用管理

### agent

[agent（9）](#agent) · [group（2）](#agentgroup) · [workbench（5）](#agentworkbench)

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [将自建应用转为代开发应用或校验应用归属](https://developer.work.weixin.qq.com/document/path/99617) | [`agent.claim_customized_app`](wecom_py/api/agent/agent.py#L26) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/agent/claim_customized_app` |
| [删除应用](https://developer.work.weixin.qq.com/document/path/92827) | [`agent.delete`](wecom_py/api/agent/agent.py#L53) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/agent/delete` |
| [获取指定的应用详情](https://developer.work.weixin.qq.com/document/path/90227) | [`agent.get`](wecom_py/api/agent/agent.py#L79) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/agent/agent.py#L61) | `GET /cgi-bin/agent/get` |
| [获取应用管理员列表](https://developer.work.weixin.qq.com/document/path/100073) | [`agent.get_admin_list`](wecom_py/api/agent/agent.py#L104) | 企业 | 代开发、授权企业 | [`GetAdminListResponse`](wecom_py/models/agent/agent.py#L31) | `POST /cgi-bin/agent/get_admin_list` |
| [获取应用权限详情](https://developer.work.weixin.qq.com/document/path/99052) | [`agent.get_permissions`](wecom_py/api/agent/agent.py#L131) | 企业 | 代开发、授权企业 | [`GetPermissionsResponse`](wecom_py/models/agent/agent.py#L43) | `POST /cgi-bin/agent/get_permissions` |
| [获取access_token对应的应用列表](https://developer.work.weixin.qq.com/document/path/90227) | [`agent.list`](wecom_py/api/agent/agent.py#L158) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/agent/agent.py#L111) | `GET /cgi-bin/agent/list` |
| [将自建应用关联到代开发应用模板](https://developer.work.weixin.qq.com/document/path/96072) | [`agent.migrate_to_customized_app`](wecom_py/api/agent/agent.py#L178) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/agent/migrate_to_customized_app` |
| [设置应用](https://developer.work.weixin.qq.com/document/path/90228) | [`agent.set`](wecom_py/api/agent/agent.py#L205) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/agent/set` |
| [设置授权应用可见范围](https://developer.work.weixin.qq.com/document/path/90583) | [`agent.set_scope`](wecom_py/api/agent/agent.py#L243) | 注册同步 | 服务商 | [`SetScopeResponse`](wecom_py/models/agent/agent.py#L167) | `POST /cgi-bin/agent/set_scope` |

#### agent.group

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取企业应用分组列表](https://developer.work.weixin.qq.com/document/path/92820) | [`agent.group.list_group`](wecom_py/api/agent/group.py#L14) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListGroupResponse`](wecom_py/models/agent/group.py#L11) | `GET /cgi-bin/agent/list_group` |
| [批量设置分组](https://developer.work.weixin.qq.com/document/path/92820) | [`agent.group.replace_group`](wecom_py/api/agent/group.py#L34) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/agent/replace_group` |

#### agent.workbench

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [批量设置应用在用户工作台展示的数据](https://developer.work.weixin.qq.com/document/path/92535) | [`agent.workbench.batch_set_workbench_data`](wecom_py/api/agent/workbench.py#L23) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/agent/batch_set_workbench_data` |
| [获取应用在用户工作台展示的数据](https://developer.work.weixin.qq.com/document/path/92535) | [`agent.workbench.get_workbench_data`](wecom_py/api/agent/workbench.py#L55) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetWorkbenchDataResponse`](wecom_py/models/agent/workbench.py#L220) | `POST /cgi-bin/agent/get_workbench_data` |
| [获取应用在工作台展示的模版](https://developer.work.weixin.qq.com/document/path/92535) | [`agent.workbench.get_workbench_template`](wecom_py/api/agent/workbench.py#L83) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetWorkbenchTemplateResponse`](wecom_py/models/agent/workbench.py#L160) | `POST /cgi-bin/agent/get_workbench_template` |
| [设置应用在用户工作台展示的数据](https://developer.work.weixin.qq.com/document/path/92535) | [`agent.workbench.set_workbench_data`](wecom_py/api/agent/workbench.py#L110) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/agent/set_workbench_data` |
| [设置应用在工作台展示的模版](https://developer.work.weixin.qq.com/document/path/92535) | [`agent.workbench.set_workbench_template`](wecom_py/api/agent/workbench.py#L145) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/agent/set_workbench_template` |

### corp

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取接口高频调用凭据](https://developer.work.weixin.qq.com/document/path/96168) | [`corp.apply_mass_call_ticket`](wecom_py/api/corp.py#L19) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ApplyMassCallTicketResponse`](wecom_py/models/corp.py#L34) | `GET /cgi-bin/corp/apply_mass_call_ticket` |
| [获取加入企业二维码](https://developer.work.weixin.qq.com/document/path/91714) | [`corp.get_join_qr_code`](wecom_py/api/corp.py#L39) | 企业 | 通讯录同步 | [`GetJoinQrCodeResponse`](wecom_py/models/corp.py#L10) | `GET /cgi-bin/corp/get_join_qrcode` |
| [代开发应用查询迁移状态](https://developer.work.weixin.qq.com/document/path/96518) | [`corp.get_open_id_migration`](wecom_py/api/corp.py#L69) | 企业 | 代开发、授权企业 | [`GetOpenIdMigrationResponse`](wecom_py/models/corp.py#L22) | `POST /cgi-bin/corp/get_openid_migration` |

### contact_rule

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建规则](https://developer.work.weixin.qq.com/document/path/101536) | [`contact_rule.create`](wecom_py/api/contact_rule.py#L21) | 企业 | 通讯录同步 | [`CreateResponse`](wecom_py/models/contact_rule.py#L52) | `POST /cgi-bin/contactrule/create` |
| [删除规则](https://developer.work.weixin.qq.com/document/path/101540) | [`contact_rule.delete`](wecom_py/api/contact_rule.py#L47) | 企业 | 通讯录同步 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/contactrule/delete` |
| [读取规则列表](https://developer.work.weixin.qq.com/document/path/101537) | [`contact_rule.list`](wecom_py/api/contact_rule.py#L73) | 企业 | 通讯录同步 | [`ListResponse`](wecom_py/models/contact_rule.py#L74) | `POST /cgi-bin/contactrule/list` |
| [修改规则](https://developer.work.weixin.qq.com/document/path/101539) | [`contact_rule.update`](wecom_py/api/contact_rule.py#L98) | 企业 | 通讯录同步 | [`UpdateResponse`](wecom_py/models/contact_rule.py#L94) | `POST /cgi-bin/contactrule/update` |

### id_convert

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [申请群ID的升级](https://developer.work.weixin.qq.com/document/path/99601) | [`id_convert.apply_to_upgrade_chat_id`](wecom_py/api/id_convert.py#L28) | 企业 | 代开发 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/idconvert/apply_to_upgrade_chatid` |
| [批量转换升级后的客户群 ID](https://developer.work.weixin.qq.com/document/path/99601) | [`id_convert.convert_chat_id`](wecom_py/api/id_convert.py#L58) | 企业 | 代开发 | [`ChatIdResponse`](wecom_py/models/id_convert.py#L90) | `POST /cgi-bin/idconvert/chatid` |
| [客户标签ID的转换](https://developer.work.weixin.qq.com/document/path/96169) | [`id_convert.convert_external_tag_id`](wecom_py/api/id_convert.py#L86) | 企业 | 代开发、授权企业 | [`ExternalTagIdResponse`](wecom_py/models/id_convert.py#L165) | `POST /cgi-bin/idconvert/external_tagid` |
| [微信客服ID的转换](https://developer.work.weixin.qq.com/document/path/97064) | [`id_convert.convert_open_kf_id`](wecom_py/api/id_convert.py#L117) | 企业 | 代开发、授权企业 | [`OpenKfIdResponse`](wecom_py/models/id_convert.py#L207) | `POST /cgi-bin/idconvert/open_kfid` |
| [tmp_external_userid的转换](https://developer.work.weixin.qq.com/document/path/98729) | [`id_convert.convert_tmp_external_user_id`](wecom_py/api/id_convert.py#L145) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ConvertTmpExternalUserIdResponse`](wecom_py/models/id_convert.py#L121) | `POST /cgi-bin/idconvert/convert_tmp_external_userid` |
| [external_userid查询pending_id](https://developer.work.weixin.qq.com/document/path/95900) | [`id_convert.external_user_id_to_pending_id`](wecom_py/api/id_convert.py#L175) | 企业 | 代开发、授权企业 | [`ExternalUserIdToPendingIdResponse`](wecom_py/models/id_convert.py#L58) | `POST /cgi-bin/idconvert/batch/external_userid_to_pending_id` |
| [unionid转换为第三方external_userid](https://developer.work.weixin.qq.com/document/path/95900) | [`id_convert.union_id_to_external_user_id`](wecom_py/api/id_convert.py#L207) | 企业 | 代开发、授权企业 | [`UnionIdToExternalUserIdResponse`](wecom_py/models/id_convert.py#L239) | `POST /cgi-bin/idconvert/unionid_to_external_userid` |
| [为代开发模板新授权的企业升级群 ID](https://developer.work.weixin.qq.com/document/path/99601) | [`id_convert.upgrade_chat_id_for_new_corp`](wecom_py/api/id_convert.py#L240) | 套件 | 套件、授权企业 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/idconvert/upgrade_chatid_for_new_corp` |

### tag

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [增加标签成员](https://developer.work.weixin.qq.com/document/path/90214) | [`tag.add_tag_users`](wecom_py/api/tag.py#L29) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游、通讯录同步 | [`TagUsersResponse`](wecom_py/models/tag.py#L106) | `POST /cgi-bin/tag/addtagusers` |
| [创建标签](https://developer.work.weixin.qq.com/document/path/90210) | [`tag.create`](wecom_py/api/tag.py#L73) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游、通讯录同步 | [`CreateResponse`](wecom_py/models/tag.py#L38) | `POST /cgi-bin/tag/create` |
| [删除标签成员](https://developer.work.weixin.qq.com/document/path/90215) | [`tag.del_tag_users`](wecom_py/api/tag.py#L141) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游、通讯录同步 | [`TagUsersResponse`](wecom_py/models/tag.py#L106) | `POST /cgi-bin/tag/deltagusers` |
| [删除标签](https://developer.work.weixin.qq.com/document/path/90212) | [`tag.delete`](wecom_py/api/tag.py#L108) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游、通讯录同步 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/tag/delete` |
| [获取标签成员](https://developer.work.weixin.qq.com/document/path/90213) | [`tag.get`](wecom_py/api/tag.py#L186) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游、通讯录同步 | [`GetResponse`](wecom_py/models/tag.py#L64) | `GET /cgi-bin/tag/get` |
| [获取标签列表](https://developer.work.weixin.qq.com/document/path/90216) | [`tag.list`](wecom_py/api/tag.py#L220) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游、通讯录同步 | [`ListResponse`](wecom_py/models/tag.py#L82) | `GET /cgi-bin/tag/list` |
| [更新标签名字](https://developer.work.weixin.qq.com/document/path/90211) | [`tag.update`](wecom_py/api/tag.py#L249) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游、通讯录同步 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/tag/update` |

### menu

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建菜单](https://developer.work.weixin.qq.com/document/path/90231) | [`menu.create`](wecom_py/api/menu.py#L17) | 企业 | 自建、代开发、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/menu/create` |
| [删除菜单](https://developer.work.weixin.qq.com/document/path/90233) | [`menu.delete`](wecom_py/api/menu.py#L47) | 企业 | 自建、代开发、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/menu/delete` |
| [获取菜单](https://developer.work.weixin.qq.com/document/path/90232) | [`menu.get`](wecom_py/api/menu.py#L74) | 企业 | 自建、代开发、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/menu.py#L121) | `GET /cgi-bin/menu/get` |

## 客户联系与客服

### external_contact

[contact_way（6）](#external_contactcontact_way) · [customer（18）](#external_contactcustomer) · [customer_acquisition（12）](#external_contactcustomer_acquisition) · [customer_strategy（6）](#external_contactcustomer_strategy) · [group_chat（13）](#external_contactgroup_chat) · [group_message（6）](#external_contactgroup_message) · [group_welcome_template（4）](#external_contactgroup_welcome_template) · [intercept_rule（5）](#external_contactintercept_rule) · [moment（8）](#external_contactmoment) · [moment_strategy（6）](#external_contactmoment_strategy) · [product（5）](#external_contactproduct) · [resigned（2）](#external_contactresigned) · [tag（9）](#external_contacttag)

#### external_contact.contact_way

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [配置客户联系「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) | [`external_contact.contact_way.add_contact_way`](wecom_py/api/external_contact/contact_way.py#L26) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddContactWayResponse`](wecom_py/models/external_contact/contact_way.py#L71) | `POST /cgi-bin/externalcontact/add_contact_way` |
| [结束临时会话](https://developer.work.weixin.qq.com/document/path/92228) | [`external_contact.contact_way.close_temp_chat`](wecom_py/api/external_contact/contact_way.py#L75) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/close_temp_chat` |
| [删除企业已配置的「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) | [`external_contact.contact_way.del_contact_way`](wecom_py/api/external_contact/contact_way.py#L101) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/del_contact_way` |
| [获取企业已配置的「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) | [`external_contact.contact_way.get_contact_way`](wecom_py/api/external_contact/contact_way.py#L126) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetContactWayResponse`](wecom_py/models/external_contact/contact_way.py#L117) | `POST /cgi-bin/externalcontact/get_contact_way` |
| [获取企业已配置的「联系我」列表](https://developer.work.weixin.qq.com/document/path/92228) | [`external_contact.contact_way.list_contact_way`](wecom_py/api/external_contact/contact_way.py#L153) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListContactWayResponse`](wecom_py/models/external_contact/contact_way.py#L143) | `POST /cgi-bin/externalcontact/list_contact_way` |
| [更新企业已配置的「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) | [`external_contact.contact_way.update_contact_way`](wecom_py/api/external_contact/contact_way.py#L183) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/update_contact_way` |

#### external_contact.customer

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [批量获取客户详情](https://developer.work.weixin.qq.com/document/path/92994) | [`external_contact.customer.batch_get_by_user`](wecom_py/api/external_contact/customer.py#L50) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetByUserResponse`](wecom_py/models/external_contact/customer.py#L27) | `POST /cgi-bin/externalcontact/batch/get_by_user` |
| [手机号转外部联系人ID](https://developer.work.weixin.qq.com/document/path/92506) | [`external_contact.customer.batch_to_external_user_id`](wecom_py/api/external_contact/customer.py#L77) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchToExternalUserIdResponse`](wecom_py/models/external_contact/customer.py#L56) | `POST /cgi-bin/externalcontact/batch_to_external_userid` |
| [检查用户是否配置了客户联系功能使用权限](https://developer.work.weixin.qq.com/document/path/96312) | [`external_contact.customer.check_follow_user`](wecom_py/api/external_contact/customer.py#L104) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CheckFollowUserResponse`](wecom_py/models/external_contact/customer.py#L80) | `POST /cgi-bin/externalcontact/check_follow_user` |
| [获取已服务的外部联系人](https://developer.work.weixin.qq.com/document/path/99434) | [`external_contact.customer.contact_list`](wecom_py/api/external_contact/customer.py#L132) | 企业 | 自建、自建下游 | [`ContactListResponse`](wecom_py/models/external_contact/customer.py#L104) | `POST /cgi-bin/externalcontact/contact_list` |
| [外部联系人openid转换](https://developer.work.weixin.qq.com/document/path/92323) | [`external_contact.customer.convert_to_open_id`](wecom_py/api/external_contact/customer.py#L161) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ConvertToOpenIdResponse`](wecom_py/models/external_contact/customer.py#L129) | `POST /cgi-bin/externalcontact/convert_to_openid` |
| [将代开发或第三方应用的客户 ID 转为自建应用的客户 ID](https://developer.work.weixin.qq.com/document/path/95884) | [`external_contact.customer.from_service_external_user_id`](wecom_py/api/external_contact/customer.py#L188) | 企业 | 自建、自建下游 | [`FromServiceExternalUserIdResponse`](wecom_py/models/external_contact/customer.py#L153) | `POST /cgi-bin/externalcontact/from_service_external_userid` |
| [获取客户详情](https://developer.work.weixin.qq.com/document/path/92114) | [`external_contact.customer.get`](wecom_py/api/external_contact/customer.py#L221) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/external_contact/customer.py#L199) | `GET /cgi-bin/externalcontact/get` |
| [获取配置了客户联系功能的成员列表](https://developer.work.weixin.qq.com/document/path/92571) | [`external_contact.customer.get_follow_user_list`](wecom_py/api/external_contact/customer.py#L251) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetFollowUserListResponse`](wecom_py/models/external_contact/customer.py#L165) | `GET /cgi-bin/externalcontact/get_follow_user_list` |
| [查询客户的新 external_userid](https://developer.work.weixin.qq.com/document/path/96516) | [`external_contact.customer.get_new_external_user_id`](wecom_py/api/external_contact/customer.py#L271) | 企业 | 代开发、授权企业 | [`GetNewExternalUserIdResponse`](wecom_py/models/external_contact/customer.py#L189) | `POST /cgi-bin/externalcontact/get_new_external_userid` |
| [查询在职成员的客户接替状态](https://developer.work.weixin.qq.com/document/path/94088) | [`external_contact.customer.get_transfer_result`](wecom_py/api/external_contact/customer.py#L302) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`TransferResultResponse`](wecom_py/models/external_contact/customer.py#L396) | `POST /cgi-bin/externalcontact/transfer_result` |
| [获取待分配的离职成员列表](https://developer.work.weixin.qq.com/document/path/92124) | [`external_contact.customer.get_unassigned_list`](wecom_py/api/external_contact/customer.py#L331) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUnassignedListResponse`](wecom_py/models/external_contact/customer.py#L229) | `POST /cgi-bin/externalcontact/get_unassigned_list` |
| [获取「联系客户统计」数据](https://developer.work.weixin.qq.com/document/path/92132) | [`external_contact.customer.get_user_behavior_data`](wecom_py/api/external_contact/customer.py#L360) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserBehaviorDataResponse`](wecom_py/models/external_contact/customer.py#L262) | `POST /cgi-bin/externalcontact/get_user_behavior_data` |
| [获取客户列表](https://developer.work.weixin.qq.com/document/path/92113) | [`external_contact.customer.list`](wecom_py/api/external_contact/customer.py#L391) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/external_contact/customer.py#L272) | `GET /cgi-bin/externalcontact/list` |
| [修改客户备注信息](https://developer.work.weixin.qq.com/document/path/92115) | [`external_contact.customer.remark`](wecom_py/api/external_contact/customer.py#L416) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/remark` |
| [发送新客户欢迎语](https://developer.work.weixin.qq.com/document/path/92137) | [`external_contact.customer.send_welcome_msg`](wecom_py/api/external_contact/customer.py#L447) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/send_welcome_msg` |
| [将代开发应用的客户 ID 转为服务商第三方应用的客户 ID](https://developer.work.weixin.qq.com/document/path/95195) | [`external_contact.customer.to_service_external_user_id`](wecom_py/api/external_contact/customer.py#L480) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ToServiceExternalUserIdResponse`](wecom_py/models/external_contact/customer.py#L330) | `POST /cgi-bin/externalcontact/to_service_external_userid` |
| [离职成员的外部联系人再分配](https://developer.work.weixin.qq.com/document/path/92304) | [`external_contact.customer.transfer`](wecom_py/api/external_contact/customer.py#L507) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/transfer` |
| [分配在职成员的客户](https://developer.work.weixin.qq.com/document/path/92125) | [`external_contact.customer.transfer_customer`](wecom_py/api/external_contact/customer.py#L534) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`TransferCustomerResponse`](wecom_py/models/external_contact/customer.py#L372) | `POST /cgi-bin/externalcontact/transfer_customer` |

#### external_contact.customer_acquisition

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建获客链接](https://developer.work.weixin.qq.com/document/path/97297) | [`external_contact.customer_acquisition.create_link`](wecom_py/api/external_contact/customer_acquisition.py#L35) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateLinkResponse`](wecom_py/models/external_contact/customer_acquisition.py#L47) | `POST /cgi-bin/externalcontact/customer_acquisition/create_link` |
| [生成代支付key](https://developer.work.weixin.qq.com/document/path/99603) | [`external_contact.customer_acquisition.create_once_key`](wecom_py/api/external_contact/customer_acquisition.py#L64) | 企业 | 授权企业 | [`CreateOnceKeyResponse`](wecom_py/models/external_contact/customer_acquisition.py#L69) | `POST /cgi-bin/externalcontact/customer_acquisition/create_once_key` |
| [删除获客链接](https://developer.work.weixin.qq.com/document/path/97297) | [`external_contact.customer_acquisition.delete_link`](wecom_py/api/external_contact/customer_acquisition.py#L95) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/customer_acquisition/delete_link` |
| [获取获客链接详情](https://developer.work.weixin.qq.com/document/path/97297) | [`external_contact.customer_acquisition.get`](wecom_py/api/external_contact/customer_acquisition.py#L120) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/external_contact/customer_acquisition.py#L176) | `POST /cgi-bin/externalcontact/customer_acquisition/get` |
| [获取成员多次收消息详情](https://developer.work.weixin.qq.com/document/path/100130) | [`external_contact.customer_acquisition.get_chat_info`](wecom_py/api/external_contact/customer_acquisition.py#L146) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetChatInfoResponse`](wecom_py/models/external_contact/customer_acquisition.py#L140) | `POST /cgi-bin/externalcontact/customer_acquisition/get_chat_info` |
| [获取组件授权信息](https://developer.work.weixin.qq.com/document/path/99610) | [`external_contact.customer_acquisition.get_comp_auth_info`](wecom_py/api/external_contact/customer_acquisition.py#L171) | 企业 | 授权企业 | [`GetCompAuthInfoResponse`](wecom_py/models/external_contact/customer_acquisition.py#L156) | `POST /cgi-bin/externalcontact/customer_acquisition/get_comp_auth_info` |
| [获取由获客链接添加的客户信息](https://developer.work.weixin.qq.com/document/path/97298) | [`external_contact.customer_acquisition.get_customer`](wecom_py/api/external_contact/customer_acquisition.py#L198) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CustomerResponse`](wecom_py/models/external_contact/customer_acquisition.py#L93) | `POST /cgi-bin/externalcontact/customer_acquisition/customer` |
| [获取客户可建联成员](https://developer.work.weixin.qq.com/document/path/101146) | [`external_contact.customer_acquisition.get_permit`](wecom_py/api/external_contact/customer_acquisition.py#L225) | 企业 | 授权企业 | [`GetPermitResponse`](wecom_py/models/external_contact/customer_acquisition.py#L264) | `GET /cgi-bin/externalcontact/customer_acquisition_app/get_permit` |
| [查询获客助手剩余额度](https://developer.work.weixin.qq.com/document/path/97375) | [`external_contact.customer_acquisition.get_quota`](wecom_py/api/external_contact/customer_acquisition.py#L248) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CustomerAcquisitionQuotaResponse`](wecom_py/models/external_contact/customer_acquisition.py#L283) | `GET /cgi-bin/externalcontact/customer_acquisition_quota` |
| [查询获客链接使用详情](https://developer.work.weixin.qq.com/document/path/97375)、[获客助手组件](https://developer.work.weixin.qq.com/document/path/99483) | [`external_contact.customer_acquisition.get_statistic`](wecom_py/api/external_contact/customer_acquisition.py#L268) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatisticResponse`](wecom_py/models/external_contact/customer_acquisition.py#L230) | `POST /cgi-bin/externalcontact/customer_acquisition/statistic` |
| [获取获客链接列表](https://developer.work.weixin.qq.com/document/path/97297) | [`external_contact.customer_acquisition.list_link`](wecom_py/api/external_contact/customer_acquisition.py#L302) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListLinkResponse`](wecom_py/models/external_contact/customer_acquisition.py#L202) | `POST /cgi-bin/externalcontact/customer_acquisition/list_link` |
| [编辑获客链接](https://developer.work.weixin.qq.com/document/path/97297) | [`external_contact.customer_acquisition.update_link`](wecom_py/api/external_contact/customer_acquisition.py#L328) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/customer_acquisition/update_link` |

#### external_contact.customer_strategy

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建新的规则组](https://developer.work.weixin.qq.com/document/path/94883) | [`external_contact.customer_strategy.create`](wecom_py/api/external_contact/customer_strategy.py#L26) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateResponse`](wecom_py/models/external_contact/customer_strategy.py#L81) | `POST /cgi-bin/externalcontact/customer_strategy/create` |
| [删除规则组](https://developer.work.weixin.qq.com/document/path/94883) | [`external_contact.customer_strategy.del_`](wecom_py/api/external_contact/customer_strategy.py#L56) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/customer_strategy/del` |
| [编辑规则组及其管理范围](https://developer.work.weixin.qq.com/document/path/94883) | [`external_contact.customer_strategy.edit`](wecom_py/api/external_contact/customer_strategy.py#L81) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/customer_strategy/edit` |
| [获取规则组详情](https://developer.work.weixin.qq.com/document/path/94883) | [`external_contact.customer_strategy.get`](wecom_py/api/external_contact/customer_strategy.py#L112) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/external_contact/customer_strategy.py#L159) | `POST /cgi-bin/externalcontact/customer_strategy/get` |
| [获取规则组管理范围](https://developer.work.weixin.qq.com/document/path/94883) | [`external_contact.customer_strategy.get_range`](wecom_py/api/external_contact/customer_strategy.py#L137) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetRangeResponse`](wecom_py/models/external_contact/customer_strategy.py#L145) | `POST /cgi-bin/externalcontact/customer_strategy/get_range` |
| [获取规则组列表](https://developer.work.weixin.qq.com/document/path/94883) | [`external_contact.customer_strategy.list`](wecom_py/api/external_contact/customer_strategy.py#L164) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/external_contact/customer_strategy.py#L181) | `POST /cgi-bin/externalcontact/customer_strategy/list` |

#### external_contact.group_chat

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [配置客户群进群方式](https://developer.work.weixin.qq.com/document/path/92229) | [`external_contact.group_chat.add_join_way`](wecom_py/api/external_contact/group_chat.py#L40) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddJoinWayResponse`](wecom_py/models/external_contact/group_chat.py#L74) | `POST /cgi-bin/externalcontact/groupchat/add_join_way` |
| [删除客户群进群方式配置](https://developer.work.weixin.qq.com/document/path/92229) | [`external_contact.group_chat.del_join_way`](wecom_py/api/external_contact/group_chat.py#L75) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/groupchat/del_join_way` |
| [获取客户群详情](https://developer.work.weixin.qq.com/document/path/92122) | [`external_contact.group_chat.get`](wecom_py/api/external_contact/group_chat.py#L100) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/external_contact/group_chat.py#L150) | `POST /cgi-bin/externalcontact/groupchat/get` |
| [获取客户群进群方式配置](https://developer.work.weixin.qq.com/document/path/92229) | [`external_contact.group_chat.get_join_way`](wecom_py/api/external_contact/group_chat.py#L126) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetJoinWayResponse`](wecom_py/models/external_contact/group_chat.py#L116) | `POST /cgi-bin/externalcontact/groupchat/get_join_way` |
| [查询客户群成员的新 external_userid](https://developer.work.weixin.qq.com/document/path/96516) | [`external_contact.group_chat.get_new_external_user_id`](wecom_py/api/external_contact/group_chat.py#L151) | 企业 | 代开发、授权企业 | [`GetNewExternalUserIdResponse`](wecom_py/models/external_contact/group_chat.py#L140) | `POST /cgi-bin/externalcontact/groupchat/get_new_external_userid` |
| [获取群模板列表](https://developer.work.weixin.qq.com/document/path/92229) | [`external_contact.group_chat.get_room_template_list`](wecom_py/api/external_contact/group_chat.py#L183) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetRoomTemplateListResponse`](wecom_py/models/external_contact/group_chat.py#L172) | `POST /cgi-bin/externalcontact/groupchat/get_room_template_list` |
| [按群主统计客户群数据](https://developer.work.weixin.qq.com/document/path/92133) | [`external_contact.group_chat.get_statistic`](wecom_py/api/external_contact/group_chat.py#L211) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatisticResponse`](wecom_py/models/external_contact/group_chat.py#L288) | `POST /cgi-bin/externalcontact/groupchat/statistic` |
| [按自然日统计客户群数据](https://developer.work.weixin.qq.com/document/path/92133) | [`external_contact.group_chat.get_statistic_group_by_day`](wecom_py/api/external_contact/group_chat.py#L245) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatisticGroupByDayResponse`](wecom_py/models/external_contact/group_chat.py#L278) | `POST /cgi-bin/externalcontact/groupchat/statistic_group_by_day` |
| [获取客户群列表](https://developer.work.weixin.qq.com/document/path/92120) | [`external_contact.group_chat.list`](wecom_py/api/external_contact/group_chat.py#L277) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/external_contact/group_chat.py#L204) | `POST /cgi-bin/externalcontact/groupchat/list` |
| [分配在职成员的客户群](https://developer.work.weixin.qq.com/document/path/95703) | [`external_contact.group_chat.on_job_transfer`](wecom_py/api/external_contact/group_chat.py#L305) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`OnJobTransferResponse`](wecom_py/models/external_contact/group_chat.py#L230) | `POST /cgi-bin/externalcontact/groupchat/onjob_transfer` |
| [客户群opengid转换](https://developer.work.weixin.qq.com/document/path/94822) | [`external_contact.group_chat.open_gid_to_chat_id`](wecom_py/api/external_contact/group_chat.py#L333) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`OpenGidToChatIdResponse`](wecom_py/models/external_contact/group_chat.py#L28) | `POST /cgi-bin/externalcontact/opengid_to_chatid` |
| [分配离职成员的客户群](https://developer.work.weixin.qq.com/document/path/92127) | [`external_contact.group_chat.transfer`](wecom_py/api/external_contact/group_chat.py#L360) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`TransferResponse`](wecom_py/models/external_contact/group_chat.py#L314) | `POST /cgi-bin/externalcontact/groupchat/transfer` |
| [更新客户群进群方式配置](https://developer.work.weixin.qq.com/document/path/92229) | [`external_contact.group_chat.update_join_way`](wecom_py/api/external_contact/group_chat.py#L386) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/groupchat/update_join_way` |

#### external_contact.group_message

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建企业群发](https://developer.work.weixin.qq.com/document/path/92135) | [`external_contact.group_message.add_msg_template`](wecom_py/api/external_contact/group_message.py#L25) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddMsgTemplateResponse`](wecom_py/models/external_contact/group_message.py#L51) | `POST /cgi-bin/externalcontact/add_msg_template` |
| [停止企业群发](https://developer.work.weixin.qq.com/document/path/97611) | [`external_contact.group_message.cancel_group_msg_send`](wecom_py/api/external_contact/group_message.py#L68) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/cancel_groupmsg_send` |
| [获取群发记录列表](https://developer.work.weixin.qq.com/document/path/93338) | [`external_contact.group_message.get_group_msg_list_v2`](wecom_py/api/external_contact/group_message.py#L95) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetGroupMsgListV2Response`](wecom_py/models/external_contact/group_message.py#L99) | `POST /cgi-bin/externalcontact/get_groupmsg_list_v2` |
| [获取企业群发成员执行结果](https://developer.work.weixin.qq.com/document/path/93338) | [`external_contact.group_message.get_group_msg_send_result`](wecom_py/api/external_contact/group_message.py#L134) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetGroupMsgSendResultResponse`](wecom_py/models/external_contact/group_message.py#L130) | `POST /cgi-bin/externalcontact/get_groupmsg_send_result` |
| [获取群发成员发送任务列表](https://developer.work.weixin.qq.com/document/path/93338) | [`external_contact.group_message.get_group_msg_task`](wecom_py/api/external_contact/group_message.py#L164) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetGroupMsgTaskResponse`](wecom_py/models/external_contact/group_message.py#L161) | `POST /cgi-bin/externalcontact/get_groupmsg_task` |
| [提醒成员群发](https://developer.work.weixin.qq.com/document/path/97610) | [`external_contact.group_message.remind_group_msg_send`](wecom_py/api/external_contact/group_message.py#L193) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/remind_groupmsg_send` |

#### external_contact.group_welcome_template

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) | [`external_contact.group_welcome_template.add`](wecom_py/api/external_contact/group_welcome_template.py#L22) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddResponse`](wecom_py/models/external_contact/group_welcome_template.py#L43) | `POST /cgi-bin/externalcontact/group_welcome_template/add` |
| [删除入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) | [`external_contact.group_welcome_template.del_`](wecom_py/api/external_contact/group_welcome_template.py#L54) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/group_welcome_template/del` |
| [编辑入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) | [`external_contact.group_welcome_template.edit`](wecom_py/api/external_contact/group_welcome_template.py#L80) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/group_welcome_template/edit` |
| [获取入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) | [`external_contact.group_welcome_template.get`](wecom_py/api/external_contact/group_welcome_template.py#L112) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/external_contact/group_welcome_template.py#L99) | `POST /cgi-bin/externalcontact/group_welcome_template/get` |

#### external_contact.intercept_rule

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [新建敏感词规则](https://developer.work.weixin.qq.com/document/path/95097) | [`external_contact.intercept_rule.add_intercept_rule`](wecom_py/api/external_contact/intercept_rule.py#L23) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddInterceptRuleResponse`](wecom_py/models/external_contact/intercept_rule.py#L45) | `POST /cgi-bin/externalcontact/add_intercept_rule` |
| [删除敏感词规则](https://developer.work.weixin.qq.com/document/path/95097) | [`external_contact.intercept_rule.del_intercept_rule`](wecom_py/api/external_contact/intercept_rule.py#L60) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/del_intercept_rule` |
| [获取敏感词规则详情](https://developer.work.weixin.qq.com/document/path/95097) | [`external_contact.intercept_rule.get_intercept_rule`](wecom_py/api/external_contact/intercept_rule.py#L87) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetInterceptRuleResponse`](wecom_py/models/external_contact/intercept_rule.py#L85) | `POST /cgi-bin/externalcontact/get_intercept_rule` |
| [获取敏感词规则列表](https://developer.work.weixin.qq.com/document/path/95097) | [`external_contact.intercept_rule.get_intercept_rule_list`](wecom_py/api/external_contact/intercept_rule.py#L114) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetInterceptRuleListResponse`](wecom_py/models/external_contact/intercept_rule.py#L75) | `GET /cgi-bin/externalcontact/get_intercept_rule_list` |
| [修改敏感词规则](https://developer.work.weixin.qq.com/document/path/95097) | [`external_contact.intercept_rule.update_intercept_rule`](wecom_py/api/external_contact/intercept_rule.py#L134) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/update_intercept_rule` |

#### external_contact.moment

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建发表任务](https://developer.work.weixin.qq.com/document/path/95094) | [`external_contact.moment.add_moment_task`](wecom_py/api/external_contact/moment.py#L31) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddMomentTaskResponse`](wecom_py/models/external_contact/moment.py#L43) | `POST /cgi-bin/externalcontact/add_moment_task` |
| [停止发表企业朋友圈](https://developer.work.weixin.qq.com/document/path/97612) | [`external_contact.moment.cancel_moment_task`](wecom_py/api/external_contact/moment.py#L66) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/cancel_moment_task` |
| [获取客户朋友圈的互动数据](https://developer.work.weixin.qq.com/document/path/93333) | [`external_contact.moment.get_moment_comments`](wecom_py/api/external_contact/moment.py#L93) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetMomentCommentsResponse`](wecom_py/models/external_contact/moment.py#L77) | `POST /cgi-bin/externalcontact/get_moment_comments` |
| [获取客户朋友圈发表时选择的可见范围](https://developer.work.weixin.qq.com/document/path/93333) | [`external_contact.moment.get_moment_customer_list`](wecom_py/api/external_contact/moment.py#L121) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetMomentCustomerListResponse`](wecom_py/models/external_contact/moment.py#L105) | `POST /cgi-bin/externalcontact/get_moment_customer_list` |
| [获取企业全部的发表列表](https://developer.work.weixin.qq.com/document/path/93333) | [`external_contact.moment.get_moment_list`](wecom_py/api/external_contact/moment.py#L151) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetMomentListResponse`](wecom_py/models/external_contact/moment.py#L142) | `POST /cgi-bin/externalcontact/get_moment_list` |
| [获取客户朋友圈发表后的可见客户列表](https://developer.work.weixin.qq.com/document/path/93333) | [`external_contact.moment.get_moment_send_result`](wecom_py/api/external_contact/moment.py#L189) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetMomentSendResultResponse`](wecom_py/models/external_contact/moment.py#L173) | `POST /cgi-bin/externalcontact/get_moment_send_result` |
| [获取客户朋友圈企业发表的列表](https://developer.work.weixin.qq.com/document/path/93333) | [`external_contact.moment.get_moment_task`](wecom_py/api/external_contact/moment.py#L219) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetMomentTaskResponse`](wecom_py/models/external_contact/moment.py#L204) | `POST /cgi-bin/externalcontact/get_moment_task` |
| [获取任务创建结果](https://developer.work.weixin.qq.com/document/path/95094) | [`external_contact.moment.get_moment_task_result`](wecom_py/api/external_contact/moment.py#L249) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetMomentTaskResultResponse`](wecom_py/models/external_contact/moment.py#L219) | `GET /cgi-bin/externalcontact/get_moment_task_result` |

#### external_contact.moment_strategy

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建新的规则组](https://developer.work.weixin.qq.com/document/path/94890) | [`external_contact.moment_strategy.create`](wecom_py/api/external_contact/moment_strategy.py#L26) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateResponse`](wecom_py/models/external_contact/moment_strategy.py#L43) | `POST /cgi-bin/externalcontact/moment_strategy/create` |
| [删除规则组](https://developer.work.weixin.qq.com/document/path/94890) | [`external_contact.moment_strategy.del_`](wecom_py/api/external_contact/moment_strategy.py#L54) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/moment_strategy/del` |
| [编辑规则组及其管理范围](https://developer.work.weixin.qq.com/document/path/94890) | [`external_contact.moment_strategy.edit`](wecom_py/api/external_contact/moment_strategy.py#L79) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/moment_strategy/edit` |
| [获取规则组详情](https://developer.work.weixin.qq.com/document/path/94890) | [`external_contact.moment_strategy.get`](wecom_py/api/external_contact/moment_strategy.py#L110) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/external_contact/moment_strategy.py#L121) | `POST /cgi-bin/externalcontact/moment_strategy/get` |
| [获取规则组管理范围](https://developer.work.weixin.qq.com/document/path/94890) | [`external_contact.moment_strategy.get_range`](wecom_py/api/external_contact/moment_strategy.py#L135) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetRangeResponse`](wecom_py/models/external_contact/moment_strategy.py#L107) | `POST /cgi-bin/externalcontact/moment_strategy/get_range` |
| [获取规则组列表](https://developer.work.weixin.qq.com/document/path/94890) | [`external_contact.moment_strategy.list`](wecom_py/api/external_contact/moment_strategy.py#L162) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/external_contact/moment_strategy.py#L143) | `POST /cgi-bin/externalcontact/moment_strategy/list` |

#### external_contact.product

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建商品图册](https://developer.work.weixin.qq.com/document/path/95096) | [`external_contact.product.add_product_album`](wecom_py/api/external_contact/product.py#L24) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddProductAlbumResponse`](wecom_py/models/external_contact/product.py#L45) | `POST /cgi-bin/externalcontact/add_product_album` |
| [删除商品图册](https://developer.work.weixin.qq.com/document/path/95096) | [`external_contact.product.delete_product_album`](wecom_py/api/external_contact/product.py#L54) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/delete_product_album` |
| [获取商品图册](https://developer.work.weixin.qq.com/document/path/95096) | [`external_contact.product.get_product_album`](wecom_py/api/external_contact/product.py#L81) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetProductAlbumResponse`](wecom_py/models/external_contact/product.py#L101) | `POST /cgi-bin/externalcontact/get_product_album` |
| [获取商品图册列表](https://developer.work.weixin.qq.com/document/path/95096) | [`external_contact.product.get_product_album_list`](wecom_py/api/external_contact/product.py#L108) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetProductAlbumListResponse`](wecom_py/models/external_contact/product.py#L87) | `POST /cgi-bin/externalcontact/get_product_album_list` |
| [编辑商品图册](https://developer.work.weixin.qq.com/document/path/95096) | [`external_contact.product.update_product_album`](wecom_py/api/external_contact/product.py#L136) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/update_product_album` |

#### external_contact.resigned

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [查询离职成员的客户接替状态](https://developer.work.weixin.qq.com/document/path/94082) | [`external_contact.resigned.get_transfer_result`](wecom_py/api/external_contact/resigned.py#L48) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`TransferResultResponse`](wecom_py/models/external_contact/resigned.py#L49) | `POST /cgi-bin/externalcontact/resigned/transfer_result` |
| [分配离职成员的客户](https://developer.work.weixin.qq.com/document/path/94081) | [`external_contact.resigned.transfer_customer`](wecom_py/api/external_contact/resigned.py#L18) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`TransferCustomerResponse`](wecom_py/models/external_contact/resigned.py#L25) | `POST /cgi-bin/externalcontact/resigned/transfer_customer` |

#### external_contact.tag

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加班级标签](https://developer.work.weixin.qq.com/document/path/92305)、[添加企业客户标签](https://developer.work.weixin.qq.com/document/path/92117) | [`external_contact.tag.add_corp_tag`](wecom_py/api/external_contact/tag.py#L29) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddCorpTagResponse`](wecom_py/models/external_contact/tag.py#L41) | `POST /cgi-bin/externalcontact/add_corp_tag` |
| [为指定规则组创建企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) | [`external_contact.tag.add_strategy_tag`](wecom_py/api/external_contact/tag.py#L59) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddStrategyTagResponse`](wecom_py/models/external_contact/tag.py#L69) | `POST /cgi-bin/externalcontact/add_strategy_tag` |
| [删除班级标签](https://developer.work.weixin.qq.com/document/path/92305)、[删除企业客户标签](https://developer.work.weixin.qq.com/document/path/92117) | [`external_contact.tag.del_corp_tag`](wecom_py/api/external_contact/tag.py#L90) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/del_corp_tag` |
| [删除指定规则组下的企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) | [`external_contact.tag.del_strategy_tag`](wecom_py/api/external_contact/tag.py#L122) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/del_strategy_tag` |
| [编辑班级标签](https://developer.work.weixin.qq.com/document/path/92305)、[编辑企业客户标签](https://developer.work.weixin.qq.com/document/path/92117) | [`external_contact.tag.edit_corp_tag`](wecom_py/api/external_contact/tag.py#L152) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/edit_corp_tag` |
| [编辑指定规则组下的企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) | [`external_contact.tag.edit_strategy_tag`](wecom_py/api/external_contact/tag.py#L181) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/edit_strategy_tag` |
| [获取班级标签库](https://developer.work.weixin.qq.com/document/path/92305)、[获取企业客户标签库](https://developer.work.weixin.qq.com/document/path/92117) | [`external_contact.tag.get_corp_tag_list`](wecom_py/api/external_contact/tag.py#L210) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetCorpTagListResponse`](wecom_py/models/external_contact/tag.py#L147) | `POST /cgi-bin/externalcontact/get_corp_tag_list` |
| [获取指定规则组下的企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) | [`external_contact.tag.get_strategy_tag_list`](wecom_py/api/external_contact/tag.py#L239) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetStrategyTagListResponse`](wecom_py/models/external_contact/tag.py#L171) | `POST /cgi-bin/externalcontact/get_strategy_tag_list` |
| [编辑客户企业标签](https://developer.work.weixin.qq.com/document/path/92118) | [`external_contact.tag.mark_tag`](wecom_py/api/external_contact/tag.py#L268) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/mark_tag` |

### kf

[account（5）](#kfaccount) · [customer（4）](#kfcustomer) · [knowledge（8）](#kfknowledge) · [message（4）](#kfmessage) · [service_state（2）](#kfservice_state) · [servicer（3）](#kfservicer) · [statistics（3）](#kfstatistics)

#### kf.account

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加客服账号](https://developer.work.weixin.qq.com/document/path/94662) | [`kf.account.add`](wecom_py/api/kf/account.py#L24) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddResponse`](wecom_py/models/kf/account.py#L23) | `POST /cgi-bin/kf/account/add` |
| [获取客服账号链接](https://developer.work.weixin.qq.com/document/path/94751) | [`kf.account.add_contact_way`](wecom_py/api/kf/account.py#L50) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddContactWayResponse`](wecom_py/models/kf/account.py#L93) | `POST /cgi-bin/kf/add_contact_way` |
| [删除客服账号](https://developer.work.weixin.qq.com/document/path/94663) | [`kf.account.del_`](wecom_py/api/kf/account.py#L78) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/kf/account/del` |
| [获取客服账号列表](https://developer.work.weixin.qq.com/document/path/94661) | [`kf.account.list`](wecom_py/api/kf/account.py#L103) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/kf/account.py#L57) | `POST /cgi-bin/kf/account/list` |
| [修改客服账号](https://developer.work.weixin.qq.com/document/path/94664) | [`kf.account.update`](wecom_py/api/kf/account.py#L129) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/kf/account/update` |

#### kf.customer

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取客户基础信息](https://developer.work.weixin.qq.com/document/path/95159) | [`kf.customer.batch_get`](wecom_py/api/kf/customer.py#L20) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchGetResponse`](wecom_py/models/kf/customer.py#L50) | `POST /cgi-bin/kf/customer/batchget` |
| [为客户取消推荐](https://developer.work.weixin.qq.com/document/path/94674) | [`kf.customer.cancel_upgrade_service`](wecom_py/api/kf/customer.py#L48) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/kf/customer/cancel_upgrade_service` |
| [获取配置的专员与客户群](https://developer.work.weixin.qq.com/document/path/94674) | [`kf.customer.get_upgrade_service_config`](wecom_py/api/kf/customer.py#L76) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUpgradeServiceConfigResponse`](wecom_py/models/kf/customer.py#L76) | `GET /cgi-bin/kf/customer/get_upgrade_service_config` |
| [为客户升级为专员或客户群服务](https://developer.work.weixin.qq.com/document/path/94674) | [`kf.customer.upgrade_service`](wecom_py/api/kf/customer.py#L96) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/kf/customer/upgrade_service` |

#### kf.knowledge

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加分组](https://developer.work.weixin.qq.com/document/path/95971) | [`kf.knowledge.add_group`](wecom_py/api/kf/knowledge.py#L30) | 企业 | 自建 | [`AddGroupResponse`](wecom_py/models/kf/knowledge.py#L86) | `POST /cgi-bin/kf/knowledge/add_group` |
| [添加问答](https://developer.work.weixin.qq.com/document/path/95972) | [`kf.knowledge.add_intent`](wecom_py/api/kf/knowledge.py#L57) | 企业 | 自建 | [`AddIntentResponse`](wecom_py/models/kf/knowledge.py#L112) | `POST /cgi-bin/kf/knowledge/add_intent` |
| [删除分组](https://developer.work.weixin.qq.com/document/path/95971) | [`kf.knowledge.del_group`](wecom_py/api/kf/knowledge.py#L87) | 企业 | 自建 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/kf/knowledge/del_group` |
| [删除问答](https://developer.work.weixin.qq.com/document/path/95972) | [`kf.knowledge.del_intent`](wecom_py/api/kf/knowledge.py#L114) | 企业 | 自建 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/kf/knowledge/del_intent` |
| [获取分组列表](https://developer.work.weixin.qq.com/document/path/95971) | [`kf.knowledge.list_group`](wecom_py/api/kf/knowledge.py#L141) | 企业 | 自建 | [`ListGroupResponse`](wecom_py/models/kf/knowledge.py#L156) | `POST /cgi-bin/kf/knowledge/list_group` |
| [获取问答列表](https://developer.work.weixin.qq.com/document/path/95972) | [`kf.knowledge.list_intent`](wecom_py/api/kf/knowledge.py#L170) | 企业 | 自建 | [`ListIntentResponse`](wecom_py/models/kf/knowledge.py#L190) | `POST /cgi-bin/kf/knowledge/list_intent` |
| [修改分组](https://developer.work.weixin.qq.com/document/path/95971) | [`kf.knowledge.mod_group`](wecom_py/api/kf/knowledge.py#L200) | 企业 | 自建 | [`ModGroupResponse`](wecom_py/models/kf/knowledge.py#L218) | `POST /cgi-bin/kf/knowledge/mod_group` |
| [修改问答](https://developer.work.weixin.qq.com/document/path/95972) | [`kf.knowledge.mod_intent`](wecom_py/api/kf/knowledge.py#L228) | 企业 | 自建 | [`ModIntentResponse`](wecom_py/models/kf/knowledge.py#L244) | `POST /cgi-bin/kf/knowledge/mod_intent` |

#### kf.message

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [撤回消息](https://developer.work.weixin.qq.com/document/path/96020) | [`kf.message.recall_msg`](wecom_py/api/kf/message.py#L23) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/kf/recall_msg` |
| [发送消息](https://developer.work.weixin.qq.com/document/path/94744) | [`kf.message.send_msg`](wecom_py/api/kf/message.py#L49) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SendMsgResponse`](wecom_py/models/kf/message.py#L182) | `POST /cgi-bin/kf/send_msg` |
| [发送欢迎语等事件响应消息](https://developer.work.weixin.qq.com/document/path/95122) | [`kf.message.send_msg_on_event`](wecom_py/api/kf/message.py#L92) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SendMsgOnEventResponse`](wecom_py/models/kf/message.py#L172) | `POST /cgi-bin/kf/send_msg_on_event` |
| [接收消息和事件](https://developer.work.weixin.qq.com/document/path/94745) | [`kf.message.sync_msg`](wecom_py/api/kf/message.py#L127) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SyncMsgResponse`](wecom_py/models/kf/message.py#L210) | `POST /cgi-bin/kf/sync_msg` |

#### kf.service_state

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取会话状态](https://developer.work.weixin.qq.com/document/path/94669) | [`kf.service_state.get`](wecom_py/api/kf/service_state.py#L18) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/kf/service_state.py#L23) | `POST /cgi-bin/kf/service_state/get` |
| [变更会话状态](https://developer.work.weixin.qq.com/document/path/94669) | [`kf.service_state.trans`](wecom_py/api/kf/service_state.py#L44) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`TransResponse`](wecom_py/models/kf/service_state.py#L55) | `POST /cgi-bin/kf/service_state/trans` |

#### kf.servicer

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加接待人员](https://developer.work.weixin.qq.com/document/path/94646) | [`kf.servicer.add`](wecom_py/api/kf/servicer.py#L21) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddResponse`](wecom_py/models/kf/servicer.py#L25) | `POST /cgi-bin/kf/servicer/add` |
| [删除接待人员](https://developer.work.weixin.qq.com/document/path/94647) | [`kf.servicer.del_`](wecom_py/api/kf/servicer.py#L55) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`DelResponse`](wecom_py/models/kf/servicer.py#L49) | `POST /cgi-bin/kf/servicer/del` |
| [获取接待人员列表](https://developer.work.weixin.qq.com/document/path/94645) | [`kf.servicer.list`](wecom_py/api/kf/servicer.py#L90) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/kf/servicer.py#L59) | `GET /cgi-bin/kf/servicer/list` |

#### kf.statistics

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取「客户数据统计」企业汇总数据](https://developer.work.weixin.qq.com/document/path/95489) | [`kf.statistics.get_corp_statistic`](wecom_py/api/kf/statistics.py#L20) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetCorpStatisticResponse`](wecom_py/models/kf/statistics.py#L25) | `POST /cgi-bin/kf/get_corp_statistic` |
| [获取「客户数据统计」接待人员明细数据](https://developer.work.weixin.qq.com/document/path/95490) | [`kf.statistics.get_servicer_statistic`](wecom_py/api/kf/statistics.py#L49) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetServicerStatisticResponse`](wecom_py/models/kf/statistics.py#L51) | `POST /cgi-bin/kf/get_servicer_statistic` |
| [获取客服数据统计](https://developer.work.weixin.qq.com/document/path/99367) | [`kf.statistics.get_statistic`](wecom_py/api/kf/statistics.py#L80) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetStatisticResponse`](wecom_py/models/kf/statistics.py#L73) | `POST /cgi-bin/kf/get_statistic` |

### chat_data

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取专区调试模式状态](https://developer.work.weixin.qq.com/document/path/100113) | [`chat_data.check_debug_mode`](wecom_py/api/chat_data.py#L98) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CheckDebugModeResponse`](wecom_py/models/chat_data.py#L89) | `POST /cgi-bin/chatdata/check_debug_mode` |
| [关闭专区调试模式](https://developer.work.weixin.qq.com/document/path/100088) | [`chat_data.close_debug_mode`](wecom_py/api/chat_data.py#L125) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/chatdata/close_debug_mode` |
| [创建专区程序调用任务](https://developer.work.weixin.qq.com/document/path/99966) | [`chat_data.create_async_program_task`](wecom_py/api/chat_data.py#L69) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AsyncProgramTaskResponse`](wecom_py/models/chat_data.py#L69) | `POST /cgi-bin/chatdata/async_program_task` |
| [获取专区程序任务结果](https://developer.work.weixin.qq.com/document/path/99966) | [`chat_data.get_async_program_result`](wecom_py/api/chat_data.py#L42) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AsyncProgramResultResponse`](wecom_py/models/chat_data.py#L39) | `POST /cgi-bin/chatdata/async_program_result` |
| [获取会话存档授权成员列表](https://developer.work.weixin.qq.com/document/path/99962) | [`chat_data.get_auth_user_list`](wecom_py/api/chat_data.py#L150) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetAuthUserListResponse`](wecom_py/models/chat_data.py#L123) | `POST /cgi-bin/chatdata/get_auth_user_list` |
| [获取数据与智能专区授权信息](https://developer.work.weixin.qq.com/document/path/100244) | [`chat_data.get_corp_auth_info`](wecom_py/api/chat_data.py#L178) | 企业 | 代开发、授权企业 | [`GetCorpAuthInfoResponse`](wecom_py/models/chat_data.py#L143) | `POST /cgi-bin/chatdata/get_corp_auth_info` |
| [获取成员会话组件敏感信息隐藏配置](https://developer.work.weixin.qq.com/document/path/100139) | [`chat_data.get_hide_sensitive_info_config`](wecom_py/api/chat_data.py#L205) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetHideSensitiveInfoConfigResponse`](wecom_py/models/chat_data.py#L165) | `POST /cgi-bin/chatdata/get_hide_sensitiveinfo_config` |
| [获取当前日志打印级别](https://developer.work.weixin.qq.com/document/path/100108) | [`chat_data.get_log_level`](wecom_py/api/chat_data.py#L232) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetLogLevelResponse`](wecom_py/models/chat_data.py#L187) | `POST /cgi-bin/chatdata/get_log_level` |
| [开启专区调试模式](https://developer.work.weixin.qq.com/document/path/100087) | [`chat_data.open_debug_mode`](wecom_py/api/chat_data.py#L257) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/chatdata/open_debug_mode` |
| [设置成员会话组件敏感信息隐藏配置](https://developer.work.weixin.qq.com/document/path/100139) | [`chat_data.set_hide_sensitive_info_config`](wecom_py/api/chat_data.py#L283) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/chatdata/set_hide_sensitiveinfo_config` |
| [设置日志打印级别](https://developer.work.weixin.qq.com/document/path/100108) | [`chat_data.set_log_level`](wecom_py/api/chat_data.py#L311) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/chatdata/set_log_level` |
| [设置公钥](https://developer.work.weixin.qq.com/document/path/99961) | [`chat_data.set_public_key`](wecom_py/api/chat_data.py#L337) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/chatdata/set_public_key` |
| [设置专区接收回调事件](https://developer.work.weixin.qq.com/document/path/99963) | [`chat_data.set_receive_callback`](wecom_py/api/chat_data.py#L363) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/chatdata/set_receive_callback` |
| [应用同步调用专区程序](https://developer.work.weixin.qq.com/document/path/99965) | [`chat_data.sync_call_program`](wecom_py/api/chat_data.py#L391) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SyncCallProgramResponse`](wecom_py/models/chat_data.py#L271) | `POST /cgi-bin/chatdata/sync_call_program` |
| [上传临时文件到专区](https://developer.work.weixin.qq.com/document/path/100174) | [`chat_data.upload_media`](wecom_py/api/chat_data.py#L424) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`MediaUploadResponse`](wecom_py/models/multipart.py#L10) | `POST /cgi-bin/chatdata/upload_media` |

### msg_audit

[msg_audit（4）](#msg_audit) · [group_chat（1）](#msg_auditgroup_chat)

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [查询群聊中外部成员的会话存档同意情况](https://developer.work.weixin.qq.com/document/path/91782) | [`msg_audit.check_room_agree`](wecom_py/api/msg_audit/msg_audit.py#L23) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CheckRoomAgreeResponse`](wecom_py/models/msg_audit/msg_audit.py#L38) | `POST /cgi-bin/msgaudit/check_room_agree` |
| [查询单聊中外部成员的会话存档同意情况](https://developer.work.weixin.qq.com/document/path/91782) | [`msg_audit.check_single_agree`](wecom_py/api/msg_audit/msg_audit.py#L50) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CheckSingleAgreeResponse`](wecom_py/models/msg_audit/msg_audit.py#L60) | `POST /cgi-bin/msgaudit/check_single_agree` |
| [获取会话内容存档开启成员列表](https://developer.work.weixin.qq.com/document/path/91614) | [`msg_audit.get_permit_user_list`](wecom_py/api/msg_audit/msg_audit.py#L77) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetPermitUserListResponse`](wecom_py/models/msg_audit/msg_audit.py#L82) | `POST /cgi-bin/msgaudit/get_permit_user_list` |
| [获取会话内容](https://developer.work.weixin.qq.com/document/path/91774) | [`msg_audit.get_robot_info`](wecom_py/api/msg_audit/msg_audit.py#L104) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetRobotInfoResponse`](wecom_py/models/msg_audit/msg_audit.py#L94) | `GET /cgi-bin/msgaudit/get_robot_info` |

#### msg_audit.group_chat

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取会话内容存档内部群信息](https://developer.work.weixin.qq.com/document/path/92951) | [`msg_audit.group_chat.get`](wecom_py/api/msg_audit/group_chat.py#L13) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/msg_audit/group_chat.py#L21) | `POST /cgi-bin/msgaudit/groupchat/get` |

## 办公与行业应用

### oa

[approval（9）](#oaapproval) · [calendar（4）](#oacalendar) · [journal（4）](#oajournal) · [meeting_room（10）](#oameeting_room) · [schedule（7）](#oaschedule) · [vacation（3）](#oavacation)

#### oa.approval

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [提交审批申请](https://developer.work.weixin.qq.com/document/path/91853) | [`oa.approval.apply_event`](wecom_py/api/oa/approval.py#L32) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ApplyEventResponse`](wecom_py/models/oa/approval.py#L313) | `POST /cgi-bin/oa/applyevent` |
| [复制/更新模板到企业](https://developer.work.weixin.qq.com/document/path/92630) | [`oa.approval.copy_template`](wecom_py/api/oa/approval.py#L75) | 企业 | 授权企业 | [`CopyTemplateResponse`](wecom_py/models/oa/approval.py#L148) | `POST /cgi-bin/oa/approval/copytemplate` |
| [创建审批模板](https://developer.work.weixin.qq.com/document/path/97437) | [`oa.approval.create_template`](wecom_py/api/oa/approval.py#L104) | 企业 | 自建、代开发、自建下游、代开发下游 | [`CreateTemplateResponse`](wecom_py/models/oa/approval.py#L173) | `POST /cgi-bin/oa/approval/create_template` |
| [获取审批数据（旧）](https://developer.work.weixin.qq.com/document/path/91530) | [`oa.approval.get_approval_data`](wecom_py/api/oa/approval.py#L135) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetApprovalDataResponse`](wecom_py/models/oa/approval.py#L31) | `POST /cgi-bin/corp/getapprovaldata` |
| [获取审批申请详情](https://developer.work.weixin.qq.com/document/path/91983) | [`oa.approval.get_approval_detail`](wecom_py/api/oa/approval.py#L171) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetApprovalDetailResponse`](wecom_py/models/oa/approval.py#L333) | `POST /cgi-bin/oa/getapprovaldetail` |
| [批量获取审批单号](https://developer.work.weixin.qq.com/document/path/91816) | [`oa.approval.get_approval_info`](wecom_py/api/oa/approval.py#L198) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetApprovalInfoResponse`](wecom_py/models/oa/approval.py#L361) | `POST /cgi-bin/oa/getapprovalinfo` |
| [查询应用审批单的当前状态](https://developer.work.weixin.qq.com/document/path/90269) | [`oa.approval.get_open_approval_data`](wecom_py/api/oa/approval.py#L236) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetOpenApprovalDataResponse`](wecom_py/models/oa/approval.py#L62) | `POST /cgi-bin/corp/getopenapprovaldata` |
| [获取审批模板详情](https://developer.work.weixin.qq.com/document/path/91982) | [`oa.approval.get_template_detail`](wecom_py/api/oa/approval.py#L263) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetTemplateDetailResponse`](wecom_py/models/oa/approval.py#L387) | `POST /cgi-bin/oa/gettemplatedetail` |
| [更新审批模板](https://developer.work.weixin.qq.com/document/path/97438) | [`oa.approval.update_template`](wecom_py/api/oa/approval.py#L291) | 企业 | 自建、代开发、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/oa/approval/update_template` |

#### oa.calendar

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建日历](https://developer.work.weixin.qq.com/document/path/92618) | [`oa.calendar.add`](wecom_py/api/oa/calendar.py#L21) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddResponse`](wecom_py/models/oa/calendar.py#L76) | `POST /cgi-bin/oa/calendar/add` |
| [删除日历](https://developer.work.weixin.qq.com/document/path/92620) | [`oa.calendar.del_`](wecom_py/api/oa/calendar.py#L47) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/oa/calendar/del` |
| [获取日历](https://developer.work.weixin.qq.com/document/path/92621) | [`oa.calendar.get`](wecom_py/api/oa/calendar.py#L72) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/oa/calendar.py#L106) | `POST /cgi-bin/oa/calendar/get` |
| [更新日历](https://developer.work.weixin.qq.com/document/path/92619) | [`oa.calendar.update`](wecom_py/api/oa/calendar.py#L97) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/oa/calendar/update` |

#### oa.journal

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [下载微盘文件](https://developer.work.weixin.qq.com/document/path/98021) | [`oa.journal.download_we_drive_file`](wecom_py/api/oa/journal.py#L22) | 企业 | 自建、自建下游 | [`DownloadWeDriveFileResponse`](wecom_py/models/oa/journal.py#L24) | `POST /cgi-bin/oa/journal/download_wedrive_file` |
| [获取汇报记录详情](https://developer.work.weixin.qq.com/document/path/93394) | [`oa.journal.get_record_detail`](wecom_py/api/oa/journal.py#L56) | 企业 | 自建、自建下游 | [`GetRecordDetailResponse`](wecom_py/models/oa/journal.py#L48) | `POST /cgi-bin/oa/journal/get_record_detail` |
| [批量获取汇报记录单号](https://developer.work.weixin.qq.com/document/path/93393) | [`oa.journal.get_record_list`](wecom_py/api/oa/journal.py#L86) | 企业 | 自建、自建下游 | [`GetRecordListResponse`](wecom_py/models/oa/journal.py#L76) | `POST /cgi-bin/oa/journal/get_record_list` |
| [获取汇报统计数据](https://developer.work.weixin.qq.com/document/path/93395) | [`oa.journal.get_stat_list`](wecom_py/api/oa/journal.py#L126) | 企业 | 自建、自建下游 | [`GetStatListResponse`](wecom_py/models/oa/journal.py#L108) | `POST /cgi-bin/oa/journal/get_stat_list` |

#### oa.meeting_room

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加会议室](https://developer.work.weixin.qq.com/document/path/93619) | [`oa.meeting_room.add`](wecom_py/api/oa/meeting_room.py#L34) | 企业 | 自建 | [`AddResponse`](wecom_py/models/oa/meeting_room.py#L90) | `POST /cgi-bin/oa/meetingroom/add` |
| [预定会议室](https://developer.work.weixin.qq.com/document/path/93620) | [`oa.meeting_room.book`](wecom_py/api/oa/meeting_room.py#L74) | 企业 | 自建 | [`BookResponse`](wecom_py/models/oa/meeting_room.py#L178) | `POST /cgi-bin/oa/meetingroom/book` |
| [通过会议预定会议室](https://developer.work.weixin.qq.com/document/path/93620) | [`oa.meeting_room.book_by_meeting`](wecom_py/api/oa/meeting_room.py#L106) | 企业 | 自建 | [`BookByMeetingResponse`](wecom_py/models/oa/meeting_room.py#L136) | `POST /cgi-bin/oa/meetingroom/book_by_meeting` |
| [通过日程预定会议室](https://developer.work.weixin.qq.com/document/path/93620) | [`oa.meeting_room.book_by_schedule`](wecom_py/api/oa/meeting_room.py#L137) | 企业 | 自建 | [`BookByScheduleResponse`](wecom_py/models/oa/meeting_room.py#L164) | `POST /cgi-bin/oa/meetingroom/book_by_schedule` |
| [取消预定会议室](https://developer.work.weixin.qq.com/document/path/93620) | [`oa.meeting_room.cancel_book`](wecom_py/api/oa/meeting_room.py#L168) | 企业 | 自建 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/oa/meetingroom/cancel_book` |
| [删除会议室](https://developer.work.weixin.qq.com/document/path/93619) | [`oa.meeting_room.del_`](wecom_py/api/oa/meeting_room.py#L197) | 企业 | 自建 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/oa/meetingroom/del` |
| [编辑会议室](https://developer.work.weixin.qq.com/document/path/93619) | [`oa.meeting_room.edit`](wecom_py/api/oa/meeting_room.py#L224) | 企业 | 自建 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/oa/meetingroom/edit` |
| [根据会议室预定ID查询预定详情](https://developer.work.weixin.qq.com/document/path/93620) | [`oa.meeting_room.get_booking_detail`](wecom_py/api/oa/meeting_room.py#L259) | 企业 | 自建 | [`GetResponse`](wecom_py/models/oa/meeting_room.py#L28) | `POST /cgi-bin/oa/meetingroom/bookinfo/get` |
| [查询会议室的预定信息](https://developer.work.weixin.qq.com/document/path/93620) | [`oa.meeting_room.get_booking_info`](wecom_py/api/oa/meeting_room.py#L287) | 企业 | 自建 | [`GetBookingInfoResponse`](wecom_py/models/oa/meeting_room.py#L260) | `POST /cgi-bin/oa/meetingroom/get_booking_info` |
| [查询会议室](https://developer.work.weixin.qq.com/document/path/93619) | [`oa.meeting_room.list`](wecom_py/api/oa/meeting_room.py#L327) | 企业 | 自建 | [`ListResponse`](wecom_py/models/oa/meeting_room.py#L288) | `POST /cgi-bin/oa/meetingroom/list` |

#### oa.schedule

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建日程](https://developer.work.weixin.qq.com/document/path/93648)、[第三方应用](https://developer.work.weixin.qq.com/document/path/93703)、[旧版创建](https://developer.work.weixin.qq.com/document/path/92622) | [`oa.schedule.add`](wecom_py/api/oa/schedule.py#L28) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddResponse`](wecom_py/models/oa/schedule.py#L123) | `POST /cgi-bin/oa/schedule/add` |
| [新增日程参与者](https://developer.work.weixin.qq.com/document/path/97721) | [`oa.schedule.add_attendees`](wecom_py/api/oa/schedule.py#L59) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/oa/schedule/add_attendees` |
| [取消日程](https://developer.work.weixin.qq.com/document/path/92625) | [`oa.schedule.del_`](wecom_py/api/oa/schedule.py#L85) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/oa/schedule/del` |
| [删除日程参与者](https://developer.work.weixin.qq.com/document/path/97722) | [`oa.schedule.del_attendees`](wecom_py/api/oa/schedule.py#L112) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/oa/schedule/del_attendees` |
| [获取日程](https://developer.work.weixin.qq.com/document/path/92624) | [`oa.schedule.get`](wecom_py/api/oa/schedule.py#L138) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/oa/schedule.py#L193) | `POST /cgi-bin/oa/schedule/get` |
| [获取日历下的日程列表](https://developer.work.weixin.qq.com/document/path/92626) | [`oa.schedule.get_by_calendar`](wecom_py/api/oa/schedule.py#L163) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetByCalendarResponse`](wecom_py/models/oa/schedule.py#L183) | `POST /cgi-bin/oa/schedule/get_by_calendar` |
| [覆盖更新已有日程](https://developer.work.weixin.qq.com/document/path/97720)、[重复日程](https://developer.work.weixin.qq.com/document/path/96204)、[旧版更新](https://developer.work.weixin.qq.com/document/path/92623) | [`oa.schedule.update`](wecom_py/api/oa/schedule.py#L192) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdateResponse`](wecom_py/models/oa/schedule.py#L259) | `POST /cgi-bin/oa/schedule/update` |

#### oa.vacation

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取企业假期管理配置](https://developer.work.weixin.qq.com/document/path/93375) | [`oa.vacation.get_corp_conf`](wecom_py/api/oa/vacation.py#L19) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetCorpConfResponse`](wecom_py/models/oa/vacation.py#L12) | `GET /cgi-bin/oa/vacation/getcorpconf` |
| [获取成员假期余额](https://developer.work.weixin.qq.com/document/path/93376) | [`oa.vacation.get_user_vacation_quota`](wecom_py/api/oa/vacation.py#L39) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserVacationQuotaResponse`](wecom_py/models/oa/vacation.py#L32) | `POST /cgi-bin/oa/vacation/getuservacationquota` |
| [修改成员假期余额](https://developer.work.weixin.qq.com/document/path/93377) | [`oa.vacation.set_one_user_quota`](wecom_py/api/oa/vacation.py#L66) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/oa/vacation/setoneuserquota` |

### check_in

[record（5）](#check_inrecord) · [rule（6）](#check_inrule) · [schedule（2）](#check_inschedule) · [user（1）](#check_inuser)

#### check_in.record

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加打卡记录](https://developer.work.weixin.qq.com/document/path/99647) | [`check_in.record.add_check_in_record`](wecom_py/api/check_in/record.py#L23) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/checkin/add_checkin_record` |
| [获取打卡记录数据](https://developer.work.weixin.qq.com/document/path/90262) | [`check_in.record.get_check_in_data`](wecom_py/api/check_in/record.py#L53) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetCheckInDataResponse`](wecom_py/models/check_in/record.py#L126) | `POST /cgi-bin/checkin/getcheckindata` |
| [获取打卡日报数据](https://developer.work.weixin.qq.com/document/path/93374) | [`check_in.record.get_check_in_day_data`](wecom_py/api/check_in/record.py#L90) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetCheckInDayDataResponse`](wecom_py/models/check_in/record.py#L74) | `POST /cgi-bin/checkin/getcheckin_daydata` |
| [获取打卡月报数据](https://developer.work.weixin.qq.com/document/path/93387) | [`check_in.record.get_check_in_month_data`](wecom_py/api/check_in/record.py#L120) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetCheckInMonthDataResponse`](wecom_py/models/check_in/record.py#L98) | `POST /cgi-bin/checkin/getcheckin_monthdata` |
| [为打卡人员补卡](https://developer.work.weixin.qq.com/document/path/95803) | [`check_in.record.punch_correction`](wecom_py/api/check_in/record.py#L149) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/checkin/punch_correction` |

#### check_in.rule

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建打卡规则](https://developer.work.weixin.qq.com/document/path/98041) | [`check_in.rule.add_check_in_option`](wecom_py/api/check_in/rule.py#L23) | 企业 | 自建、代开发、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/checkin/add_checkin_option` |
| [清空打卡规则数组元素](https://developer.work.weixin.qq.com/document/path/98041) | [`check_in.rule.clear_check_in_option_array_field`](wecom_py/api/check_in/rule.py#L54) | 企业 | 自建、代开发、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/checkin/clear_checkin_option_array_field` |
| [删除打卡规则](https://developer.work.weixin.qq.com/document/path/98041) | [`check_in.rule.del_check_in_option`](wecom_py/api/check_in/rule.py#L86) | 企业 | 自建、代开发、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/checkin/del_checkin_option` |
| [获取员工打卡规则](https://developer.work.weixin.qq.com/document/path/90263) | [`check_in.rule.get_check_in_option`](wecom_py/api/check_in/rule.py#L117) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetCheckInOptionResponse`](wecom_py/models/check_in/rule.py#L185) | `POST /cgi-bin/checkin/getcheckinoption` |
| [获取企业所有打卡规则](https://developer.work.weixin.qq.com/document/path/93384) | [`check_in.rule.get_corp_check_in_option`](wecom_py/api/check_in/rule.py#L145) | 企业 | 自建、代开发、自建下游、代开发下游 | [`GetCorpCheckInOptionResponse`](wecom_py/models/check_in/rule.py#L195) | `POST /cgi-bin/checkin/getcorpcheckinoption` |
| [修改打卡规则](https://developer.work.weixin.qq.com/document/path/98041) | [`check_in.rule.update_check_in_option`](wecom_py/api/check_in/rule.py#L174) | 企业 | 自建、代开发、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/checkin/update_checkin_option` |

#### check_in.schedule

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取打卡人员排班信息](https://developer.work.weixin.qq.com/document/path/93380) | [`check_in.schedule.get_check_in_schedule_list`](wecom_py/api/check_in/schedule.py#L18) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetCheckInScheduleListResponse`](wecom_py/models/check_in/schedule.py#L41) | `POST /cgi-bin/checkin/getcheckinschedulist` |
| [为打卡人员排班](https://developer.work.weixin.qq.com/document/path/93385) | [`check_in.schedule.set_check_in_schedule_list`](wecom_py/api/check_in/schedule.py#L53) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/checkin/setcheckinschedulist` |

#### check_in.user

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [录入打卡人员人脸信息](https://developer.work.weixin.qq.com/document/path/93378) | [`check_in.user.add_check_in_user_face`](wecom_py/api/check_in/user.py#L15) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/checkin/addcheckinuserface` |

### hr

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取员工字段配置](https://developer.work.weixin.qq.com/document/path/99131) | [`hr.get_fields`](wecom_py/api/hr.py#L24) | 企业 | 自建、自建下游 | [`StaffFieldsResponse`](wecom_py/models/hr.py#L160) | `GET /cgi-bin/hr/get_fields` |
| [获取员工花名册信息](https://developer.work.weixin.qq.com/document/path/99132) | [`hr.get_staff_info`](wecom_py/api/hr.py#L49) | 企业 | 自建、自建下游 | [`GetStaffInfoResponse`](wecom_py/models/hr.py#L170) | `POST /cgi-bin/hr/get_staff_info` |
| [更新员工花名册信息](https://developer.work.weixin.qq.com/document/path/99133) | [`hr.update_staff_info`](wecom_py/api/hr.py#L96) | 企业 | 自建、自建下游 | [`UpdateStaffInfoResponse`](wecom_py/models/hr.py#L182) | `POST /cgi-bin/hr/update_staff_info` |

### school

[school（6）](#school) · [agent（2）](#schoolagent) · [department（4）](#schooldepartment) · [follow_rule（4）](#schoolfollow_rule) · [living（5）](#schoolliving) · [notification（12）](#schoolnotification) · [parent（7）](#schoolparent) · [payment（2）](#schoolpayment) · [student（7）](#schoolstudent) · [user（4）](#schooluser)

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取创建方式](https://developer.work.weixin.qq.com/document/path/92430) | [`school.get_chat_create_mode`](wecom_py/api/school/school.py#L23) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetChatCreateModeResponse`](wecom_py/models/school/school.py#L11) | `GET /cgi-bin/school/get_chat_create_mode` |
| [获取「老师可查看班级」的模式](https://developer.work.weixin.qq.com/document/path/92652) | [`school.get_teacher_view_mode`](wecom_py/api/school/school.py#L43) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetTeacherViewModeResponse`](wecom_py/models/school/school.py#L24) | `GET /cgi-bin/school/get_teacher_view_mode` |
| [设置家校通讯录自动同步模式](https://developer.work.weixin.qq.com/document/path/92345) | [`school.set_arch_sync_mode`](wecom_py/api/school/school.py#L63) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/school/set_arch_sync_mode` |
| [设置创建方式](https://developer.work.weixin.qq.com/document/path/92430) | [`school.set_chat_create_mode`](wecom_py/api/school/school.py#L91) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/school/set_chat_create_mode` |
| [设置「老师可查看班级」的模式](https://developer.work.weixin.qq.com/document/path/92652) | [`school.set_teacher_view_mode`](wecom_py/api/school/school.py#L118) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/school/set_teacher_view_mode` |
| [修改自动升年级的配置](https://developer.work.weixin.qq.com/document/path/92949) | [`school.set_upgrade_info`](wecom_py/api/school/school.py#L145) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SetUpgradeInfoResponse`](wecom_py/models/school/school.py#L78) | `POST /cgi-bin/school/set_upgrade_info` |

#### school.agent

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取可使用的家长范围](https://developer.work.weixin.qq.com/document/path/94895) | [`school.agent.get_allow_scope`](wecom_py/api/school/agent.py#L20) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetAllowScopeResponse`](wecom_py/models/school/agent.py#L11) | `GET /cgi-bin/school/agent/get_allow_scope` |
| [设置家长可使用的应用](https://developer.work.weixin.qq.com/document/path/92822) | [`school.agent.set_parent_visible_agent`](wecom_py/api/school/agent.py#L45) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SetParentVisibleAgentResponse`](wecom_py/models/school/agent.py#L35) | `POST /cgi-bin/school/set_parent_visible_agent` |

#### school.department

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建部门](https://developer.work.weixin.qq.com/document/path/92340) | [`school.department.create`](wecom_py/api/school/department.py#L23) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateResponse`](wecom_py/models/school/department.py#L52) | `POST /cgi-bin/school/department/create` |
| [删除部门](https://developer.work.weixin.qq.com/document/path/92342) | [`school.department.delete`](wecom_py/api/school/department.py#L57) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/school/department/delete` |
| [获取部门列表](https://developer.work.weixin.qq.com/document/path/92343) | [`school.department.list`](wecom_py/api/school/department.py#L83) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/school/department.py#L62) | `GET /cgi-bin/school/department/list` |
| [更新部门](https://developer.work.weixin.qq.com/document/path/92341) | [`school.department.update`](wecom_py/api/school/department.py#L108) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/school/department/update` |

#### school.follow_rule

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加规则配置](https://developer.work.weixin.qq.com/document/path/92289) | [`school.follow_rule.add_follow_rule`](wecom_py/api/school/follow_rule.py#L20) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddFollowRuleResponse`](wecom_py/models/school/follow_rule.py#L23) | `POST /cgi-bin/externalcontact/add_follow_rule` |
| [删除规则配置](https://developer.work.weixin.qq.com/document/path/92289) | [`school.follow_rule.del_follow_rule`](wecom_py/api/school/follow_rule.py#L48) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/del_follow_rule` |
| [编辑规则配置](https://developer.work.weixin.qq.com/document/path/92289) | [`school.follow_rule.edit_follow_rule`](wecom_py/api/school/follow_rule.py#L73) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/edit_follow_rule` |
| [获取家长可添加老师的规则配置](https://developer.work.weixin.qq.com/document/path/92289) | [`school.follow_rule.list_follow_rule`](wecom_py/api/school/follow_rule.py#L100) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListFollowRuleResponse`](wecom_py/models/school/follow_rule.py#L57) | `GET /cgi-bin/externalcontact/list_follow_rule` |

#### school.living

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取直播详情](https://developer.work.weixin.qq.com/document/path/93740) | [`school.living.get_living_info`](wecom_py/api/school/living.py#L26) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetLivingInfoResponse`](wecom_py/models/school/living.py#L11) | `GET /cgi-bin/school/living/get_living_info` |
| [获取未观看直播统计](https://developer.work.weixin.qq.com/document/path/93742) | [`school.living.get_unwatch_stat`](wecom_py/api/school/living.py#L51) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUnwatchStatResponse`](wecom_py/models/school/living.py#L33) | `POST /cgi-bin/school/living/get_unwatch_stat` |
| [获取未观看直播统计V2](https://developer.work.weixin.qq.com/document/path/95795) | [`school.living.get_unwatch_stat_v2`](wecom_py/api/school/living.py#L79) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUnwatchStatV2Response`](wecom_py/models/school/living.py#L62) | `POST /cgi-bin/school/living/get_unwatch_stat_v2` |
| [获取观看直播统计](https://developer.work.weixin.qq.com/document/path/93741) | [`school.living.get_watch_stat`](wecom_py/api/school/living.py#L107) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetWatchStatResponse`](wecom_py/models/school/living.py#L91) | `POST /cgi-bin/school/living/get_watch_stat` |
| [获取观看直播统计V2](https://developer.work.weixin.qq.com/document/path/95793) | [`school.living.get_watch_stat_v2`](wecom_py/api/school/living.py#L135) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetWatchStatV2Response`](wecom_py/models/school/living.py#L120) | `POST /cgi-bin/school/living/get_watch_stat_v2` |

#### school.notification

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [批量导入学校通知的家长名单](https://developer.work.weixin.qq.com/document/path/92310) | [`school.notification.add_pending_subsciber`](wecom_py/api/school/notification.py#L33) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddPendingSubsciberResponse`](wecom_py/models/school/notification.py#L34) | `POST /cgi-bin/externalcontact/add_pending_subsciber` |
| [批量删除学校通知的家长导入记录](https://developer.work.weixin.qq.com/document/path/92310) | [`school.notification.del_pending_subsciber`](wecom_py/api/school/notification.py#L60) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/del_pending_subsciber` |
| [编辑已关注「学校通知」的家长](https://developer.work.weixin.qq.com/document/path/92308) | [`school.notification.edit_subscriber`](wecom_py/api/school/notification.py#L87) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/edit_subscriber` |
| [查询学校通知的家长导入记录](https://developer.work.weixin.qq.com/document/path/92310) | [`school.notification.get_pending_subsciber`](wecom_py/api/school/notification.py#L115) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetPendingSubsciberResponse`](wecom_py/models/school/notification.py#L72) | `POST /cgi-bin/externalcontact/get_pending_subsciber` |
| [获取关注「学校通知」的模式](https://developer.work.weixin.qq.com/document/path/92318) | [`school.notification.get_subscribe_mode`](wecom_py/api/school/notification.py#L142) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetSubscribeModeResponse`](wecom_py/models/school/notification.py#L82) | `GET /cgi-bin/externalcontact/get_subscribe_mode` |
| [获取「学校通知」二维码](https://developer.work.weixin.qq.com/document/path/92320) | [`school.notification.get_subscribe_qr_code`](wecom_py/api/school/notification.py#L162) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetSubscribeQrCodeResponse`](wecom_py/models/school/notification.py#L94) | `GET /cgi-bin/externalcontact/get_subscribe_qr_code` |
| [获取学校通知的已导入家长列表](https://developer.work.weixin.qq.com/document/path/92310) | [`school.notification.list_pending_subsciber`](wecom_py/api/school/notification.py#L182) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListPendingSubsciberResponse`](wecom_py/models/school/notification.py#L126) | `POST /cgi-bin/externalcontact/list_pending_subsciber` |
| [获取已关注「学校通知」的家长列表](https://developer.work.weixin.qq.com/document/path/92288) | [`school.notification.list_subscriber`](wecom_py/api/school/notification.py#L210) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListSubscriberResponse`](wecom_py/models/school/notification.py#L154) | `POST /cgi-bin/externalcontact/list_subscriber` |
| [移除已关注「学校通知」的家长](https://developer.work.weixin.qq.com/document/path/92309) | [`school.notification.remove_subscriber`](wecom_py/api/school/notification.py#L239) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/remove_subscriber` |
| [发送「学校通知」](https://developer.work.weixin.qq.com/document/path/91609) | [`school.notification.send`](wecom_py/api/school/notification.py#L266) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SendResponse`](wecom_py/models/school/notification.py#L242) | `POST /cgi-bin/externalcontact/message/send` |
| [设置关注「学校通知」的模式](https://developer.work.weixin.qq.com/document/path/92318) | [`school.notification.set_subscribe_mode`](wecom_py/api/school/notification.py#L315) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/set_subscribe_mode` |
| [修改学校通知的家长导入记录](https://developer.work.weixin.qq.com/document/path/92310) | [`school.notification.update_pending_subsciber`](wecom_py/api/school/notification.py#L342) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalcontact/update_pending_subsciber` |

#### school.parent

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [批量创建家长](https://developer.work.weixin.qq.com/document/path/92334) | [`school.parent.batch_create_parent`](wecom_py/api/school/parent.py#L26) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchCreateParentResponse`](wecom_py/models/school/parent.py#L56) | `POST /cgi-bin/school/user/batch_create_parent` |
| [批量删除家长](https://developer.work.weixin.qq.com/document/path/92335) | [`school.parent.batch_delete_parent`](wecom_py/api/school/parent.py#L53) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchDeleteParentResponse`](wecom_py/models/school/parent.py#L78) | `POST /cgi-bin/school/user/batch_delete_parent` |
| [批量更新家长](https://developer.work.weixin.qq.com/document/path/92336) | [`school.parent.batch_update_parent`](wecom_py/api/school/parent.py#L80) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchUpdateParentResponse`](wecom_py/models/school/parent.py#L98) | `POST /cgi-bin/school/user/batch_update_parent` |
| [创建家长](https://developer.work.weixin.qq.com/document/path/92331) | [`school.parent.create_parent`](wecom_py/api/school/parent.py#L107) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/school/user/create_parent` |
| [删除家长](https://developer.work.weixin.qq.com/document/path/92332) | [`school.parent.delete_parent`](wecom_py/api/school/parent.py#L138) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/school/user/delete_parent` |
| [获取部门家长详情](https://developer.work.weixin.qq.com/document/path/92446) | [`school.parent.list_parent`](wecom_py/api/school/parent.py#L163) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListParentResponse`](wecom_py/models/school/parent.py#L126) | `GET /cgi-bin/school/user/list_parent` |
| [更新家长](https://developer.work.weixin.qq.com/document/path/92333) | [`school.parent.update_parent`](wecom_py/api/school/parent.py#L188) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/school/user/update_parent` |

#### school.payment

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取学生付款结果](https://developer.work.weixin.qq.com/document/path/94470) | [`school.payment.get_payment_result`](wecom_py/api/school/payment.py#L18) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetPaymentResultResponse`](wecom_py/models/school/payment.py#L21) | `POST /cgi-bin/school/get_payment_result` |
| [获取订单详情](https://developer.work.weixin.qq.com/document/path/94471) | [`school.payment.get_trade`](wecom_py/api/school/payment.py#L45) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetTradeResponse`](wecom_py/models/school/payment.py#L49) | `POST /cgi-bin/school/get_trade` |

#### school.student

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [批量创建学生](https://developer.work.weixin.qq.com/document/path/92328) | [`school.student.batch_create_student`](wecom_py/api/school/student.py#L26) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchCreateStudentResponse`](wecom_py/models/school/student.py#L46) | `POST /cgi-bin/school/user/batch_create_student` |
| [批量删除学生](https://developer.work.weixin.qq.com/document/path/92329) | [`school.student.batch_delete_student`](wecom_py/api/school/student.py#L53) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchDeleteStudentResponse`](wecom_py/models/school/student.py#L68) | `POST /cgi-bin/school/user/batch_delete_student` |
| [批量更新学生](https://developer.work.weixin.qq.com/document/path/92330) | [`school.student.batch_update_student`](wecom_py/api/school/student.py#L80) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchUpdateStudentResponse`](wecom_py/models/school/student.py#L88) | `POST /cgi-bin/school/user/batch_update_student` |
| [创建学生](https://developer.work.weixin.qq.com/document/path/92325) | [`school.student.create_student`](wecom_py/api/school/student.py#L107) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/school/user/create_student` |
| [删除学生](https://developer.work.weixin.qq.com/document/path/92326) | [`school.student.delete_student`](wecom_py/api/school/student.py#L139) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `GET /cgi-bin/school/user/delete_student` |
| [获取部门学生详情](https://developer.work.weixin.qq.com/document/path/92338) | [`school.student.list`](wecom_py/api/school/student.py#L164) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/school/student.py#L118) | `GET /cgi-bin/school/user/list` |
| [更新学生](https://developer.work.weixin.qq.com/document/path/92327) | [`school.student.update_student`](wecom_py/api/school/student.py#L189) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/school/user/update_student` |

#### school.user

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [读取学生或家长](https://developer.work.weixin.qq.com/document/path/92337) | [`school.user.get`](wecom_py/api/school/user.py#L23) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/school/user.py#L55) | `GET /cgi-bin/school/user/get` |
| [获取企业成员健康码](https://developer.work.weixin.qq.com/document/path/96794) | [`school.user.get_health_qr_code`](wecom_py/api/school/user.py#L48) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetHealthQrCodeResponse`](wecom_py/models/school/user.py#L45) | `POST /cgi-bin/school/user/get_health_qrcode` |
| [获取企业成员健康信息](https://developer.work.weixin.qq.com/document/path/96793) | [`school.user.get_teacher_customize_health_info`](wecom_py/api/school/user.py#L76) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetTeacherCustomizeHealthInfoResponse`](wecom_py/models/school/user.py#L89) | `POST /cgi-bin/school/user/get_teacher_customize_health_info` |
| [获取家校访问用户身份](https://developer.work.weixin.qq.com/document/path/95791) | [`school.user.get_user_info`](wecom_py/api/school/user.py#L105) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserInfoResponse`](wecom_py/models/school/user.py#L11) | `GET /cgi-bin/school/getuserinfo` |

### health

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取健康上报使用统计](https://developer.work.weixin.qq.com/document/path/93676) | [`health.get_health_report_stat`](wecom_py/api/health.py#L23) | 企业 | 自建、自建下游 | [`GetHealthReportStatResponse`](wecom_py/models/health.py#L21) | `POST /cgi-bin/health/get_health_report_stat` |
| [获取用户填写答案](https://developer.work.weixin.qq.com/document/path/93679) | [`health.get_report_answer`](wecom_py/api/health.py#L53) | 企业 | 自建、自建下游 | [`GetReportAnswerResponse`](wecom_py/models/health.py#L49) | `POST /cgi-bin/health/get_report_answer` |
| [获取健康上报任务ID列表](https://developer.work.weixin.qq.com/document/path/93677) | [`health.get_report_job_ids`](wecom_py/api/health.py#L117) | 企业 | 自建、自建下游 | [`GetReportJobIdsResponse`](wecom_py/models/health.py#L93) | `POST /cgi-bin/health/get_report_jobids` |
| [获取健康上报任务详情](https://developer.work.weixin.qq.com/document/path/93678) | [`health.get_report_job_info`](wecom_py/api/health.py#L86) | 企业 | 自建、自建下游 | [`GetReportJobInfoResponse`](wecom_py/models/health.py#L71) | `POST /cgi-bin/health/get_report_job_info` |

### report

[grid（9）](#reportgrid) · [patrol（6）](#reportpatrol) · [resident（6）](#reportresident)

#### report.grid

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加网格](https://developer.work.weixin.qq.com/document/path/94478) | [`report.grid.add`](wecom_py/api/report/grid.py#L30) | 企业 | 自建、代开发、自建下游、代开发下游 | [`AddResponse`](wecom_py/models/report/grid.py#L52) | `POST /cgi-bin/report/grid/add` |
| [添加事件类别](https://developer.work.weixin.qq.com/document/path/94536) | [`report.grid.add_cata`](wecom_py/api/report/grid.py#L61) | 企业 | 自建、代开发、自建下游、代开发下游 | [`AddCataResponse`](wecom_py/models/report/grid.py#L42) | `POST /cgi-bin/report/grid/add_cata` |
| [删除网格](https://developer.work.weixin.qq.com/document/path/94480) | [`report.grid.delete`](wecom_py/api/report/grid.py#L97) | 企业 | 自建、代开发、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/report/grid/delete` |
| [删除事件类别](https://developer.work.weixin.qq.com/document/path/94538) | [`report.grid.delete_cata`](wecom_py/api/report/grid.py#L125) | 企业 | 自建、代开发、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/report/grid/delete_cata` |
| [获取用户负责及参与的网格列表](https://developer.work.weixin.qq.com/document/path/94482) | [`report.grid.get_user_grid_info`](wecom_py/api/report/grid.py#L153) | 企业 | 自建、代开发、自建下游、代开发下游 | [`GetUserGridInfoResponse`](wecom_py/models/report/grid.py#L96) | `POST /cgi-bin/report/grid/get_user_grid_info` |
| [获取网格列表](https://developer.work.weixin.qq.com/document/path/94481) | [`report.grid.list`](wecom_py/api/report/grid.py#L183) | 企业 | 自建、自建下游 | [`ListResponse`](wecom_py/models/report/grid.py#L134) | `POST /cgi-bin/report/grid/list` |
| [获取事件类别列表](https://developer.work.weixin.qq.com/document/path/94540) | [`report.grid.list_cata`](wecom_py/api/report/grid.py#L211) | 企业 | 自建、代开发、自建下游、代开发下游 | [`ListCataResponse`](wecom_py/models/report/grid.py#L122) | `POST /cgi-bin/report/grid/list_cata` |
| [编辑网格](https://developer.work.weixin.qq.com/document/path/94479) | [`report.grid.update`](wecom_py/api/report/grid.py#L238) | 企业 | 自建、代开发、自建下游、代开发下游 | [`UpdateResponse`](wecom_py/models/report/grid.py#L178) | `POST /cgi-bin/report/grid/update` |
| [修改事件类别](https://developer.work.weixin.qq.com/document/path/94537) | [`report.grid.update_cata`](wecom_py/api/report/grid.py#L270) | 企业 | 自建、代开发、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/report/grid/update_cata` |

#### report.patrol

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取上报事件分类统计](https://developer.work.weixin.qq.com/document/path/93534) | [`report.patrol.get_category_statistic`](wecom_py/api/report/patrol.py#L26) | 企业 | 自建、自建下游 | [`CategoryStatisticResponse`](wecom_py/models/report/patrol.py#L21) | `POST /cgi-bin/report/patrol/category_statistic` |
| [获取单位巡查上报数据统计](https://developer.work.weixin.qq.com/document/path/93532) | [`report.patrol.get_corp_status`](wecom_py/api/report/patrol.py#L57) | 企业 | 自建、自建下游 | [`GetCorpStatusResponse`](wecom_py/models/report/patrol.py#L43) | `POST /cgi-bin/report/patrol/get_corp_status` |
| [获取配置的网格及网格负责人](https://developer.work.weixin.qq.com/document/path/93531) | [`report.patrol.get_grid_info`](wecom_py/api/report/patrol.py#L87) | 企业 | 自建、自建下游 | [`GetGridInfoResponse`](wecom_py/models/report/patrol.py#L63) | `GET /cgi-bin/report/patrol/get_grid_info` |
| [获取巡查上报的事件详情信息](https://developer.work.weixin.qq.com/document/path/93535) | [`report.patrol.get_order_info`](wecom_py/api/report/patrol.py#L110) | 企业 | 自建、自建下游 | [`GetOrderInfoResponse`](wecom_py/models/report/patrol.py#L83) | `POST /cgi-bin/report/patrol/get_order_info` |
| [获取巡查上报事件列表](https://developer.work.weixin.qq.com/document/path/93536) | [`report.patrol.get_order_list`](wecom_py/api/report/patrol.py#L140) | 企业 | 自建、自建下游 | [`GetOrderListResponse`](wecom_py/models/report/patrol.py#L109) | `POST /cgi-bin/report/patrol/get_order_list` |
| [获取个人巡查上报数据统计](https://developer.work.weixin.qq.com/document/path/93533) | [`report.patrol.get_user_status`](wecom_py/api/report/patrol.py#L173) | 企业 | 自建、自建下游 | [`GetUserStatusResponse`](wecom_py/models/report/patrol.py#L133) | `POST /cgi-bin/report/patrol/get_user_status` |

#### report.resident

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取上报事件分类统计](https://developer.work.weixin.qq.com/document/path/93517) | [`report.resident.get_category_statistic`](wecom_py/api/report/resident.py#L26) | 企业 | 自建、自建下游 | [`CategoryStatisticResponse`](wecom_py/models/report/resident.py#L21) | `POST /cgi-bin/report/resident/category_statistic` |
| [获取单位居民上报数据统计](https://developer.work.weixin.qq.com/document/path/93515) | [`report.resident.get_corp_status`](wecom_py/api/report/resident.py#L57) | 企业 | 自建、自建下游 | [`GetCorpStatusResponse`](wecom_py/models/report/resident.py#L43) | `POST /cgi-bin/report/resident/get_corp_status` |
| [获取配置的网格及网格负责人](https://developer.work.weixin.qq.com/document/path/93514) | [`report.resident.get_grid_info`](wecom_py/api/report/resident.py#L87) | 企业 | 自建、自建下游 | [`GetGridInfoResponse`](wecom_py/models/report/resident.py#L65) | `GET /cgi-bin/report/resident/get_grid_info` |
| [获取居民上报的事件详情信息](https://developer.work.weixin.qq.com/document/path/93519) | [`report.resident.get_order_info`](wecom_py/api/report/resident.py#L110) | 企业 | 自建、自建下游 | [`GetOrderInfoResponse`](wecom_py/models/report/resident.py#L85) | `POST /cgi-bin/report/resident/get_order_info` |
| [获取居民上报事件列表](https://developer.work.weixin.qq.com/document/path/93518) | [`report.resident.get_order_list`](wecom_py/api/report/resident.py#L140) | 企业 | 自建、自建下游 | [`GetOrderListResponse`](wecom_py/models/report/resident.py#L111) | `POST /cgi-bin/report/resident/get_order_list` |
| [获取个人居民上报数据统计](https://developer.work.weixin.qq.com/document/path/93516) | [`report.resident.get_user_status`](wecom_py/api/report/resident.py#L173) | 企业 | 自建、自建下游 | [`GetUserStatusResponse`](wecom_py/models/report/resident.py#L135) | `POST /cgi-bin/report/resident/get_user_status` |

### exmail

[account（1）](#exmailaccount) · [app（5）](#exmailapp) · [group（5）](#exmailgroup) · [mail（1）](#exmailmail) · [public_mail（7）](#exmailpublic_mail) · [user_option（2）](#exmailuser_option) · [vip（3）](#exmailvip)

#### exmail.account

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [禁用/启用邮箱账号](https://developer.work.weixin.qq.com/document/path/95512) | [`exmail.account.act_email`](wecom_py/api/exmail/account.py#L14) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/exmail/account/act_email` |

#### exmail.app

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [发送普通邮件](https://developer.work.weixin.qq.com/document/path/97445)、[日程邮件](https://developer.work.weixin.qq.com/document/path/97854)、[会议邮件](https://developer.work.weixin.qq.com/document/path/97855) | [`exmail.app.compose_send`](wecom_py/api/exmail/app.py#L22) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/exmail/app/compose_send` |
| [查询应用邮箱账号](https://developer.work.weixin.qq.com/document/path/97991) | [`exmail.app.get_email_alias`](wecom_py/api/exmail/app.py#L64) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetEmailAliasResponse`](wecom_py/models/exmail/app.py#L163) | `POST /cgi-bin/exmail/app/get_email_alias` |
| [获取收件箱邮件列表](https://developer.work.weixin.qq.com/document/path/97369) | [`exmail.app.get_mail_list`](wecom_py/api/exmail/app.py#L88) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetMailListResponse`](wecom_py/models/exmail/app.py#L195) | `POST /cgi-bin/exmail/app/get_mail_list` |
| [获取邮件内容](https://developer.work.weixin.qq.com/document/path/97979) | [`exmail.app.read_mail`](wecom_py/api/exmail/app.py#L116) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ReadMailResponse`](wecom_py/models/exmail/app.py#L219) | `POST /cgi-bin/exmail/app/read_mail` |
| [更新应用邮箱账号](https://developer.work.weixin.qq.com/document/path/97373) | [`exmail.app.update_email_alias`](wecom_py/api/exmail/app.py#L141) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/exmail/app/update_email_alias` |

#### exmail.group

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建邮件群组](https://developer.work.weixin.qq.com/document/path/95510) | [`exmail.group.create`](wecom_py/api/exmail/group.py#L26) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/exmail/group/create` |
| [删除邮件群组](https://developer.work.weixin.qq.com/document/path/97996) | [`exmail.group.delete`](wecom_py/api/exmail/group.py#L66) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/exmail/group/delete` |
| [获取邮件群组详情](https://developer.work.weixin.qq.com/document/path/97997) | [`exmail.group.get`](wecom_py/api/exmail/group.py#L92) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/exmail/group.py#L51) | `GET /cgi-bin/exmail/group/get` |
| [模糊搜索邮件群组](https://developer.work.weixin.qq.com/document/path/97998) | [`exmail.group.search`](wecom_py/api/exmail/group.py#L118) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SearchResponse`](wecom_py/models/exmail/group.py#L91) | `GET /cgi-bin/exmail/group/search` |
| [更新邮件群组](https://developer.work.weixin.qq.com/document/path/97995) | [`exmail.group.update`](wecom_py/api/exmail/group.py#L144) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/exmail/group/update` |

#### exmail.mail

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取邮件未读数](https://developer.work.weixin.qq.com/document/path/95514) | [`exmail.mail.get_new_count`](wecom_py/api/exmail/mail.py#L16) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetNewCountResponse`](wecom_py/models/exmail/mail.py#L21) | `POST /cgi-bin/exmail/mail/get_newcount` |

#### exmail.public_mail

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建公共邮箱](https://developer.work.weixin.qq.com/document/path/95511) | [`exmail.public_mail.create`](wecom_py/api/exmail/public_mail.py#L31) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateResponse`](wecom_py/models/exmail/public_mail.py#L45) | `POST /cgi-bin/exmail/publicmail/create` |
| [删除公共邮箱](https://developer.work.weixin.qq.com/document/path/98001) | [`exmail.public_mail.delete`](wecom_py/api/exmail/public_mail.py#L70) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/exmail/publicmail/delete` |
| [删除客户端专用密码](https://developer.work.weixin.qq.com/document/path/100184) | [`exmail.public_mail.delete_auth_code`](wecom_py/api/exmail/public_mail.py#L95) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/exmail/publicmail/delete_auth_code` |
| [获取公共邮箱详情](https://developer.work.weixin.qq.com/document/path/98002) | [`exmail.public_mail.get`](wecom_py/api/exmail/public_mail.py#L121) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/exmail/public_mail.py#L119) | `POST /cgi-bin/exmail/publicmail/get` |
| [获取客户端专用密码列表](https://developer.work.weixin.qq.com/document/path/100183) | [`exmail.public_mail.get_auth_code_list`](wecom_py/api/exmail/public_mail.py#L146) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetAuthCodeListResponse`](wecom_py/models/exmail/public_mail.py#L97) | `POST /cgi-bin/exmail/publicmail/get_auth_code_list` |
| [模糊搜索公共邮箱](https://developer.work.weixin.qq.com/document/path/98003) | [`exmail.public_mail.search`](wecom_py/api/exmail/public_mail.py#L173) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SearchResponse`](wecom_py/models/exmail/public_mail.py#L129) | `GET /cgi-bin/exmail/publicmail/search` |
| [更新公共邮箱](https://developer.work.weixin.qq.com/document/path/98000) | [`exmail.public_mail.update`](wecom_py/api/exmail/public_mail.py#L199) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdateResponse`](wecom_py/models/exmail/public_mail.py#L163) | `POST /cgi-bin/exmail/publicmail/update` |

#### exmail.user_option

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取用户功能属性](https://developer.work.weixin.qq.com/document/path/95513) | [`exmail.user_option.get`](wecom_py/api/exmail/user_option.py#L18) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/exmail/user_option.py#L46) | `POST /cgi-bin/exmail/useroption/get` |
| [更改用户功能属性](https://developer.work.weixin.qq.com/document/path/98008) | [`exmail.user_option.update`](wecom_py/api/exmail/user_option.py#L44) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/exmail/useroption/update` |

#### exmail.vip

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99316) | [`exmail.vip.batch_add`](wecom_py/api/exmail/vip.py#L21) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchAddResponse`](wecom_py/models/exmail/vip.py#L23) | `POST /cgi-bin/exmail/vip/batch_add` |
| [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99317) | [`exmail.vip.batch_del`](wecom_py/api/exmail/vip.py#L46) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchDelResponse`](wecom_py/models/exmail/vip.py#L53) | `POST /cgi-bin/exmail/vip/batch_del` |
| [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99318) | [`exmail.vip.list`](wecom_py/api/exmail/vip.py#L71) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/exmail/vip.py#L81) | `POST /cgi-bin/exmail/vip/list` |

### todo

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取待办详情](https://developer.work.weixin.qq.com/document/path/101524) | [`todo.get`](wecom_py/api/todo.py#L14) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/todo.py#L34) | `POST /cgi-bin/todo/get` |
| [更新待办状态](https://developer.work.weixin.qq.com/document/path/101534) | [`todo.update`](wecom_py/api/todo.py#L39) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/todo/update` |

## 文档与存储

### we_doc

[document（11）](#we_docdocument) · [file（5）](#we_docfile) · [form（5）](#we_docform) · [smart_doc（17）](#we_docsmart_doc) · [smart_sheet（21）](#we_docsmart_sheet) · [smart_sheet.content_priv（5）](#we_docsmart_sheetcontent_priv) · [smart_sheet.group_chat（3）](#we_docsmart_sheetgroup_chat) · [spreadsheet（3）](#we_docspreadsheet) · [vip（3）](#we_docvip)

#### we_doc.document

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [编辑文档内容](https://developer.work.weixin.qq.com/document/path/97626) | [`we_doc.document.batch_update`](wecom_py/api/we_doc/document.py#L31) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/document/batch_update` |
| [新建文档](https://developer.work.weixin.qq.com/document/path/97460) | [`we_doc.document.create_doc`](wecom_py/api/we_doc/document.py#L64) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateDocResponse`](wecom_py/models/we_doc/document.py#L193) | `POST /cgi-bin/wedoc/create_doc` |
| [删除文档](https://developer.work.weixin.qq.com/document/path/97735) | [`we_doc.document.del_doc`](wecom_py/api/we_doc/document.py#L96) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/del_doc` |
| [获取文档权限信息](https://developer.work.weixin.qq.com/document/path/97461) | [`we_doc.document.doc_get_auth`](wecom_py/api/we_doc/document.py#L124) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`DocGetAuthResponse`](wecom_py/models/we_doc/document.py#L227) | `POST /cgi-bin/wedoc/doc_get_auth` |
| [分享文档](https://developer.work.weixin.qq.com/document/path/97733) | [`we_doc.document.doc_share`](wecom_py/api/we_doc/document.py#L149) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`DocShareResponse`](wecom_py/models/we_doc/document.py#L259) | `POST /cgi-bin/wedoc/doc_share` |
| [获取文档数据](https://developer.work.weixin.qq.com/document/path/101161) | [`we_doc.document.get`](wecom_py/api/we_doc/document.py#L177) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponse`](wecom_py/models/we_doc/document.py#L129) | `POST /cgi-bin/wedoc/document/get` |
| [获取文档基础信息](https://developer.work.weixin.qq.com/document/path/97734) | [`we_doc.document.get_doc_base_info`](wecom_py/api/we_doc/document.py#L202) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetDocBaseInfoResponse`](wecom_py/models/we_doc/document.py#L279) | `POST /cgi-bin/wedoc/get_doc_base_info` |
| [修改文档加入规则](https://developer.work.weixin.qq.com/document/path/97778) | [`we_doc.document.mod_doc_join_rule`](wecom_py/api/we_doc/document.py#L229) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/mod_doc_join_rule` |
| [修改文档成员与权限](https://developer.work.weixin.qq.com/document/path/97781) | [`we_doc.document.mod_doc_member`](wecom_py/api/we_doc/document.py#L265) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/mod_doc_member` |
| [修改文档安全设置](https://developer.work.weixin.qq.com/document/path/97782) | [`we_doc.document.mod_doc_safty_setting`](wecom_py/api/we_doc/document.py#L294) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/mod_doc_safty_setting` |
| [重命名文档](https://developer.work.weixin.qq.com/document/path/97736) | [`we_doc.document.rename_doc`](wecom_py/api/we_doc/document.py#L323) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/rename_doc` |

#### we_doc.file

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [上传文档文件](https://developer.work.weixin.qq.com/document/path/101870) | [`we_doc.file.file_upload`](wecom_py/api/we_doc/file.py#L24) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileUploadResponse`](wecom_py/models/we_doc/file.py#L89) | `POST /cgi-bin/wedoc/file_upload` |
| [分块上传完成](https://developer.work.weixin.qq.com/document/path/101871) | [`we_doc.file.file_upload_finish`](wecom_py/api/we_doc/file.py#L51) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileUploadFinishResponse`](wecom_py/models/we_doc/file.py#L35) | `POST /cgi-bin/wedoc/file_upload_finish` |
| [分块上传初始化](https://developer.work.weixin.qq.com/document/path/101871) | [`we_doc.file.file_upload_init`](wecom_py/api/we_doc/file.py#L78) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileUploadInitResponse`](wecom_py/models/we_doc/file.py#L61) | `POST /cgi-bin/wedoc/file_upload_init` |
| [分块上传文件](https://developer.work.weixin.qq.com/document/path/101871) | [`we_doc.file.file_upload_part`](wecom_py/api/we_doc/file.py#L108) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/file_upload_part` |
| [上传文档图片](https://developer.work.weixin.qq.com/document/path/99933) | [`we_doc.file.image_upload`](wecom_py/api/we_doc/file.py#L137) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ImageUploadResponse`](wecom_py/models/we_doc/file.py#L111) | `POST /cgi-bin/wedoc/image_upload` |

#### we_doc.form

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建收集表](https://developer.work.weixin.qq.com/document/path/97462) | [`we_doc.form.create_form`](wecom_py/api/we_doc/form.py#L24) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateFormResponse`](wecom_py/models/we_doc/form.py#L151) | `POST /cgi-bin/wedoc/create_form` |
| [读取收集表答案](https://developer.work.weixin.qq.com/document/path/97819) | [`we_doc.form.get_form_answer`](wecom_py/api/we_doc/form.py#L51) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetFormAnswerResponse`](wecom_py/models/we_doc/form.py#L173) | `POST /cgi-bin/wedoc/get_form_answer` |
| [获取收集表信息](https://developer.work.weixin.qq.com/document/path/97817) | [`we_doc.form.get_form_info`](wecom_py/api/we_doc/form.py#L79) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetFormInfoResponse`](wecom_py/models/we_doc/form.py#L193) | `POST /cgi-bin/wedoc/get_form_info` |
| [收集表的统计信息查询](https://developer.work.weixin.qq.com/document/path/97818) | [`we_doc.form.get_form_statistic`](wecom_py/api/we_doc/form.py#L104) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetFormStatisticResponse`](wecom_py/models/we_doc/form.py#L223) | `POST /cgi-bin/wedoc/get_form_statistic` |
| [编辑收集表](https://developer.work.weixin.qq.com/document/path/97816) | [`we_doc.form.modify_form`](wecom_py/api/we_doc/form.py#L144) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/modify_form` |

#### we_doc.smart_doc

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加内容块](https://developer.work.weixin.qq.com/document/path/101623) | [`we_doc.smart_doc.add_blocks`](wecom_py/api/we_doc/smart_doc.py#L44) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddBlocksResponse`](wecom_py/models/we_doc/smart_doc.py#L196) | `POST /cgi-bin/wedoc/smartdoc/add_blocks` |
| [添加页面](https://developer.work.weixin.qq.com/document/path/101620) | [`we_doc.smart_doc.add_page`](wecom_py/api/we_doc/smart_doc.py#L71) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddPageResponse`](wecom_py/models/we_doc/smart_doc.py#L220) | `POST /cgi-bin/wedoc/smartdoc/add_page` |
| [添加数据表](https://developer.work.weixin.qq.com/document/path/101629) | [`we_doc.smart_doc.add_smart_sheet`](wecom_py/api/we_doc/smart_doc.py#L97) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddSmartSheetResponse`](wecom_py/models/we_doc/smart_doc.py#L244) | `POST /cgi-bin/wedoc/smartdoc/add_smartsheet` |
| [取消发布智能文档](https://developer.work.weixin.qq.com/document/path/101617) | [`we_doc.smart_doc.cancel_publish`](wecom_py/api/we_doc/smart_doc.py#L125) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartdoc/cancel_publish` |
| [删除内容块](https://developer.work.weixin.qq.com/document/path/101625) | [`we_doc.smart_doc.delete_blocks`](wecom_py/api/we_doc/smart_doc.py#L150) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartdoc/delete_blocks` |
| [删除页面](https://developer.work.weixin.qq.com/document/path/101622) | [`we_doc.smart_doc.delete_page`](wecom_py/api/we_doc/smart_doc.py#L177) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartdoc/delete_page` |
| [删除数据表](https://developer.work.weixin.qq.com/document/path/101630) | [`we_doc.smart_doc.delete_smart_sheet`](wecom_py/api/we_doc/smart_doc.py#L203) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartdoc/delete_smartsheet` |
| [提交导出任务](https://developer.work.weixin.qq.com/document/path/101627) | [`we_doc.smart_doc.export_task`](wecom_py/api/we_doc/smart_doc.py#L231) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ExportTaskResponse`](wecom_py/models/we_doc/smart_doc.py#L318) | `POST /cgi-bin/wedoc/smartdoc/export_task` |
| [获取内容块列表](https://developer.work.weixin.qq.com/document/path/101626) | [`we_doc.smart_doc.get_block_list`](wecom_py/api/we_doc/smart_doc.py#L259) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetBlockListResponse`](wecom_py/models/we_doc/smart_doc.py#L348) | `POST /cgi-bin/wedoc/smartdoc/get_block_list` |
| [查询任务结果](https://developer.work.weixin.qq.com/document/path/101627) | [`we_doc.smart_doc.get_export_result`](wecom_py/api/we_doc/smart_doc.py#L290) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetExportResultResponse`](wecom_py/models/we_doc/smart_doc.py#L372) | `POST /cgi-bin/wedoc/smartdoc/get_export_result` |
| [获取页面结构](https://developer.work.weixin.qq.com/document/path/101619) | [`we_doc.smart_doc.get_page_hierarchy`](wecom_py/api/we_doc/smart_doc.py#L317) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetPageHierarchyResponse`](wecom_py/models/we_doc/smart_doc.py#L396) | `POST /cgi-bin/wedoc/smartdoc/get_page_hierarchy` |
| [获取数据源](https://developer.work.weixin.qq.com/document/path/101628) | [`we_doc.smart_doc.get_smart_sheet_info`](wecom_py/api/we_doc/smart_doc.py#L344) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetSmartSheetInfoResponse`](wecom_py/models/we_doc/smart_doc.py#L416) | `POST /cgi-bin/wedoc/smartdoc/get_smartsheet_info` |
| [发布智能文档](https://developer.work.weixin.qq.com/document/path/101616) | [`we_doc.smart_doc.publish`](wecom_py/api/we_doc/smart_doc.py#L371) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`PublishResponse`](wecom_py/models/we_doc/smart_doc.py#L442) | `POST /cgi-bin/wedoc/smartdoc/publish` |
| [修改发布页可查看范围](https://developer.work.weixin.qq.com/document/path/101618) | [`we_doc.smart_doc.set_publish_setting`](wecom_py/api/we_doc/smart_doc.py#L404) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartdoc/publish_setting` |
| [更新内容块](https://developer.work.weixin.qq.com/document/path/101624) | [`we_doc.smart_doc.update_blocks`](wecom_py/api/we_doc/smart_doc.py#L439) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdateBlocksResponse`](wecom_py/models/we_doc/smart_doc.py#L488) | `POST /cgi-bin/wedoc/smartdoc/update_blocks` |
| [更新页面](https://developer.work.weixin.qq.com/document/path/101621) | [`we_doc.smart_doc.update_page`](wecom_py/api/we_doc/smart_doc.py#L466) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdatePageResponse`](wecom_py/models/we_doc/smart_doc.py#L512) | `POST /cgi-bin/wedoc/smartdoc/update_page` |
| [更新数据表](https://developer.work.weixin.qq.com/document/path/101631) | [`we_doc.smart_doc.update_smart_sheet`](wecom_py/api/we_doc/smart_doc.py#L492) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdateSmartSheetResponse`](wecom_py/models/we_doc/smart_doc.py#L534) | `POST /cgi-bin/wedoc/smartdoc/update_smartsheet` |

#### we_doc.smart_sheet

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加编组](https://developer.work.weixin.qq.com/document/path/101100) | [`we_doc.smart_sheet.add_field_group`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L54) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddFieldGroupResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L198) | `POST /cgi-bin/wedoc/smartsheet/add_field_group` |
| [添加字段](https://developer.work.weixin.qq.com/document/path/99904) | [`we_doc.smart_sheet.add_fields`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L84) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddFieldsResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L222) | `POST /cgi-bin/wedoc/smartsheet/add_fields` |
| [添加记录](https://developer.work.weixin.qq.com/document/path/99907) | [`we_doc.smart_sheet.add_records`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L111) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddRecordsResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L248) | `POST /cgi-bin/wedoc/smartsheet/add_records` |
| [添加子表](https://developer.work.weixin.qq.com/document/path/99896) | [`we_doc.smart_sheet.add_sheet`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L140) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddSheetResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L272) | `POST /cgi-bin/wedoc/smartsheet/add_sheet` |
| [添加视图](https://developer.work.weixin.qq.com/document/path/99900) | [`we_doc.smart_sheet.add_view`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L166) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddViewResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L310) | `POST /cgi-bin/wedoc/smartsheet/add_view` |
| [删除编组](https://developer.work.weixin.qq.com/document/path/101102) | [`we_doc.smart_sheet.delete_field_groups`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L204) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartsheet/delete_field_groups` |
| [删除字段](https://developer.work.weixin.qq.com/document/path/99905) | [`we_doc.smart_sheet.delete_fields`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L233) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartsheet/delete_fields` |
| [删除记录](https://developer.work.weixin.qq.com/document/path/99908) | [`we_doc.smart_sheet.delete_records`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L260) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartsheet/delete_records` |
| [删除子表](https://developer.work.weixin.qq.com/document/path/99899) | [`we_doc.smart_sheet.delete_sheet`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L287) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartsheet/delete_sheet` |
| [删除视图](https://developer.work.weixin.qq.com/document/path/99901) | [`we_doc.smart_sheet.delete_views`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L313) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartsheet/delete_views` |
| [获取编组](https://developer.work.weixin.qq.com/document/path/101103) | [`we_doc.smart_sheet.get_field_groups`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L340) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetFieldGroupsResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L404) | `POST /cgi-bin/wedoc/smartsheet/get_field_groups` |
| [查询字段](https://developer.work.weixin.qq.com/document/path/101157) | [`we_doc.smart_sheet.get_fields`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L370) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetFieldsResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L442) | `POST /cgi-bin/wedoc/smartsheet/get_fields` |
| [查询记录](https://developer.work.weixin.qq.com/document/path/101158) | [`we_doc.smart_sheet.get_records`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L402) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetRecordsResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L488) | `POST /cgi-bin/wedoc/smartsheet/get_records` |
| [查询子表](https://developer.work.weixin.qq.com/document/path/101154) | [`we_doc.smart_sheet.get_sheet`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L449) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetSheetResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L520) | `POST /cgi-bin/wedoc/smartsheet/get_sheet` |
| [查询视图](https://developer.work.weixin.qq.com/document/path/101155) | [`we_doc.smart_sheet.get_views`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L476) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetViewsResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L550) | `POST /cgi-bin/wedoc/smartsheet/get_views` |
| [更新编组](https://developer.work.weixin.qq.com/document/path/101101) | [`we_doc.smart_sheet.update_field_group`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L506) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdateFieldGroupResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L584) | `POST /cgi-bin/wedoc/smartsheet/update_field_group` |
| [更新字段](https://developer.work.weixin.qq.com/document/path/99906) | [`we_doc.smart_sheet.update_fields`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L537) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdateFieldsResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L608) | `POST /cgi-bin/wedoc/smartsheet/update_fields` |
| [更新记录](https://developer.work.weixin.qq.com/document/path/99909) | [`we_doc.smart_sheet.update_records`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L564) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdateRecordsResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L634) | `POST /cgi-bin/wedoc/smartsheet/update_records` |
| [更新子表](https://developer.work.weixin.qq.com/document/path/99898) | [`we_doc.smart_sheet.update_sheet`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L595) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartsheet/update_sheet` |
| [更新视图](https://developer.work.weixin.qq.com/document/path/99902) | [`we_doc.smart_sheet.update_view`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L621) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdateViewResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L676) | `POST /cgi-bin/wedoc/smartsheet/update_view` |
| [通过 Webhook 添加智能表格记录](https://developer.work.weixin.qq.com/document/path/101240)、[更新记录](https://developer.work.weixin.qq.com/document/path/101241) | [`we_doc.smart_sheet.upsert_by_webhook`](wecom_py/api/we_doc/smart_sheet/smart_sheet.py#L650) | Webhook key | 自建 | [`WebhookResponse`](wecom_py/models/we_doc/smart_sheet/smart_sheet.py#L686) | `POST /cgi-bin/wedoc/smartsheet/webhook` |

#### we_doc.smart_sheet.content_priv

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [新增智能表格指定成员额外权限](https://developer.work.weixin.qq.com/document/path/99935) | [`we_doc.smart_sheet.content_priv.create_rule`](wecom_py/api/we_doc/smart_sheet/content_priv.py#L22) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateRuleResponse`](wecom_py/models/we_doc/smart_sheet/content_priv.py#L114) | `POST /cgi-bin/wedoc/smartsheet/content_priv/create_rule` |
| [删除智能表格指定成员额外权限](https://developer.work.weixin.qq.com/document/path/99935) | [`we_doc.smart_sheet.content_priv.delete_rule`](wecom_py/api/we_doc/smart_sheet/content_priv.py#L48) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartsheet/content_priv/delete_rule` |
| [查询智能表格子表权限](https://developer.work.weixin.qq.com/document/path/99935) | [`we_doc.smart_sheet.content_priv.get_sheet_priv`](wecom_py/api/we_doc/smart_sheet/content_priv.py#L74) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetSheetPrivResponse`](wecom_py/models/we_doc/smart_sheet/content_priv.py#L150) | `POST /cgi-bin/wedoc/smartsheet/content_priv/get_sheet_priv` |
| [更新智能表格指定成员额外权限](https://developer.work.weixin.qq.com/document/path/99935) | [`we_doc.smart_sheet.content_priv.mod_rule_member`](wecom_py/api/we_doc/smart_sheet/content_priv.py#L103) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartsheet/content_priv/mod_rule_member` |
| [更新智能表格子表权限](https://developer.work.weixin.qq.com/document/path/99935) | [`we_doc.smart_sheet.content_priv.update_sheet_priv`](wecom_py/api/we_doc/smart_sheet/content_priv.py#L131) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartsheet/content_priv/update_sheet_priv` |

#### we_doc.smart_sheet.group_chat

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取群聊会话](https://developer.work.weixin.qq.com/document/path/101028) | [`we_doc.smart_sheet.group_chat.get`](wecom_py/api/we_doc/smart_sheet/group_chat.py#L20) | 企业 | 自建、自建下游 | [`GetResponse`](wecom_py/models/we_doc/smart_sheet/group_chat.py#L23) | `POST /cgi-bin/wedoc/smartsheet/groupchat/get` |
| [获取群聊列表](https://developer.work.weixin.qq.com/document/path/100989) | [`we_doc.smart_sheet.group_chat.list`](wecom_py/api/we_doc/smart_sheet/group_chat.py#L49) | 企业 | 自建、自建下游 | [`ListResponse`](wecom_py/models/we_doc/smart_sheet/group_chat.py#L53) | `POST /cgi-bin/wedoc/smartsheet/groupchat/list` |
| [修改群聊会话](https://developer.work.weixin.qq.com/document/path/101029) | [`we_doc.smart_sheet.group_chat.update`](wecom_py/api/we_doc/smart_sheet/group_chat.py#L79) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedoc/smartsheet/groupchat/update` |

#### we_doc.spreadsheet

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [编辑表格内容](https://developer.work.weixin.qq.com/document/path/101168) | [`we_doc.spreadsheet.batch_update`](wecom_py/api/we_doc/spreadsheet.py#L21) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`BatchUpdateResponse`](wecom_py/models/we_doc/spreadsheet.py#L127) | `POST /cgi-bin/wedoc/spreadsheet/batch_update` |
| [获取表格行列信息](https://developer.work.weixin.qq.com/document/path/97711) | [`we_doc.spreadsheet.get_sheet_properties`](wecom_py/api/we_doc/spreadsheet.py#L54) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetSheetPropertiesResponse`](wecom_py/models/we_doc/spreadsheet.py#L147) | `POST /cgi-bin/wedoc/spreadsheet/get_sheet_properties` |
| [获取表格数据](https://developer.work.weixin.qq.com/document/path/97661) | [`we_doc.spreadsheet.get_sheet_range_data`](wecom_py/api/we_doc/spreadsheet.py#L81) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetSheetRangeDataResponse`](wecom_py/models/we_doc/spreadsheet.py#L171) | `POST /cgi-bin/wedoc/spreadsheet/get_sheet_range_data` |

#### we_doc.vip

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99516) | [`we_doc.vip.batch_add`](wecom_py/api/we_doc/vip.py#L21) | 企业 | 自建、自建下游 | [`BatchAddResponse`](wecom_py/models/we_doc/vip.py#L23) | `POST /cgi-bin/wedoc/vip/batch_add` |
| [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99517) | [`we_doc.vip.batch_del`](wecom_py/api/we_doc/vip.py#L49) | 企业 | 自建、自建下游 | [`BatchDelResponse`](wecom_py/models/we_doc/vip.py#L53) | `POST /cgi-bin/wedoc/vip/batch_del` |
| [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99518) | [`we_doc.vip.list`](wecom_py/api/we_doc/vip.py#L77) | 企业 | 自建、自建下游 | [`ListResponse`](wecom_py/models/we_doc/vip.py#L81) | `POST /cgi-bin/wedoc/vip/list` |

### we_drive

[file（17）](#we_drivefile) · [space（11）](#we_drivespace) · [vip（3）](#we_drivevip)

#### we_drive.file

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [新增指定人](https://developer.work.weixin.qq.com/document/path/93658) | [`we_drive.file.file_acl_add`](wecom_py/api/we_drive/file.py#L43) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/file_acl_add` |
| [删除指定人](https://developer.work.weixin.qq.com/document/path/97888) | [`we_drive.file.file_acl_del`](wecom_py/api/we_drive/file.py#L70) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/file_acl_del` |
| [新建文件/微文档](https://developer.work.weixin.qq.com/document/path/97882) | [`we_drive.file.file_create`](wecom_py/api/we_drive/file.py#L97) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileCreateResponse`](wecom_py/models/we_drive/file.py#L80) | `POST /cgi-bin/wedrive/file_create` |
| [删除文件](https://developer.work.weixin.qq.com/document/path/93037) | [`we_drive.file.file_delete`](wecom_py/api/we_drive/file.py#L126) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/file_delete` |
| [下载文件](https://developer.work.weixin.qq.com/document/path/93033) | [`we_drive.file.file_download`](wecom_py/api/we_drive/file.py#L152) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileDownloadResponse`](wecom_py/models/we_drive/file.py#L120) | `POST /cgi-bin/wedrive/file_download` |
| [获取文件列表](https://developer.work.weixin.qq.com/document/path/93031) | [`we_drive.file.file_list`](wecom_py/api/we_drive/file.py#L185) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileListResponse`](wecom_py/models/we_drive/file.py#L178) | `POST /cgi-bin/wedrive/file_list` |
| [移动文件](https://developer.work.weixin.qq.com/document/path/97884) | [`we_drive.file.file_move`](wecom_py/api/we_drive/file.py#L215) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileMoveResponse`](wecom_py/models/we_drive/file.py#L214) | `POST /cgi-bin/wedrive/file_move` |
| [重命名文件](https://developer.work.weixin.qq.com/document/path/93035) | [`we_drive.file.file_rename`](wecom_py/api/we_drive/file.py#L243) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileRenameResponse`](wecom_py/models/we_drive/file.py#L238) | `POST /cgi-bin/wedrive/file_rename` |
| [获取分享链接](https://developer.work.weixin.qq.com/document/path/93042) | [`we_drive.file.file_share`](wecom_py/api/we_drive/file.py#L270) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileShareResponse`](wecom_py/models/we_drive/file.py#L288) | `POST /cgi-bin/wedrive/file_share` |
| [上传文件](https://developer.work.weixin.qq.com/document/path/93032) | [`we_drive.file.file_upload`](wecom_py/api/we_drive/file.py#L296) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileUploadResponse`](wecom_py/models/we_drive/file.py#L388) | `POST /cgi-bin/wedrive/file_upload` |
| [分块上传完成](https://developer.work.weixin.qq.com/document/path/98004) | [`we_drive.file.file_upload_finish`](wecom_py/api/we_drive/file.py#L334) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileUploadFinishResponse`](wecom_py/models/we_drive/file.py#L328) | `POST /cgi-bin/wedrive/file_upload_finish` |
| [分块上传初始化](https://developer.work.weixin.qq.com/document/path/98004) | [`we_drive.file.file_upload_init`](wecom_py/api/we_drive/file.py#L361) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileUploadInitResponse`](wecom_py/models/we_drive/file.py#L360) | `POST /cgi-bin/wedrive/file_upload_init` |
| [分块上传文件](https://developer.work.weixin.qq.com/document/path/98004) | [`we_drive.file.file_upload_part`](wecom_py/api/we_drive/file.py#L401) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/file_upload_part` |
| [获取微盘文件信息](https://developer.work.weixin.qq.com/document/path/93038) | [`we_drive.file.get_file_info`](wecom_py/api/we_drive/file.py#L430) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`FileInfoResponse`](wecom_py/models/we_drive/file.py#L146) | `POST /cgi-bin/wedrive/file_info` |
| [获取文件权限信息](https://developer.work.weixin.qq.com/document/path/97891) | [`we_drive.file.get_file_permission`](wecom_py/api/we_drive/file.py#L456) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetFilePermissionResponse`](wecom_py/models/we_drive/file.py#L408) | `POST /cgi-bin/wedrive/get_file_permission` |
| [设置微盘文件的分享权限](https://developer.work.weixin.qq.com/document/path/97889) | [`we_drive.file.set_file_permission`](wecom_py/api/we_drive/file.py#L483) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/file_setting` |
| [修改文件安全设置](https://developer.work.weixin.qq.com/document/path/97892) | [`we_drive.file.set_file_security`](wecom_py/api/we_drive/file.py#L511) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/file_secure_setting` |

#### we_drive.space

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取盘容量信息](https://developer.work.weixin.qq.com/document/path/95856) | [`we_drive.space.get_capacity`](wecom_py/api/we_drive/space.py#L30) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`MngCapacityResponse`](wecom_py/models/we_drive/space.py#L12) | `POST /cgi-bin/wedrive/mng_capacity` |
| [获取微盘空间成员、权限及安全设置](https://developer.work.weixin.qq.com/document/path/97878) | [`we_drive.space.get_new_space_info`](wecom_py/api/we_drive/space.py#L54) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`NewSpaceInfoResponse`](wecom_py/models/we_drive/space.py#L56) | `POST /cgi-bin/wedrive/new_space_info` |
| [获取盘专业版信息](https://developer.work.weixin.qq.com/document/path/95856) | [`we_drive.space.get_pro_info`](wecom_py/api/we_drive/space.py#L81) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`MngProInfoResponse`](wecom_py/models/we_drive/space.py#L28) | `POST /cgi-bin/wedrive/mng_pro_info` |
| [查询微盘空间信息及成员权限](https://developer.work.weixin.qq.com/document/path/93026) | [`we_drive.space.get_space_info`](wecom_py/api/we_drive/space.py#L105) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SpaceInfoResponse`](wecom_py/models/we_drive/space.py#L144) | `POST /cgi-bin/wedrive/space_info` |
| [修改微盘空间权限](https://developer.work.weixin.qq.com/document/path/97876) | [`we_drive.space.set_space_permission`](wecom_py/api/we_drive/space.py#L131) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/space_setting` |
| [添加成员/部门](https://developer.work.weixin.qq.com/document/path/93656) | [`we_drive.space.space_acl_add`](wecom_py/api/we_drive/space.py#L168) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/space_acl_add` |
| [移除成员/部门](https://developer.work.weixin.qq.com/document/path/97875) | [`we_drive.space.space_acl_del`](wecom_py/api/we_drive/space.py#L195) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/space_acl_del` |
| [新建空间](https://developer.work.weixin.qq.com/document/path/93655) | [`we_drive.space.space_create`](wecom_py/api/we_drive/space.py#L222) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SpaceCreateResponse`](wecom_py/models/we_drive/space.py#L110) | `POST /cgi-bin/wedrive/space_create` |
| [解散空间](https://developer.work.weixin.qq.com/document/path/93025) | [`we_drive.space.space_dismiss`](wecom_py/api/we_drive/space.py#L250) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/space_dismiss` |
| [重命名空间](https://developer.work.weixin.qq.com/document/path/93024) | [`we_drive.space.space_rename`](wecom_py/api/we_drive/space.py#L276) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/wedrive/space_rename` |
| [获取邀请链接](https://developer.work.weixin.qq.com/document/path/93030) | [`we_drive.space.space_share`](wecom_py/api/we_drive/space.py#L303) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`SpaceShareResponse`](wecom_py/models/we_drive/space.py#L208) | `POST /cgi-bin/wedrive/space_share` |

#### we_drive.vip

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99512) | [`we_drive.vip.batch_add`](wecom_py/api/we_drive/vip.py#L21) | 企业 | 自建、自建下游 | [`BatchAddResponse`](wecom_py/models/we_drive/vip.py#L23) | `POST /cgi-bin/wedrive/vip/batch_add` |
| [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99513) | [`we_drive.vip.batch_del`](wecom_py/api/we_drive/vip.py#L49) | 企业 | 自建、自建下游 | [`BatchDelResponse`](wecom_py/models/we_drive/vip.py#L53) | `POST /cgi-bin/wedrive/vip/batch_del` |
| [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99514) | [`we_drive.vip.list`](wecom_py/api/we_drive/vip.py#L77) | 企业 | 自建、自建下游 | [`ListResponse`](wecom_py/models/we_drive/vip.py#L81) | `POST /cgi-bin/wedrive/vip/list` |

### doc_data

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取文件内容存档授权信息](https://developer.work.weixin.qq.com/document/path/101488) | [`doc_data.get_auth_info`](wecom_py/api/doc_data.py#L19) | 企业 | 授权企业 | [`GetAuthInfoResponse`](wecom_py/models/doc_data.py#L11) | `POST /cgi-bin/docdata/get_auth_info` |
| [获取文件内容存档授权成员列表](https://developer.work.weixin.qq.com/document/path/101873) | [`doc_data.get_auth_user_list`](wecom_py/api/doc_data.py#L46) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetAuthUserListResponse`](wecom_py/models/doc_data.py#L47) | `POST /cgi-bin/docdata/get_auth_user_list` |

## 会议与通话

### meeting

[meeting（15）](#meeting) · [advanced_layout（6）](#meetingadvanced_layout) · [enroll（7）](#meetingenroll) · [layout（9）](#meetinglayout) · [mra（4）](#meetingmra) · [phone（3）](#meetingphone) · [poll（8）](#meetingpoll) · [real_control（9）](#meetingreal_control) · [record（7）](#meetingrecord) · [record.transcript（3）](#meetingrecordtranscript) · [rooms（12）](#meetingrooms) · [statistics（1）](#meetingstatistics) · [vip（5）](#meetingvip) · [waiting_room（2）](#meetingwaiting_room) · [webinar（7）](#meetingwebinar) · [webinar.enroll（7）](#meetingwebinarenroll)

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [取消预约会议](https://developer.work.weixin.qq.com/document/path/99048) | [`meeting.cancel`](wecom_py/api/meeting/meeting.py#L42) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/cancel` |
| [获取成员设备是否入会](https://developer.work.weixin.qq.com/document/path/98165) | [`meeting.check_device_in_meeting`](wecom_py/api/meeting/meeting.py#L68) | 企业 | 自建、自建下游 | [`CheckDeviceInMeetingResponse`](wecom_py/models/meeting/meeting.py#L144) | `POST /cgi-bin/meeting/check_device_in_meeting` |
| [创建预约会议](https://developer.work.weixin.qq.com/document/path/99104) | [`meeting.create`](wecom_py/api/meeting/meeting.py#L100) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateResponse`](wecom_py/models/meeting/meeting.py#L210) | `POST /cgi-bin/meeting/create` |
| [创建用户专属参会链接](https://developer.work.weixin.qq.com/document/path/98818) | [`meeting.create_customer_short_url`](wecom_py/api/meeting/meeting.py#L143) | 企业 | 自建、自建下游 | [`CreateCustomerShortUrlResponse`](wecom_py/models/meeting/meeting.py#L198) | `POST /cgi-bin/meeting/create_customer_short_url` |
| [获取已参会成员列表](https://developer.work.weixin.qq.com/document/path/98156) | [`meeting.get_attendee_list`](wecom_py/api/meeting/meeting.py#L174) | 企业 | 自建、自建下游 | [`GetAttendeeListResponse`](wecom_py/models/meeting/meeting.py#L253) | `POST /cgi-bin/meeting/get_attendee_list` |
| [获取用户专属参会链接](https://developer.work.weixin.qq.com/document/path/98819) | [`meeting.get_customer_short_url`](wecom_py/api/meeting/meeting.py#L217) | 企业 | 自建、自建下游 | [`GetCustomerShortUrlResponse`](wecom_py/models/meeting/meeting.py#L281) | `POST /cgi-bin/meeting/get_customer_short_url` |
| [获取会议嘉宾列表](https://developer.work.weixin.qq.com/document/path/99039) | [`meeting.get_guests`](wecom_py/api/meeting/meeting.py#L247) | 企业 | 自建、自建下游 | [`GetGuestsResponse`](wecom_py/models/meeting/meeting.py#L303) | `POST /cgi-bin/meeting/get_guests` |
| [获取会议详情](https://developer.work.weixin.qq.com/document/path/99049) | [`meeting.get_info`](wecom_py/api/meeting/meeting.py#L275) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetInfoResponse`](wecom_py/models/meeting/meeting.py#L333) | `POST /cgi-bin/meeting/get_info` |
| [获取会议受邀成员列表](https://developer.work.weixin.qq.com/document/path/98160) | [`meeting.get_invitees`](wecom_py/api/meeting/meeting.py#L306) | 企业 | 自建、自建下游 | [`GetInviteesResponse`](wecom_py/models/meeting/meeting.py#L420) | `POST /cgi-bin/meeting/get_invitees` |
| [获取会议健康度](https://developer.work.weixin.qq.com/document/path/98821) | [`meeting.get_quality`](wecom_py/api/meeting/meeting.py#L335) | 企业 | 自建、自建下游 | [`GetQualityResponse`](wecom_py/models/meeting/meeting.py#L456) | `POST /cgi-bin/meeting/get_quality` |
| [获取实时会中成员列表](https://developer.work.weixin.qq.com/document/path/98157) | [`meeting.get_real_time_attendee_list`](wecom_py/api/meeting/meeting.py#L368) | 企业 | 自建、自建下游 | [`GetRealTimeAttendeeListResponse`](wecom_py/models/meeting/meeting.py#L503) | `POST /cgi-bin/meeting/get_realtime_attendee_list` |
| [获取成员会议ID列表](https://developer.work.weixin.qq.com/document/path/99050) | [`meeting.get_user_meeting_id`](wecom_py/api/meeting/meeting.py#L408) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserMeetingIdResponse`](wecom_py/models/meeting/meeting.py#L541) | `POST /cgi-bin/meeting/get_user_meetingid` |
| [更新会议嘉宾列表](https://developer.work.weixin.qq.com/document/path/99040) | [`meeting.set_guests`](wecom_py/api/meeting/meeting.py#L439) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/set_guests` |
| [更新会议受邀成员列表](https://developer.work.weixin.qq.com/document/path/98162) | [`meeting.set_invitees`](wecom_py/api/meeting/meeting.py#L468) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/set_invitees` |
| [修改预约会议](https://developer.work.weixin.qq.com/document/path/99047) | [`meeting.update`](wecom_py/api/meeting/meeting.py#L497) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`UpdateResponse`](wecom_py/models/meeting/meeting.py#L614) | `POST /cgi-bin/meeting/update` |

#### meeting.advanced_layout

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加会议高级布局](https://developer.work.weixin.qq.com/document/path/98861) | [`meeting.advanced_layout.add`](wecom_py/api/meeting/advanced_layout.py#L24) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddResponse`](wecom_py/models/meeting/advanced_layout.py#L35) | `POST /cgi-bin/meeting/advanced_layout/add` |
| [设置高级布局](https://developer.work.weixin.qq.com/document/path/98869) | [`meeting.advanced_layout.apply`](wecom_py/api/meeting/advanced_layout.py#L50) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/advanced_layout/apply` |
| [批量删除布局](https://developer.work.weixin.qq.com/document/path/98866) | [`meeting.advanced_layout.batch_delete`](wecom_py/api/meeting/advanced_layout.py#L78) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/advanced_layout/batch_delete` |
| [获取用户布局](https://developer.work.weixin.qq.com/document/path/98865) | [`meeting.advanced_layout.get_user_layout`](wecom_py/api/meeting/advanced_layout.py#L104) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserLayoutResponse`](wecom_py/models/meeting/advanced_layout.py#L87) | `POST /cgi-bin/meeting/advanced_layout/get_user_layout` |
| [获取会议布局列表](https://developer.work.weixin.qq.com/document/path/98862) | [`meeting.advanced_layout.list`](wecom_py/api/meeting/advanced_layout.py#L133) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/meeting/advanced_layout.py#L115) | `POST /cgi-bin/meeting/advanced_layout/list` |
| [修改会议高级布局](https://developer.work.weixin.qq.com/document/path/98868) | [`meeting.advanced_layout.update`](wecom_py/api/meeting/advanced_layout.py#L158) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/advanced_layout/update` |

#### meeting.enroll

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [审批会议报名信息](https://developer.work.weixin.qq.com/document/path/98807) | [`meeting.enroll.approve`](wecom_py/api/meeting/enroll.py#L28) | 企业 | 自建、自建下游 | [`ApproveResponse`](wecom_py/models/meeting/enroll.py#L26) | `POST /cgi-bin/meeting/enroll/approve` |
| [删除会议报名信息](https://developer.work.weixin.qq.com/document/path/98817) | [`meeting.enroll.delete`](wecom_py/api/meeting/enroll.py#L58) | 企业 | 自建、自建下游 | [`DeleteResponse`](wecom_py/models/meeting/enroll.py#L48) | `POST /cgi-bin/meeting/enroll/delete` |
| [获取会议报名配置](https://developer.work.weixin.qq.com/document/path/98800) | [`meeting.enroll.get_config`](wecom_py/api/meeting/enroll.py#L87) | 企业 | 自建、自建下游 | [`GetConfigResponse`](wecom_py/models/meeting/enroll.py#L68) | `POST /cgi-bin/meeting/enroll/get_config` |
| [导入会议报名信息](https://developer.work.weixin.qq.com/document/path/98816) | [`meeting.enroll.import_`](wecom_py/api/meeting/enroll.py#L115) | 企业 | 自建、自建下游 | [`ImportResponse`](wecom_py/models/meeting/enroll.py#L100) | `POST /cgi-bin/meeting/enroll/import` |
| [获取会议报名信息](https://developer.work.weixin.qq.com/document/path/98810) | [`meeting.enroll.list`](wecom_py/api/meeting/enroll.py#L144) | 企业 | 自建、自建下游 | [`ListResponse`](wecom_py/models/meeting/enroll.py#L128) | `POST /cgi-bin/meeting/enroll/list` |
| [获取会议成员报名 ID](https://developer.work.weixin.qq.com/document/path/98794) | [`meeting.enroll.query_by_tmp_open_id`](wecom_py/api/meeting/enroll.py#L175) | 企业 | 自建、自建下游 | [`QueryByTmpOpenIdResponse`](wecom_py/models/meeting/enroll.py#L162) | `POST /cgi-bin/meeting/enroll/query_by_tmp_openid` |
| [修改会议报名配置](https://developer.work.weixin.qq.com/document/path/98797) | [`meeting.enroll.set_config`](wecom_py/api/meeting/enroll.py#L209) | 企业 | 自建、自建下游 | [`SetConfigResponse`](wecom_py/models/meeting/enroll.py#L193) | `POST /cgi-bin/meeting/enroll/set_config` |

#### meeting.layout

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加会议基础布局](https://developer.work.weixin.qq.com/document/path/98845) | [`meeting.layout.add`](wecom_py/api/meeting/layout.py#L27) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddResponse`](wecom_py/models/meeting/layout.py#L67) | `POST /cgi-bin/meeting/layout/add` |
| [添加会议背景](https://developer.work.weixin.qq.com/document/path/98851) | [`meeting.layout.add_background`](wecom_py/api/meeting/layout.py#L55) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddBackgroundResponse`](wecom_py/models/meeting/layout.py#L39) | `POST /cgi-bin/meeting/layout/add_background` |
| [批量删除会议背景](https://developer.work.weixin.qq.com/document/path/98854) | [`meeting.layout.batch_delete_background`](wecom_py/api/meeting/layout.py#L84) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/layout/batch_delete_background` |
| [删除会议背景](https://developer.work.weixin.qq.com/document/path/98853) | [`meeting.layout.delete_background`](wecom_py/api/meeting/layout.py#L112) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/layout/delete_background` |
| [获取会议背景列表](https://developer.work.weixin.qq.com/document/path/98856) | [`meeting.layout.list_background`](wecom_py/api/meeting/layout.py#L140) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListBackgroundResponse`](wecom_py/models/meeting/layout.py#L115) | `POST /cgi-bin/meeting/layout/list_background` |
| [获取布局模板列表](https://developer.work.weixin.qq.com/document/path/98844) | [`meeting.layout.list_template`](wecom_py/api/meeting/layout.py#L167) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListTemplateResponse`](wecom_py/models/meeting/layout.py#L129) | `GET /cgi-bin/meeting/layout/list_template` |
| [设置会议默认布局](https://developer.work.weixin.qq.com/document/path/98847) | [`meeting.layout.set_default`](wecom_py/api/meeting/layout.py#L187) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/layout/set_default` |
| [设置会议默认背景](https://developer.work.weixin.qq.com/document/path/98852) | [`meeting.layout.set_default_background`](wecom_py/api/meeting/layout.py#L213) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/layout/set_default_background` |
| [修改会议基础布局](https://developer.work.weixin.qq.com/document/path/98846) | [`meeting.layout.update`](wecom_py/api/meeting/layout.py#L241) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/layout/update` |

#### meeting.mra

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [挂断 MRA 呼叫](https://developer.work.weixin.qq.com/document/path/98789) | [`meeting.mra.hang_up`](wecom_py/api/meeting/mra.py#L20) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/mra/hangup` |
| [获取 MRA 状态信息](https://developer.work.weixin.qq.com/document/path/98786) | [`meeting.mra.query_status`](wecom_py/api/meeting/mra.py#L49) | 企业 | 自建、自建下游 | [`QueryStatusResponse`](wecom_py/models/meeting/mra.py#L46) | `POST /cgi-bin/meeting/mra/query_status` |
| [切换 MRA 默认布局](https://developer.work.weixin.qq.com/document/path/98787) | [`meeting.mra.set_default_layout`](wecom_py/api/meeting/mra.py#L78) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/mra/set_default_layout` |
| [设置 MRA 举手或手放下](https://developer.work.weixin.qq.com/document/path/98788) | [`meeting.mra.set_raise_hand`](wecom_py/api/meeting/mra.py#L112) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/mra/set_raise_hand` |

#### meeting.phone

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [批量外呼](https://developer.work.weixin.qq.com/document/path/98823) | [`meeting.phone.call_out`](wecom_py/api/meeting/phone.py#L20) | 企业 | 自建、自建下游 | [`CallOutResponse`](wecom_py/models/meeting/phone.py#L37) | `POST /cgi-bin/meeting/phone/callout` |
| [获取会议的外呼状态](https://developer.work.weixin.qq.com/document/path/98824) | [`meeting.phone.get_call_out_status`](wecom_py/api/meeting/phone.py#L49) | 企业 | 自建、自建下游 | [`GetCallOutStatusResponse`](wecom_py/models/meeting/phone.py#L67) | `POST /cgi-bin/meeting/phone/get_callout_status` |
| [获取电话入会的成员ID](https://developer.work.weixin.qq.com/document/path/98825) | [`meeting.phone.get_tmp_open_id`](wecom_py/api/meeting/phone.py#L81) | 企业 | 自建、自建下游 | [`GetTmpOpenIdResponse`](wecom_py/models/meeting/phone.py#L97) | `POST /cgi-bin/meeting/phone/get_tmp_openid` |

#### meeting.poll

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建会议投票主题](https://developer.work.weixin.qq.com/document/path/98834) | [`meeting.poll.create_theme`](wecom_py/api/meeting/poll.py#L28) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateThemeResponse`](wecom_py/models/meeting/poll.py#L48) | `POST /cgi-bin/meeting/poll/create_theme` |
| [删除会议投票](https://developer.work.weixin.qq.com/document/path/98839) | [`meeting.poll.delete`](wecom_py/api/meeting/poll.py#L60) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/poll/delete` |
| [结束会议投票](https://developer.work.weixin.qq.com/document/path/98841) | [`meeting.poll.finish`](wecom_py/api/meeting/poll.py#L97) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/poll/finish` |
| [获取会议投票详情](https://developer.work.weixin.qq.com/document/path/98838) | [`meeting.poll.get_poll_detail`](wecom_py/api/meeting/poll.py#L126) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetPollDetailResponse`](wecom_py/models/meeting/poll.py#L110) | `POST /cgi-bin/meeting/poll/get_poll_detail` |
| [获取会议投票列表](https://developer.work.weixin.qq.com/document/path/98836) | [`meeting.poll.get_poll_list`](wecom_py/api/meeting/poll.py#L156) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetPollListResponse`](wecom_py/models/meeting/poll.py#L150) | `POST /cgi-bin/meeting/poll/get_poll_list` |
| [获取会议投票主题信息](https://developer.work.weixin.qq.com/document/path/98837) | [`meeting.poll.get_theme_info`](wecom_py/api/meeting/poll.py#L183) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetThemeInfoResponse`](wecom_py/models/meeting/poll.py#L178) | `POST /cgi-bin/meeting/poll/get_theme_info` |
| [发起会议投票](https://developer.work.weixin.qq.com/document/path/98840) | [`meeting.poll.start`](wecom_py/api/meeting/poll.py#L213) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StartResponse`](wecom_py/models/meeting/poll.py#L212) | `POST /cgi-bin/meeting/poll/start` |
| [修改会议投票主题](https://developer.work.weixin.qq.com/document/path/98835) | [`meeting.poll.update_theme`](wecom_py/api/meeting/poll.py#L241) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/poll/update_theme` |

#### meeting.real_control

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [关闭成员屏幕共享](https://developer.work.weixin.qq.com/document/path/98185) | [`meeting.real_control.close_screen_share`](wecom_py/api/meeting/real_control.py#L24) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/realcontrol/close_screen_share` |
| [结束会议](https://developer.work.weixin.qq.com/document/path/98187) | [`meeting.real_control.dismiss`](wecom_py/api/meeting/real_control.py#L55) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/realcontrol/dismiss` |
| [移出成员](https://developer.work.weixin.qq.com/document/path/98181) | [`meeting.real_control.kick_out_users`](wecom_py/api/meeting/real_control.py#L85) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/realcontrol/kickout_users` |
| [管理等候室成员](https://developer.work.weixin.qq.com/document/path/98186) | [`meeting.real_control.manage_waiting_room_users`](wecom_py/api/meeting/real_control.py#L115) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/realcontrol/manage_waiting_room_users` |
| [静音成员](https://developer.work.weixin.qq.com/document/path/98184) | [`meeting.real_control.mute_user`](wecom_py/api/meeting/real_control.py#L148) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/realcontrol/mute_user` |
| [管理会中设置](https://developer.work.weixin.qq.com/document/path/98175) | [`meeting.real_control.set`](wecom_py/api/meeting/real_control.py#L178) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/realcontrol/set` |
| [管理联席主持人](https://developer.work.weixin.qq.com/document/path/98180) | [`meeting.real_control.set_co_host`](wecom_py/api/meeting/real_control.py#L222) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/realcontrol/set_cohost` |
| [修改成员在会中显示的昵称](https://developer.work.weixin.qq.com/document/path/98188) | [`meeting.real_control.set_nicknames`](wecom_py/api/meeting/real_control.py#L252) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/realcontrol/set_nicknames` |
| [关闭或开启成员视频](https://developer.work.weixin.qq.com/document/path/98189) | [`meeting.real_control.switch_user_video`](wecom_py/api/meeting/real_control.py#L282) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/realcontrol/switch_user_video` |

#### meeting.record

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [删除会议录制](https://developer.work.weixin.qq.com/document/path/98206) | [`meeting.record.delete`](wecom_py/api/meeting/record/record.py#L26) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/record/delete` |
| [删除单个录制文件](https://developer.work.weixin.qq.com/document/path/98207) | [`meeting.record.delete_file`](wecom_py/api/meeting/record/record.py#L55) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/record/delete_file` |
| [获取单个录制文件详情](https://developer.work.weixin.qq.com/document/path/98205) | [`meeting.record.get_file`](wecom_py/api/meeting/record/record.py#L84) | 企业 | 自建、自建下游 | [`GetFileResponse`](wecom_py/models/meeting/record/record.py#L102) | `POST /cgi-bin/meeting/record/get_file` |
| [获取会议录制地址](https://developer.work.weixin.qq.com/document/path/98196) | [`meeting.record.get_file_list`](wecom_py/api/meeting/record/record.py#L115) | 企业 | 自建、自建下游 | [`GetFileListResponse`](wecom_py/models/meeting/record/record.py#L82) | `POST /cgi-bin/meeting/record/get_file_list` |
| [获取录制文件访问统计](https://developer.work.weixin.qq.com/document/path/98209) | [`meeting.record.get_statistics`](wecom_py/api/meeting/record/record.py#L148) | 企业 | 自建、自建下游 | [`GetStatisticsResponse`](wecom_py/models/meeting/record/record.py#L166) | `POST /cgi-bin/meeting/record/get_statistics` |
| [获取会议录制列表](https://developer.work.weixin.qq.com/document/path/98192) | [`meeting.record.list`](wecom_py/api/meeting/record/record.py#L187) | 企业 | 自建、自建下游 | [`ListResponse`](wecom_py/models/meeting/record/record.py#L200) | `POST /cgi-bin/meeting/record/list` |
| [修改会议录制共享设置](https://developer.work.weixin.qq.com/document/path/98208) | [`meeting.record.update_sharing_config`](wecom_py/api/meeting/record/record.py#L228) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/record/update_sharing_config` |

#### meeting.record.transcript

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取录制转写详情](https://developer.work.weixin.qq.com/document/path/98211) | [`meeting.record.transcript.get_detail`](wecom_py/api/meeting/record/transcript.py#L20) | 企业 | 自建、自建下游 | [`GetDetailResponse`](wecom_py/models/meeting/record/transcript.py#L27) | `POST /cgi-bin/meeting/record/transcript/get_detail` |
| [获取录制转写段落信息](https://developer.work.weixin.qq.com/document/path/98212) | [`meeting.record.transcript.get_paragraph_list`](wecom_py/api/meeting/record/transcript.py#L51) | 企业 | 自建、自建下游 | [`GetParagraphListResponse`](wecom_py/models/meeting/record/transcript.py#L55) | `POST /cgi-bin/meeting/record/transcript/get_paragraph_list` |
| [获取录制转写搜索结果](https://developer.work.weixin.qq.com/document/path/98213) | [`meeting.record.transcript.search`](wecom_py/api/meeting/record/transcript.py#L82) | 企业 | 自建、自建下游 | [`SearchResponse`](wecom_py/models/meeting/record/transcript.py#L83) | `POST /cgi-bin/meeting/record/transcript/search` |

#### meeting.rooms

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [预定Rooms会议室](https://developer.work.weixin.qq.com/document/path/98791) | [`meeting.rooms.book`](wecom_py/api/meeting/rooms.py#L37) | 企业 | 自建、自建下游 | [`BookResponse`](wecom_py/models/meeting/rooms.py#L38) | `POST /cgi-bin/meeting/rooms/book` |
| [呼叫Rooms会议室](https://developer.work.weixin.qq.com/document/path/98804) | [`meeting.rooms.call`](wecom_py/api/meeting/rooms.py#L67) | 企业 | 自建、自建下游 | [`CallResponse`](wecom_py/models/meeting/rooms.py#L64) | `POST /cgi-bin/meeting/rooms/call` |
| [取消呼叫Rooms会议室](https://developer.work.weixin.qq.com/document/path/98805) | [`meeting.rooms.cancel_call`](wecom_py/api/meeting/rooms.py#L101) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/rooms/cancel_call` |
| [获取Rooms会议室配置项](https://developer.work.weixin.qq.com/document/path/98802) | [`meeting.rooms.get_config`](wecom_py/api/meeting/rooms.py#L133) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetConfigResponse`](wecom_py/models/meeting/rooms.py#L100) | `POST /cgi-bin/meeting/rooms/get_config` |
| [获取Rooms会议室详情](https://developer.work.weixin.qq.com/document/path/98793) | [`meeting.rooms.get_info`](wecom_py/api/meeting/rooms.py#L158) | 企业 | 自建、自建下游 | [`GetInfoResponse`](wecom_py/models/meeting/rooms.py#L126) | `POST /cgi-bin/meeting/rooms/get_info` |
| [获取Rooms会议室资源](https://developer.work.weixin.qq.com/document/path/98809) | [`meeting.rooms.get_inventory`](wecom_py/api/meeting/rooms.py#L186) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetInventoryResponse`](wecom_py/models/meeting/rooms.py#L156) | `POST /cgi-bin/meeting/rooms/get_inventory` |
| [获取Rooms会议室应答状态](https://developer.work.weixin.qq.com/document/path/98806) | [`meeting.rooms.get_response_status`](wecom_py/api/meeting/rooms.py#L210) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetResponseStatusResponse`](wecom_py/models/meeting/rooms.py#L190) | `POST /cgi-bin/meeting/rooms/get_response_status` |
| [获取Rooms会议室列表](https://developer.work.weixin.qq.com/document/path/98795) | [`meeting.rooms.list`](wecom_py/api/meeting/rooms.py#L243) | 企业 | 自建、自建下游 | [`ListResponse`](wecom_py/models/meeting/rooms.py#L321) | `POST /cgi-bin/meeting/rooms/list` |
| [获取控制器列表](https://developer.work.weixin.qq.com/document/path/98799) | [`meeting.rooms.list_controllers`](wecom_py/api/meeting/rooms.py#L273) | 企业 | 自建、自建下游 | [`ListControllersResponse`](wecom_py/models/meeting/rooms.py#L230) | `POST /cgi-bin/meeting/rooms/list_controllers` |
| [获取设备列表](https://developer.work.weixin.qq.com/document/path/98798) | [`meeting.rooms.list_devices`](wecom_py/api/meeting/rooms.py#L305) | 企业 | 自建、自建下游 | [`ListDevicesResponse`](wecom_py/models/meeting/rooms.py#L263) | `POST /cgi-bin/meeting/rooms/list_devices` |
| [获取Rooms会议室下的会议列表](https://developer.work.weixin.qq.com/document/path/98796) | [`meeting.rooms.list_meetings`](wecom_py/api/meeting/rooms.py#L335) | 企业 | 自建、自建下游 | [`ListMeetingsResponse`](wecom_py/models/meeting/rooms.py#L302) | `POST /cgi-bin/meeting/rooms/list_meetings` |
| [释放Rooms会议室](https://developer.work.weixin.qq.com/document/path/98792) | [`meeting.rooms.release`](wecom_py/api/meeting/rooms.py#L372) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/rooms/release` |

#### meeting.statistics

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取会议发起记录](https://developer.work.weixin.qq.com/document/path/99651) | [`meeting.statistics.get_start_list`](wecom_py/api/meeting/statistics.py#L16) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetStartListResponse`](wecom_py/models/meeting/statistics.py#L29) | `POST /cgi-bin/meeting/statistics/get_start_list` |

#### meeting.vip

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [查询分配高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99508) | [`meeting.vip.get_batch_add_job_result`](wecom_py/api/meeting/vip.py#L25) | 企业 | 自建、自建下游 | [`BatchAddJobResultResponse`](wecom_py/models/meeting/vip.py#L21) | `POST /cgi-bin/meeting/vip/batch_add_job_result` |
| [查询取消高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99509) | [`meeting.vip.get_batch_del_job_result`](wecom_py/api/meeting/vip.py#L55) | 企业 | 自建、自建下游 | [`BatchDelJobResultResponse`](wecom_py/models/meeting/vip.py#L41) | `POST /cgi-bin/meeting/vip/batch_del_job_result` |
| [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99510) | [`meeting.vip.list`](wecom_py/api/meeting/vip.py#L85) | 企业 | 自建、自建下游 | [`ListResponse`](wecom_py/models/meeting/vip.py#L63) | `POST /cgi-bin/meeting/vip/list` |
| [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99508) | [`meeting.vip.submit_batch_add_job`](wecom_py/api/meeting/vip.py#L114) | 企业 | 自建、自建下游 | [`SubmitBatchAddJobResponse`](wecom_py/models/meeting/vip.py#L91) | `POST /cgi-bin/meeting/vip/submit_batch_add_job` |
| [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99509) | [`meeting.vip.submit_batch_del_job`](wecom_py/api/meeting/vip.py#L144) | 企业 | 自建、自建下游 | [`SubmitBatchDelJobResponse`](wecom_py/models/meeting/vip.py#L121) | `POST /cgi-bin/meeting/vip/submit_batch_del_job` |

#### meeting.waiting_room

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取实时等候室成员列表](https://developer.work.weixin.qq.com/document/path/98163) | [`meeting.waiting_room.get_current_user_list`](wecom_py/api/meeting/waiting_room.py#L18) | 企业 | 自建、自建下游 | [`GetCurrentUserListResponse`](wecom_py/models/meeting/waiting_room.py#L25) | `POST /cgi-bin/meeting/waitingroom/get_current_user_list` |
| [获取等候室成员记录](https://developer.work.weixin.qq.com/document/path/98164) | [`meeting.waiting_room.get_user_list`](wecom_py/api/meeting/waiting_room.py#L50) | 企业 | 自建、自建下游 | [`GetUserListResponse`](wecom_py/models/meeting/waiting_room.py#L57) | `POST /cgi-bin/meeting/waitingroom/get_user_list` |

#### meeting.webinar

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [取消网络研讨会](https://developer.work.weixin.qq.com/document/path/98870) | [`meeting.webinar.cancel`](wecom_py/api/meeting/webinar/webinar.py#L26) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/webinar/cancel` |
| [创建网络研讨会](https://developer.work.weixin.qq.com/document/path/98842) | [`meeting.webinar.create`](wecom_py/api/meeting/webinar/webinar.py#L54) | 企业 | 自建、自建下游 | [`CreateResponse`](wecom_py/models/meeting/webinar/webinar.py#L115) | `POST /cgi-bin/meeting/webinar/create` |
| [获取网络研讨会详情](https://developer.work.weixin.qq.com/document/path/98860) | [`meeting.webinar.get`](wecom_py/api/meeting/webinar/webinar.py#L111) | 企业 | 自建、自建下游 | [`GetResponse`](wecom_py/models/meeting/webinar/webinar.py#L159) | `POST /cgi-bin/meeting/webinar/get` |
| [获取网络研讨会嘉宾列表](https://developer.work.weixin.qq.com/document/path/98871) | [`meeting.webinar.list_guest`](wecom_py/api/meeting/webinar/webinar.py#L144) | 企业 | 自建、自建下游 | [`ListGuestResponse`](wecom_py/models/meeting/webinar/webinar.py#L250) | `POST /cgi-bin/meeting/webinar/list_guest` |
| [修改网络研讨会](https://developer.work.weixin.qq.com/document/path/98843) | [`meeting.webinar.update`](wecom_py/api/meeting/webinar/webinar.py#L177) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/webinar/update` |
| [更新网络研讨会嘉宾列表](https://developer.work.weixin.qq.com/document/path/98872) | [`meeting.webinar.update_guest_list`](wecom_py/api/meeting/webinar/webinar.py#L234) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/webinar/update_guest_list` |
| [管理网络研讨会暖场配置](https://developer.work.weixin.qq.com/document/path/98882) | [`meeting.webinar.update_warm_up`](wecom_py/api/meeting/webinar/webinar.py#L265) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/meeting/webinar/update_warm_up` |

#### meeting.webinar.enroll

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [审批网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98877) | [`meeting.webinar.enroll.approve`](wecom_py/api/meeting/webinar/enroll.py#L28) | 企业 | 自建、自建下游 | [`ApproveResponse`](wecom_py/models/meeting/webinar/enroll.py#L26) | `POST /cgi-bin/meeting/webinar/enroll/approve` |
| [删除网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98881) | [`meeting.webinar.enroll.delete`](wecom_py/api/meeting/webinar/enroll.py#L58) | 企业 | 自建、自建下游 | [`DeleteResponse`](wecom_py/models/meeting/webinar/enroll.py#L48) | `POST /cgi-bin/meeting/webinar/enroll/delete` |
| [获取网络研讨会报名配置](https://developer.work.weixin.qq.com/document/path/98874) | [`meeting.webinar.enroll.get_config`](wecom_py/api/meeting/webinar/enroll.py#L87) | 企业 | 自建、自建下游 | [`GetConfigResponse`](wecom_py/models/meeting/webinar/enroll.py#L68) | `POST /cgi-bin/meeting/webinar/enroll/get_config` |
| [导入网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98880) | [`meeting.webinar.enroll.import_`](wecom_py/api/meeting/webinar/enroll.py#L115) | 企业 | 自建、自建下游 | [`ImportResponse`](wecom_py/models/meeting/webinar/enroll.py#L100) | `POST /cgi-bin/meeting/webinar/enroll/import` |
| [获取网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98876) | [`meeting.webinar.enroll.list`](wecom_py/api/meeting/webinar/enroll.py#L144) | 企业 | 自建、自建下游 | [`ListResponse`](wecom_py/models/meeting/webinar/enroll.py#L128) | `POST /cgi-bin/meeting/webinar/enroll/list` |
| [获取网络研讨会成员报名 ID](https://developer.work.weixin.qq.com/document/path/98873) | [`meeting.webinar.enroll.query_by_tmp_open_id`](wecom_py/api/meeting/webinar/enroll.py#L175) | 企业 | 自建、自建下游 | [`QueryByTmpOpenIdResponse`](wecom_py/models/meeting/webinar/enroll.py#L162) | `POST /cgi-bin/meeting/webinar/enroll/query_by_tmp_openid` |
| [修改网络研讨会报名配置](https://developer.work.weixin.qq.com/document/path/98875) | [`meeting.webinar.enroll.set_config`](wecom_py/api/meeting/webinar/enroll.py#L209) | 企业 | 自建、自建下游 | [`SetConfigResponse`](wecom_py/models/meeting/webinar/enroll.py#L193) | `POST /cgi-bin/meeting/webinar/enroll/set_config` |

### living

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [取消预约直播](https://developer.work.weixin.qq.com/document/path/93638) | [`living.cancel`](wecom_py/api/living.py#L33) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/living/cancel` |
| [创建预约直播](https://developer.work.weixin.qq.com/document/path/93637) | [`living.create`](wecom_py/api/living.py#L58) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateResponse`](wecom_py/models/living.py#L69) | `POST /cgi-bin/living/create` |
| [删除直播回放](https://developer.work.weixin.qq.com/document/path/93743) | [`living.delete_replay_data`](wecom_py/api/living.py#L97) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/living/delete_replay_data` |
| [获取在微信中观看直播及回放的凭证](https://developer.work.weixin.qq.com/document/path/93641) | [`living.get_living_code`](wecom_py/api/living.py#L124) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetLivingCodeResponse`](wecom_py/models/living.py#L105) | `POST /cgi-bin/living/get_living_code` |
| [获取直播详情](https://developer.work.weixin.qq.com/document/path/93635) | [`living.get_living_info`](wecom_py/api/living.py#L153) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetLivingInfoResponse`](wecom_py/models/living.py#L117) | `GET /cgi-bin/living/get_living_info` |
| [获取跳转小程序商城的直播观众信息](https://developer.work.weixin.qq.com/document/path/94442) | [`living.get_living_share_info`](wecom_py/api/living.py#L178) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetLivingShareInfoResponse`](wecom_py/models/living.py#L137) | `POST /cgi-bin/living/get_living_share_info` |
| [获取老师直播ID列表](https://developer.work.weixin.qq.com/document/path/93739) | [`living.get_user_all_living_id`](wecom_py/api/living.py#L206) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserAllLivingIdResponse`](wecom_py/models/living.py#L185) | `POST /cgi-bin/living/get_user_all_livingid` |
| [获取成员直播ID列表](https://developer.work.weixin.qq.com/document/path/92735) | [`living.get_user_living_id`](wecom_py/api/living.py#L235) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetUserLivingIdResponse`](wecom_py/models/living.py#L220) | `POST /cgi-bin/living/get_user_livingid` |
| [获取直播观看明细](https://developer.work.weixin.qq.com/document/path/93636) | [`living.get_watch_stat`](wecom_py/api/living.py#L266) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetWatchStatResponse`](wecom_py/models/living.py#L251) | `POST /cgi-bin/living/get_watch_stat` |
| [修改预约直播](https://developer.work.weixin.qq.com/document/path/93640) | [`living.modify`](wecom_py/api/living.py#L294) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/living/modify` |

### dial

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取公费电话拨打记录](https://developer.work.weixin.qq.com/document/path/93662) | [`dial.get_dial_record`](wecom_py/api/dial.py#L14) | 企业 | 自建、自建下游 | [`GetDialRecordResponse`](wecom_py/models/dial.py#L27) | `POST /cgi-bin/dial/get_dial_record` |

### pstn_cc

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [发起语音电话](https://developer.work.weixin.qq.com/document/path/91627) | [`pstn_cc.call`](wecom_py/api/pstn_cc.py#L18) | 企业 | 自建、自建下游 | [`CallResponse`](wecom_py/models/pstn_cc.py#L21) | `POST /cgi-bin/pstncc/call` |
| [获取接听状态](https://developer.work.weixin.qq.com/document/path/91628) | [`pstn_cc.get_states`](wecom_py/api/pstn_cc.py#L46) | 企业 | 自建、自建下游 | [`GetStatesResponse`](wecom_py/models/pstn_cc.py#L45) | `POST /cgi-bin/pstncc/getstates` |

## 服务与收款

### advanced_api

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [取消订单](https://developer.work.weixin.qq.com/document/path/100298) | [`advanced_api.cancel_order`](wecom_py/api/advanced_api.py#L26) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/advanced_api/cancel_order` |
| [为企业下单购买高级接口](https://developer.work.weixin.qq.com/document/path/100297) | [`advanced_api.create_order`](wecom_py/api/advanced_api.py#L52) | 服务商 | 服务商 | [`CreateOrderResponse`](wecom_py/models/advanced_api.py#L82) | `POST /cgi-bin/advanced_api/create_order` |
| [获取企业已购信息](https://developer.work.weixin.qq.com/document/path/100302) | [`advanced_api.get_corp_buy_info`](wecom_py/api/advanced_api.py#L92) | 服务商 | 服务商 | [`GetCorpBuyInfoResponse`](wecom_py/models/advanced_api.py#L104) | `POST /cgi-bin/advanced_api/get_corp_buy_info` |
| [获取订单详情](https://developer.work.weixin.qq.com/document/path/100301) | [`advanced_api.get_order`](wecom_py/api/advanced_api.py#L121) | 服务商 | 服务商 | [`GetOrderResponse`](wecom_py/models/advanced_api.py#L134) | `POST /cgi-bin/advanced_api/get_order` |
| [获取订单列表](https://developer.work.weixin.qq.com/document/path/100300) | [`advanced_api.list_order`](wecom_py/api/advanced_api.py#L147) | 服务商 | 服务商 | [`ListOrderResponse`](wecom_py/models/advanced_api.py#L164) | `POST /cgi-bin/advanced_api/list_order` |
| [使用余额支付订单](https://developer.work.weixin.qq.com/document/path/100299) | [`advanced_api.submit_pay`](wecom_py/api/advanced_api.py#L185) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/advanced_api/submit_pay` |

### advanced_feature

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [批量获取申请单ID](https://developer.work.weixin.qq.com/document/path/99883) | [`advanced_feature.get_apply_id_list`](wecom_py/api/advanced_feature.py#L20) | 企业 | 自建、自建下游 | [`GetApplyIdListResponse`](wecom_py/models/advanced_feature.py#L58) | `POST /cgi-bin/advanced_feature/get_apply_id_list` |
| [获取申请单详细信息](https://developer.work.weixin.qq.com/document/path/99885) | [`advanced_feature.get_approval_info`](wecom_py/api/advanced_feature.py#L55) | 企业 | 自建、自建下游 | [`GetApprovalInfoResponse`](wecom_py/models/advanced_feature.py#L82) | `POST /cgi-bin/advanced_feature/get_approval_info` |
| [设置审批单审批信息](https://developer.work.weixin.qq.com/document/path/99880) | [`advanced_feature.set_approval_detail`](wecom_py/api/advanced_feature.py#L85) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/advanced_feature/set_approval_detail` |

### card

#### card.invoice.reimburse

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [查询电子发票](https://developer.work.weixin.qq.com/document/path/90284) | [`card.invoice.reimburse.get_invoice_info`](wecom_py/api/card/invoice/reimburse.py#L21) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetInvoiceInfoResponse`](wecom_py/models/card/invoice/reimburse.py#L36) | `POST /cgi-bin/card/invoice/reimburse/getinvoiceinfo` |
| [批量查询电子发票](https://developer.work.weixin.qq.com/document/path/90287) | [`card.invoice.reimburse.get_invoice_info_batch`](wecom_py/api/card/invoice/reimburse.py#L49) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetInvoiceInfoBatchResponse`](wecom_py/models/card/invoice/reimburse.py#L70) | `POST /cgi-bin/card/invoice/reimburse/getinvoiceinfobatch` |
| [更新发票状态](https://developer.work.weixin.qq.com/document/path/90285) | [`card.invoice.reimburse.update_invoice_status`](wecom_py/api/card/invoice/reimburse.py#L76) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/card/invoice/reimburse/updateinvoicestatus` |
| [批量更新发票状态](https://developer.work.weixin.qq.com/document/path/90286) | [`card.invoice.reimburse.update_status_batch`](wecom_py/api/card/invoice/reimburse.py#L105) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/card/invoice/reimburse/updatestatusbatch` |

### license

[license（4）](#license) · [account（9）](#licenseaccount) · [order（13）](#licenseorder)

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取应用的接口许可状态](https://developer.work.weixin.qq.com/document/path/95844) | [`license.get_app_license_info`](wecom_py/api/license/license.py#L22) | 服务商 | 服务商 | [`GetAppLicenseInfoResponse`](wecom_py/models/license/license.py#L25) | `POST /cgi-bin/license/get_app_license_info` |
| [查询企业的许可自动激活状态](https://developer.work.weixin.qq.com/document/path/95874) | [`license.get_auto_active_status`](wecom_py/api/license/license.py#L52) | 服务商 | 服务商 | [`GetAutoActiveStatusResponse`](wecom_py/models/license/license.py#L51) | `POST /cgi-bin/license/get_auto_active_status` |
| [设置企业的许可自动激活状态](https://developer.work.weixin.qq.com/document/path/95873) | [`license.set_auto_active_status`](wecom_py/api/license/license.py#L80) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/license/set_auto_active_status` |
| [民生优惠条件查询](https://developer.work.weixin.qq.com/document/path/96515) | [`license.support_policy_query`](wecom_py/api/license/license.py#L109) | 服务商 | 服务商 | [`SupportPolicyQueryResponse`](wecom_py/models/license/license.py#L85) | `POST /cgi-bin/license/support_policy_query` |

#### license.account

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [激活账号](https://developer.work.weixin.qq.com/document/path/95553) | [`license.account.active_account`](wecom_py/api/license/account.py#L31) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/license/active_account` |
| [指定账号类型激活](https://developer.work.weixin.qq.com/document/path/95553) | [`license.account.active_account_by_type`](wecom_py/api/license/account.py#L59) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/license/active_account_by_type` |
| [批量激活账号](https://developer.work.weixin.qq.com/document/path/95553) | [`license.account.batch_active_account`](wecom_py/api/license/account.py#L89) | 服务商 | 服务商 | [`BatchActiveAccountResponse`](wecom_py/models/license/account.py#L91) | `POST /cgi-bin/license/batch_active_account` |
| [批量获取激活码详情](https://developer.work.weixin.qq.com/document/path/95552) | [`license.account.batch_get_active_info_by_code`](wecom_py/api/license/account.py#L118) | 服务商 | 服务商 | [`BatchGetActiveInfoByCodeResponse`](wecom_py/models/license/account.py#L113) | `POST /cgi-bin/license/batch_get_active_info_by_code` |
| [分配激活码给下游/下级企业](https://developer.work.weixin.qq.com/document/path/96059) | [`license.account.batch_share_active_code`](wecom_py/api/license/account.py#L147) | 服务商 | 服务商 | [`BatchShareActiveCodeResponse`](wecom_py/models/license/account.py#L145) | `POST /cgi-bin/license/batch_share_active_code` |
| [账号继承](https://developer.work.weixin.qq.com/document/path/95673) | [`license.account.batch_transfer_license`](wecom_py/api/license/account.py#L180) | 服务商 | 服务商 | [`BatchTransferLicenseResponse`](wecom_py/models/license/account.py#L169) | `POST /cgi-bin/license/batch_transfer_license` |
| [获取激活码详情](https://developer.work.weixin.qq.com/document/path/95552) | [`license.account.get_active_info_by_code`](wecom_py/api/license/account.py#L209) | 服务商 | 服务商 | [`GetActiveInfoByCodeResponse`](wecom_py/models/license/account.py#L193) | `POST /cgi-bin/license/get_active_info_by_code` |
| [获取成员的激活详情](https://developer.work.weixin.qq.com/document/path/95555) | [`license.account.get_active_info_by_user`](wecom_py/api/license/account.py#L238) | 服务商 | 服务商 | [`GetActiveInfoByUserResponse`](wecom_py/models/license/account.py#L215) | `POST /cgi-bin/license/get_active_info_by_user` |
| [获取企业的账号列表](https://developer.work.weixin.qq.com/document/path/95544) | [`license.account.list_actived_account`](wecom_py/api/license/account.py#L267) | 服务商 | 服务商 | [`ListActivedAccountResponse`](wecom_py/models/license/account.py#L243) | `POST /cgi-bin/license/list_actived_account` |

#### license.order

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [取消订单](https://developer.work.weixin.qq.com/document/path/96106) | [`license.order.cancel_order`](wecom_py/api/license/order.py#L40) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/license/cancel_order` |
| [下单购买账号](https://developer.work.weixin.qq.com/document/path/95644) | [`license.order.create_new_order`](wecom_py/api/license/order.py#L67) | 服务商 | 服务商 | [`CreateNewOrderResponse`](wecom_py/models/license/order.py#L172) | `POST /cgi-bin/license/create_new_order` |
| [创建多企业新购任务](https://developer.work.weixin.qq.com/document/path/98892) | [`license.order.create_new_order_job`](wecom_py/api/license/order.py#L108) | 服务商 | 服务商 | [`CreateNewOrderJobResponse`](wecom_py/models/license/order.py#L154) | `POST /cgi-bin/license/create_new_order_job` |
| [创建续期任务](https://developer.work.weixin.qq.com/document/path/95646) | [`license.order.create_renew_order_job`](wecom_py/api/license/order.py#L143) | 服务商 | 服务商 | [`CreateRenewOrderJobResponse`](wecom_py/models/license/order.py#L196) | `POST /cgi-bin/license/create_renew_order_job` |
| [获取多企业新购订单提交结果](https://developer.work.weixin.qq.com/document/path/98892) | [`license.order.get_new_order_job_result`](wecom_py/api/license/order.py#L174) | 服务商 | 服务商 | [`NewOrderJobResultResponse`](wecom_py/models/license/order.py#L342) | `POST /cgi-bin/license/new_order_job_result` |
| [获取订单详情](https://developer.work.weixin.qq.com/document/path/95648) | [`license.order.get_order`](wecom_py/api/license/order.py#L202) | 服务商 | 服务商 | [`GetOrderResponse`](wecom_py/models/license/order.py#L224) | `POST /cgi-bin/license/get_order` |
| [获取订单支付结果](https://developer.work.weixin.qq.com/document/path/99415) | [`license.order.get_pay_job_result`](wecom_py/api/license/order.py#L228) | 服务商 | 服务商 | [`PayJobResultResponse`](wecom_py/models/license/order.py#L368) | `POST /cgi-bin/license/pay_job_result` |
| [获取多企业订单详情](https://developer.work.weixin.qq.com/document/path/98893) | [`license.order.get_union_order`](wecom_py/api/license/order.py#L256) | 服务商 | 服务商 | [`GetUnionOrderResponse`](wecom_py/models/license/order.py#L248) | `POST /cgi-bin/license/get_union_order` |
| [获取订单列表](https://developer.work.weixin.qq.com/document/path/95647) | [`license.order.list_order`](wecom_py/api/license/order.py#L286) | 服务商 | 服务商 | [`ListOrderResponse`](wecom_py/models/license/order.py#L316) | `POST /cgi-bin/license/list_order` |
| [获取订单中的账号列表](https://developer.work.weixin.qq.com/document/path/95649) | [`license.order.list_order_account`](wecom_py/api/license/order.py#L325) | 服务商 | 服务商 | [`ListOrderAccountResponse`](wecom_py/models/license/order.py#L282) | `POST /cgi-bin/license/list_order_account` |
| [提交多企业新购订单](https://developer.work.weixin.qq.com/document/path/98892) | [`license.order.submit_new_order_job`](wecom_py/api/license/order.py#L355) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/license/submit_new_order_job` |
| [提交续期订单](https://developer.work.weixin.qq.com/document/path/95646) | [`license.order.submit_order_job`](wecom_py/api/license/order.py#L386) | 服务商 | 服务商 | [`SubmitOrderJobResponse`](wecom_py/models/license/order.py#L408) | `POST /cgi-bin/license/submit_order_job` |
| [提交余额支付订单任务](https://developer.work.weixin.qq.com/document/path/99415) | [`license.order.submit_pay_job`](wecom_py/api/license/order.py#L418) | 服务商 | 服务商 | [`SubmitPayJobResponse`](wecom_py/models/license/order.py#L430) | `POST /cgi-bin/license/submit_pay_job` |

### external_pay

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取对外收款记录](https://developer.work.weixin.qq.com/document/path/93667) | [`external_pay.get_bill_list`](wecom_py/api/external_pay.py#L24) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetBillListResponse`](wecom_py/models/external_pay.py#L44) | `POST /cgi-bin/externalpay/get_bill_list` |
| [获取资金流水](https://developer.work.weixin.qq.com/document/path/98100) | [`external_pay.get_fund_flow`](wecom_py/api/external_pay.py#L59) | 企业 | 自建、自建下游 | [`GetFundFlowResponse`](wecom_py/models/external_pay.py#L77) | `POST /cgi-bin/externalpay/get_fund_flow` |
| [查询商户号详情](https://developer.work.weixin.qq.com/document/path/93666) | [`external_pay.get_merchant`](wecom_py/api/external_pay.py#L124) | 企业 | 自建、自建下游 | [`GetMerchantResponse`](wecom_py/models/external_pay.py#L128) | `POST /cgi-bin/externalpay/getmerchant` |
| [获取收款项目的商户单号](https://developer.work.weixin.qq.com/document/path/95944) | [`external_pay.get_payment_info`](wecom_py/api/external_pay.py#L97) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetPaymentInfoResponse`](wecom_py/models/external_pay.py#L104) | `POST /cgi-bin/externalpay/get_payment_info` |
| [设置商户号使用范围](https://developer.work.weixin.qq.com/document/path/93666) | [`external_pay.set_mch_use_scope`](wecom_py/api/external_pay.py#L152) | 企业 | 自建、自建下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/externalpay/set_mch_use_scope` |

### mini_app_pay

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [提交创建对外收款账户的申请单](https://developer.work.weixin.qq.com/document/path/98973) | [`mini_app_pay.apply_mch`](wecom_py/api/mini_app_pay.py#L43) | 企业 | 自建、自建下游 | [`ApplyMchResponse`](wecom_py/models/mini_app_pay.py#L196) | `POST /cgi-bin/miniapppay/apply_mch` |
| [关闭订单](https://developer.work.weixin.qq.com/document/path/97324) | [`mini_app_pay.close_order`](wecom_py/api/mini_app_pay.py#L101) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/miniapppay/close_order` |
| [小程序下单](https://developer.work.weixin.qq.com/document/path/97322) | [`mini_app_pay.create_order`](wecom_py/api/mini_app_pay.py#L127) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`CreateOrderResponse`](wecom_py/models/mini_app_pay.py#L344) | `POST /cgi-bin/miniapppay/create_order` |
| [查询申请单状态](https://developer.work.weixin.qq.com/document/path/98974) | [`mini_app_pay.get_applyment_status`](wecom_py/api/mini_app_pay.py#L163) | 企业 | 自建、自建下游 | [`GetApplymentStatusResponse`](wecom_py/models/mini_app_pay.py#L364) | `POST /cgi-bin/miniapppay/get_applyment_status` |
| [交易账单申请](https://developer.work.weixin.qq.com/document/path/98115) | [`mini_app_pay.get_bill`](wecom_py/api/mini_app_pay.py#L193) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetBillResponse`](wecom_py/models/mini_app_pay.py#L402) | `POST /cgi-bin/miniapppay/get_bill` |
| [查询订单](https://developer.work.weixin.qq.com/document/path/97323) | [`mini_app_pay.get_order`](wecom_py/api/mini_app_pay.py#L223) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetOrderResponse`](wecom_py/models/mini_app_pay.py#L436) | `POST /cgi-bin/miniapppay/get_order` |
| [查询退款](https://developer.work.weixin.qq.com/document/path/97352) | [`mini_app_pay.get_refund_detail`](wecom_py/api/mini_app_pay.py#L249) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetRefundDetailResponse`](wecom_py/models/mini_app_pay.py#L475) | `POST /cgi-bin/miniapppay/get_refund_detail` |
| [获取支付签名](https://developer.work.weixin.qq.com/document/path/98130) | [`mini_app_pay.get_sign`](wecom_py/api/mini_app_pay.py#L277) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetSignResponse`](wecom_py/models/mini_app_pay.py#L527) | `POST /cgi-bin/miniapppay/get_sign` |
| [申请退款](https://developer.work.weixin.qq.com/document/path/97333) | [`mini_app_pay.refund`](wecom_py/api/mini_app_pay.py#L306) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`RefundResponse`](wecom_py/models/mini_app_pay.py#L562) | `POST /cgi-bin/miniapppay/refund` |
| [提交图片](https://developer.work.weixin.qq.com/document/path/98972) | [`mini_app_pay.upload_image`](wecom_py/api/mini_app_pay.py#L338) | 企业 | 自建、自建下游 | [`UploadImageResponse`](wecom_py/models/mini_app_pay.py#L577) | `POST /cgi-bin/miniapppay/upload_image` |

### pay_tool

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [取消收款订单](https://developer.work.weixin.qq.com/document/path/98046) | [`pay_tool.close_order`](wecom_py/api/pay_tool.py#L29) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/paytool/close_order` |
| [获取发票列表](https://developer.work.weixin.qq.com/document/path/99436) | [`pay_tool.get_invoice_list`](wecom_py/api/pay_tool.py#L61) | 服务商 | 服务商 | [`GetInvoiceListResponse`](wecom_py/models/pay_tool.py#L96) | `POST /cgi-bin/paytool/get_invoice_list` |
| [获取收款订单详情](https://developer.work.weixin.qq.com/document/path/98054) | [`pay_tool.get_order_detail`](wecom_py/api/pay_tool.py#L96) | 服务商 | 服务商 | [`GetOrderDetailResponse`](wecom_py/models/pay_tool.py#L112) | `POST /cgi-bin/paytool/get_order_detail` |
| [获取收款订单列表](https://developer.work.weixin.qq.com/document/path/98053) | [`pay_tool.get_order_list`](wecom_py/api/pay_tool.py#L128) | 服务商 | 服务商 | [`GetOrderListResponse`](wecom_py/models/pay_tool.py#L122) | `POST /cgi-bin/paytool/get_order_list` |
| [标记开票状态](https://developer.work.weixin.qq.com/document/path/99437) | [`pay_tool.mark_invoice_status`](wecom_py/api/pay_tool.py#L168) | 服务商 | 服务商 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/paytool/mark_invoice_status` |
| [创建收款订单](https://developer.work.weixin.qq.com/document/path/98045) | [`pay_tool.open_order`](wecom_py/api/pay_tool.py#L214) | 服务商 | 服务商 | [`OpenOrderResponse`](wecom_py/models/pay_tool.py#L170) | `POST /cgi-bin/paytool/open_order` |

## 设备与安全

### device_data

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [写入门禁通行规则](https://developer.work.weixin.qq.com/document/path/96031) | [`device_data.add_access_control_rule`](wecom_py/api/device_data.py#L31) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`AddAccessControlRuleResponse`](wecom_py/models/device_data.py#L52) | `POST /cgi-bin/devicedata/add_accesscontrol_rule` |
| [删除门禁通行规则](https://developer.work.weixin.qq.com/document/path/96227) | [`device_data.del_access_control_rule`](wecom_py/api/device_data.py#L62) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/devicedata/del_accesscontrol_rule` |
| [获取门禁通行原始数据](https://developer.work.weixin.qq.com/document/path/96029) | [`device_data.get_access_control_data`](wecom_py/api/device_data.py#L89) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetAccessControlDataResponse`](wecom_py/models/device_data.py#L106) | `POST /cgi-bin/devicedata/get_accesscontrol_data` |
| [读取门禁通行规则](https://developer.work.weixin.qq.com/document/path/96030) | [`device_data.get_access_control_rule`](wecom_py/api/device_data.py#L135) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetAccessControlRuleResponse`](wecom_py/models/device_data.py#L133) | `POST /cgi-bin/devicedata/get_accesscontrol_rule` |
| [获取硬件授权结果](https://developer.work.weixin.qq.com/document/path/96097) | [`device_data.get_auth_info`](wecom_py/api/device_data.py#L162) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetAuthInfoResponse`](wecom_py/models/device_data.py#L157) | `POST /cgi-bin/devicedata/get_auth_info` |
| [获取考勤打卡原始数据](https://developer.work.weixin.qq.com/document/path/96027) | [`device_data.get_check_in_data`](wecom_py/api/device_data.py#L187) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetCheckInDataResponse`](wecom_py/models/device_data.py#L197) | `POST /cgi-bin/devicedata/get_checkin_data` |
| [获取温度检测原始数据](https://developer.work.weixin.qq.com/document/path/96028) | [`device_data.get_temperature_data`](wecom_py/api/device_data.py#L231) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetTemperatureDataResponse`](wecom_py/models/device_data.py#L242) | `POST /cgi-bin/devicedata/get_temperature_data` |
| [修改门禁通行规则](https://developer.work.weixin.qq.com/document/path/96221) | [`device_data.mod_access_control_rule`](wecom_py/api/device_data.py#L277) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ModAccessControlRuleResponse`](wecom_py/models/device_data.py#L275) | `POST /cgi-bin/devicedata/mod_accesscontrol_rule` |

### hardware

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取设备自定义参数](https://developer.work.weixin.qq.com/document/path/92739) | [`hardware.get_device_feature`](wecom_py/api/hardware.py#L19) | 服务商 | 服务商 | [`GetDeviceFeatureResponse`](wecom_py/models/hardware.py#L21) | `POST /cgi-bin/hardware/get_device_feature` |
| [获取设备打卡数据](https://developer.work.weixin.qq.com/document/path/94126) | [`hardware.get_hardware_check_in_data`](wecom_py/api/hardware.py#L47) | 企业 | 自建、授权企业、自建下游 | [`GetHardwareCheckInDataResponse`](wecom_py/models/hardware.py#L49) | `POST /cgi-bin/hardware/get_hardware_checkin_data` |

### security

[admin_oper_log（1）](#securityadmin_oper_log) · [member_oper_log（3）](#securitymember_oper_log) · [network（3）](#securitynetwork) · [trust_device（6）](#securitytrust_device) · [vip（5）](#securityvip)

#### security.admin_oper_log

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取管理端操作日志](https://developer.work.weixin.qq.com/document/path/100179) | [`security.admin_oper_log.list`](wecom_py/api/security/admin_oper_log.py#L13) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/security/admin_oper_log.py#L31) | `POST /cgi-bin/security/admin_oper_log/list` |

#### security.member_oper_log

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [查询成员的文件操作记录](https://developer.work.weixin.qq.com/document/path/98079) | [`security.member_oper_log.get_file_oper_record`](wecom_py/api/security/member_oper_log.py#L20) | 企业 | 自建、自建下游 | [`GetFileOperRecordResponse`](wecom_py/models/security/member_oper_log.py#L84) | `POST /cgi-bin/security/get_file_oper_record` |
| [查询成员的截屏及录屏操作记录](https://developer.work.weixin.qq.com/document/path/100128) | [`security.member_oper_log.get_screen_oper_record`](wecom_py/api/security/member_oper_log.py#L61) | 企业 | 自建、自建下游 | [`GetScreenOperRecordResponse`](wecom_py/models/security/member_oper_log.py#L123) | `POST /cgi-bin/security/get_screen_oper_record` |
| [获取成员操作记录](https://developer.work.weixin.qq.com/document/path/100178) | [`security.member_oper_log.list`](wecom_py/api/security/member_oper_log.py#L105) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`ListResponse`](wecom_py/models/security/member_oper_log.py#L38) | `POST /cgi-bin/security/member_oper_log/list` |

#### security.network

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取企业微信接口IP段](https://developer.work.weixin.qq.com/document/path/92520) | [`security.network.get_api_domain_ip`](wecom_py/api/security/network.py#L15) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetApiDomainIpResponse`](wecom_py/models/security/network.py#L10) | `GET /cgi-bin/get_api_domain_ip` |
| [获取企业微信回调服务器的 IP 段](https://developer.work.weixin.qq.com/document/path/92521) | [`security.network.get_callback_ip`](wecom_py/api/security/network.py#L35) | 企业 | 自建、代开发、授权企业、自建下游、代开发下游 | [`GetCallbackIpResponse`](wecom_py/models/security/network.py#L20) | `GET /cgi-bin/getcallbackip` |
| [获取企业微信域名IP信息](https://developer.work.weixin.qq.com/document/path/100079) | [`security.network.get_server_domain_ip`](wecom_py/api/security/network.py#L55) | 企业 | 自建 | [`GetServerDomainIpResponse`](wecom_py/models/security/network.py#L30) | `GET /cgi-bin/security/get_server_domain_ip` |

#### security.trust_device

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [确认为可信设备](https://developer.work.weixin.qq.com/document/path/98920) | [`security.trust_device.approve`](wecom_py/api/security/trust_device.py#L26) | 企业 | 自建 | [`ApproveResponse`](wecom_py/models/security/trust_device.py#L44) | `POST /cgi-bin/security/trustdevice/approve` |
| [删除设备信息](https://developer.work.weixin.qq.com/document/path/98920) | [`security.trust_device.delete`](wecom_py/api/security/trust_device.py#L53) | 企业 | 自建 | [`StatusResponse`](wecom_py/core/models.py#L124) | `POST /cgi-bin/security/trustdevice/delete` |
| [获取成员使用设备](https://developer.work.weixin.qq.com/document/path/98920) | [`security.trust_device.get_by_user`](wecom_py/api/security/trust_device.py#L81) | 企业 | 自建 | [`GetByUserResponse`](wecom_py/models/security/trust_device.py#L80) | `POST /cgi-bin/security/trustdevice/get_by_user` |
| [导入可信企业设备](https://developer.work.weixin.qq.com/document/path/98920) | [`security.trust_device.import_`](wecom_py/api/security/trust_device.py#L109) | 企业 | 自建 | [`ImportResponse`](wecom_py/models/security/trust_device.py#L100) | `POST /cgi-bin/security/trustdevice/import` |
| [获取设备信息](https://developer.work.weixin.qq.com/document/path/98920) | [`security.trust_device.list`](wecom_py/api/security/trust_device.py#L136) | 企业 | 自建 | [`ListResponse`](wecom_py/models/security/trust_device.py#L124) | `POST /cgi-bin/security/trustdevice/list` |
| [驳回可信设备申请](https://developer.work.weixin.qq.com/document/path/98920) | [`security.trust_device.reject`](wecom_py/api/security/trust_device.py#L165) | 企业 | 自建 | [`RejectResponse`](wecom_py/models/security/trust_device.py#L149) | `POST /cgi-bin/security/trustdevice/reject` |

#### security.vip

| 接口（官方文档） | 方法路径 | 凭据 | 可用身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [查询分配高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99503) | [`security.vip.get_batch_add_job_result`](wecom_py/api/security/vip.py#L25) | 企业 | 自建、自建下游 | [`BatchAddJobResultResponse`](wecom_py/models/security/vip.py#L21) | `POST /cgi-bin/security/vip/batch_add_job_result` |
| [查询取消高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99505) | [`security.vip.get_batch_del_job_result`](wecom_py/api/security/vip.py#L55) | 企业 | 自建、自建下游 | [`BatchDelJobResultResponse`](wecom_py/models/security/vip.py#L41) | `POST /cgi-bin/security/vip/batch_del_job_result` |
| [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99506) | [`security.vip.list`](wecom_py/api/security/vip.py#L85) | 企业 | 自建、自建下游 | [`ListResponse`](wecom_py/models/security/vip.py#L63) | `POST /cgi-bin/security/vip/list` |
| [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99503) | [`security.vip.submit_batch_add_job`](wecom_py/api/security/vip.py#L114) | 企业 | 自建、自建下游 | [`SubmitBatchAddJobResponse`](wecom_py/models/security/vip.py#L91) | `POST /cgi-bin/security/vip/submit_batch_add_job` |
| [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99505) | [`security.vip.submit_batch_del_job`](wecom_py/api/security/vip.py#L144) | 企业 | 自建、自建下游 | [`SubmitBatchDelJobResponse`](wecom_py/models/security/vip.py#L121) | `POST /cgi-bin/security/vip/submit_batch_del_job` |

## 接收回调

### callback

支持 228 个接收分支和 11 种被动回复。兼容拼写合并到同一模型，回调不计入 HTTP 接口总数。

[应用消息（6）](#应用消息) · [应用事件（152）](#应用事件) · [套件与模板指令（69）](#套件与模板指令) · [硬件型号票据（1）](#硬件型号票据) · [被动回复](#被动回复)

从 `wecom_py.callback.models` 导入接收模型，使用 `@callback.on(模型类)` 注册处理函数。应用消息按 `MsgType`、事件按 `Event`、套件指令按 `InfoType` 区分，部分分支还要看 `ChangeType`。通过基础校验的未知事件或指令交给 `UnknownEvent`。

应用和套件回调采用 XML。应用数据无回复时返回空正文，套件指令成功时返回 `success`。`SuiteTicket` 和 `ModelTicket` 由 SDK 写入 `ticket_store`，不能注册处理函数。

硬件仅接收 JSON 型号票据。固定成功状态码和正文尚待核实，默认返回 HTTP 200 和空正文，可用 `model_ack` 指定正文。

#### 应用消息

| 分支 | 接收模型 | 适用身份 | 允许的被动回复 | 官方文档 |
| --- | --- | --- | --- | --- |
| `message.image` | `ImageMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.link` | `LinkMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.location` | `LocationMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.text` | `TextMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.video` | `VideoMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.voice` | `VoiceMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |

#### 应用事件

| 分支 | 接收模型 | 适用身份 | 允许的被动回复 | 官方文档 |
| --- | --- | --- | --- | --- |
| `event.LOCATION` | `LocationReportEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.active_restored` | `ActiveRestoredEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.add_schedule` | `AddScheduleEvent` | 代开发、自建、第三方 | — | [92999](https://developer.work.weixin.qq.com/document/path/92999) |
| `event.app_email_change.receive_email` | `AppEmailChangeReceiveEmailEvent` | 代开发、自建、第三方 | — | [97495](https://developer.work.weixin.qq.com/document/path/97495)、[97517](https://developer.work.weixin.qq.com/document/path/97517)、[97506](https://developer.work.weixin.qq.com/document/path/97506) |
| `event.batch_job_result` | `BatchJobResultEvent` | 代开发、自建、第三方 | — | [94946](https://developer.work.weixin.qq.com/document/path/94946)、[96298](https://developer.work.weixin.qq.com/document/path/96298)、[90973](https://developer.work.weixin.qq.com/document/path/90973)、[91135](https://developer.work.weixin.qq.com/document/path/91135)、[96305](https://developer.work.weixin.qq.com/document/path/96305)、[95797](https://developer.work.weixin.qq.com/document/path/95797)、[90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.book_meeting_room` | `BookMeetingRoomEvent` | 自建 | — | [95333](https://developer.work.weixin.qq.com/document/path/95333) |
| `event.cancel_meeting_room` | `CancelMeetingRoomEvent` | 自建 | — | [95333](https://developer.work.weixin.qq.com/document/path/95333) |
| `event.change_app_admin` | `ChangeAppAdminEvent` | 第三方 | — | [95038](https://developer.work.weixin.qq.com/document/path/95038) |
| `event.change_chain.corp_join` | `ChangeChainCorpJoinEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.create_chain` | `ChangeChainCreateChainEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.create_group` | `ChangeChainCreateGroupEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.delete_chain` | `ChangeChainDeleteChainEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.delete_group` | `ChangeChainDeleteGroupEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.remove_corp` | `ChangeChainRemoveCorpEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.update_chain` | `ChangeChainUpdateChainEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.update_corp` | `ChangeChainUpdateCorpEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.update_group` | `ChangeChainUpdateGroupEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_contact.create_party` | `ChangeContactCreatePartyEvent` | 代开发、自建、第三方 | — | [90971](https://developer.work.weixin.qq.com/document/path/90971)、[96303](https://developer.work.weixin.qq.com/document/path/96303)、[90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.change_contact.create_user` | `ChangeContactCreateUserEvent` | 代开发、自建 | — | [90970](https://developer.work.weixin.qq.com/document/path/90970)、[96302](https://developer.work.weixin.qq.com/document/path/96302) |
| `event.change_contact.delete_party` | `ChangeContactDeletePartyEvent` | 代开发、自建、第三方 | — | [90971](https://developer.work.weixin.qq.com/document/path/90971)、[96303](https://developer.work.weixin.qq.com/document/path/96303)、[90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.change_contact.delete_user` | `ChangeContactDeleteUserEvent` | 代开发、自建 | — | [90970](https://developer.work.weixin.qq.com/document/path/90970)、[96302](https://developer.work.weixin.qq.com/document/path/96302) |
| `event.change_contact.update_party` | `ChangeContactUpdatePartyEvent` | 代开发、自建、第三方 | — | [90971](https://developer.work.weixin.qq.com/document/path/90971)、[96303](https://developer.work.weixin.qq.com/document/path/96303)、[90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.change_contact.update_tag` | `ChangeContactUpdateTagEvent` | 代开发、自建、第三方 | — | [90972](https://developer.work.weixin.qq.com/document/path/90972)、[96304](https://developer.work.weixin.qq.com/document/path/96304)、[90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.change_contact.update_user` | `ChangeContactUpdateUserEvent` | 代开发、自建 | — | [90970](https://developer.work.weixin.qq.com/document/path/90970)、[96302](https://developer.work.weixin.qq.com/document/path/96302) |
| `event.change_external_chat.create` | `ChangeExternalChatCreateEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_chat.dismiss` | `ChangeExternalChatDismissEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_chat.update` | `ChangeExternalChatUpdateEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.add_external_contact` | `ChangeExternalContactAddExternalContactEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.add_half_external_contact` | `ChangeExternalContactAddHalfExternalContactEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.del_external_contact` | `ChangeExternalContactDelExternalContactEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.del_follow_user` | `ChangeExternalContactDelFollowUserEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.edit_external_contact` | `ChangeExternalContactEditExternalContactEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.msg_audit_approved` | `ChangeExternalContactMsgAuditApprovedEvent` | 自建 | — | [92005](https://developer.work.weixin.qq.com/document/path/92005) |
| `event.change_external_contact.transfer_fail` | `ChangeExternalContactTransferFailEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_tag.create` | `ChangeExternalTagCreateEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_tag.delete` | `ChangeExternalTagDeleteEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_tag.shuffle` | `ChangeExternalTagShuffleEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_tag.update` | `ChangeExternalTagUpdateEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_school_contact.create_department` | `ChangeSchoolContactCreateDepartmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.create_parent` | `ChangeSchoolContactCreateParentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.create_student` | `ChangeSchoolContactCreateStudentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.delete_department` | `ChangeSchoolContactDeleteDepartmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.delete_parent` | `ChangeSchoolContactDeleteParentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.delete_student` | `ChangeSchoolContactDeleteStudentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.subscribe` | `ChangeSchoolContactSubscribeEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.unsubscribe` | `ChangeSchoolContactUnsubscribeEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.update_department` | `ChangeSchoolContactUpdateDepartmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.update_parent` | `ChangeSchoolContactUpdateParentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.update_student` | `ChangeSchoolContactUpdateStudentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.click` | `ClickEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.close_inactive_agent` | `CloseInactiveAgentEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.customer_acquisition.balance_exhausted` | `CustomerAcquisitionBalanceExhaustedEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.balance_increased` | `CustomerAcquisitionBalanceIncreasedEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.balance_low` | `CustomerAcquisitionBalanceLowEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.customer_start_chat` | `CustomerAcquisitionCustomerStartChatEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.delete_link` | `CustomerAcquisitionDeleteLinkEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.friend_request` | `CustomerAcquisitionFriendRequestEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.link_unavailable` | `CustomerAcquisitionLinkUnavailableEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.message_from_customer` | `CustomerAcquisitionMessageFromCustomerEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.open_profile` | `CustomerAcquisitionOpenProfileEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.quota_expire_soon` | `CustomerAcquisitionQuotaExpireSoonEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.delete_calendar` | `DeleteCalendarEvent` | 代开发、自建、第三方 | — | [97728](https://developer.work.weixin.qq.com/document/path/97728)、[97806](https://developer.work.weixin.qq.com/document/path/97806)、[97771](https://developer.work.weixin.qq.com/document/path/97771) |
| `event.delete_schedule` | `DeleteScheduleEvent` | 代开发、自建、第三方 | — | [97732](https://developer.work.weixin.qq.com/document/path/97732)、[97810](https://developer.work.weixin.qq.com/document/path/97810)、[97774](https://developer.work.weixin.qq.com/document/path/97774) |
| `event.device_accesscontrol_data_report` | `DeviceAccessControlDataReportEvent` | 第三方 | — | [97215](https://developer.work.weixin.qq.com/document/path/97215) |
| `event.device_checkin_data_report` | `DeviceCheckInDataReportEvent` | 第三方 | — | [97214](https://developer.work.weixin.qq.com/document/path/97214) |
| `event.device_temperature_data_report` | `DeviceTemperatureDataReportEvent` | 第三方 | — | [97216](https://developer.work.weixin.qq.com/document/path/97216) |
| `event.doc_change.delete_doc` | `DocChangeDeleteDocEvent` | 代开发、自建、第三方 | — | [97834](https://developer.work.weixin.qq.com/document/path/97834)、[97840](https://developer.work.weixin.qq.com/document/path/97840)、[97837](https://developer.work.weixin.qq.com/document/path/97837) |
| `event.doc_change.delete_form` | `DocChangeDeleteFormEvent` | 代开发、自建、第三方 | — | [98095](https://developer.work.weixin.qq.com/document/path/98095)、[98055](https://developer.work.weixin.qq.com/document/path/98055)、[98097](https://developer.work.weixin.qq.com/document/path/98097) |
| `event.doc_change.doc_member_change` | `DocChangeDocMemberChangeEvent` | 代开发、自建、第三方 | — | [97833](https://developer.work.weixin.qq.com/document/path/97833)、[97839](https://developer.work.weixin.qq.com/document/path/97839)、[97836](https://developer.work.weixin.qq.com/document/path/97836) |
| `event.doc_change.form_complete` | `DocChangeFormCompleteEvent` | 代开发、自建、第三方 | — | [97835](https://developer.work.weixin.qq.com/document/path/97835)、[97841](https://developer.work.weixin.qq.com/document/path/97841)、[97838](https://developer.work.weixin.qq.com/document/path/97838) |
| `event.doc_change.form_settings_change` | `DocChangeFormSettingsChangeEvent` | 代开发、自建、第三方 | — | [98096](https://developer.work.weixin.qq.com/document/path/98096)、[98056](https://developer.work.weixin.qq.com/document/path/98056)、[98098](https://developer.work.weixin.qq.com/document/path/98098) |
| `event.enter_agent` | `EnterAgentEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.finish_vip_account_approval` | `FinishVipAccountApprovalEvent` | 自建 | — | [99877](https://developer.work.weixin.qq.com/document/path/99877) |
| `event.inactive_alert` | `InactiveAlertEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.kf_account_auth_change` | `KfAccountAuthChangeEvent` | 代开发、自建、第三方 | — | [97712](https://developer.work.weixin.qq.com/document/path/97712)、[97302](https://developer.work.weixin.qq.com/document/path/97302)、[97713](https://developer.work.weixin.qq.com/document/path/97713) |
| `event.kf_msg_or_event` | `KfMsgOrEvent` | 代开发、自建、第三方 | — | [94670](https://developer.work.weixin.qq.com/document/path/94670)、[94699](https://developer.work.weixin.qq.com/document/path/94699)、[96426](https://developer.work.weixin.qq.com/document/path/96426) |
| `event.living_status_change` | `LivingStatusChangeEvent` | 代开发、自建、第三方 | — | [94145](https://developer.work.weixin.qq.com/document/path/94145)、[96842](https://developer.work.weixin.qq.com/document/path/96842)、[94308](https://developer.work.weixin.qq.com/document/path/94308) |
| `event.location_select` | `LocationSelectEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.low_active` | `LowActiveEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.low_active_alert` | `LowActiveAlertEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.meeting_change.cancel_enroll` | `MeetingChangeCancelEnrollEvent` | 自建 | — | [98782](https://developer.work.weixin.qq.com/document/path/98782) |
| `event.meeting_change.cancel_meeting` | `MeetingChangeCancelMeetingEvent` | 代开发、自建、第三方 | — | [99082](https://developer.work.weixin.qq.com/document/path/99082)、[97451](https://developer.work.weixin.qq.com/document/path/97451)、[97459](https://developer.work.weixin.qq.com/document/path/97459) |
| `event.meeting_change.close_screen_share` | `MeetingChangeCloseScreenShareEvent` | 自建 | — | [98396](https://developer.work.weixin.qq.com/document/path/98396) |
| `event.meeting_change.delete_recording` | `MeetingChangeDeleteRecordingEvent` | 自建 | — | [98404](https://developer.work.weixin.qq.com/document/path/98404) |
| `event.meeting_change.enroll` | `MeetingChangeEnrollEvent` | 自建 | — | [98781](https://developer.work.weixin.qq.com/document/path/98781) |
| `event.meeting_change.join_from_meeting_room` | `MeetingChangeJoinFromMeetingRoomEvent` | 自建 | — | [98393](https://developer.work.weixin.qq.com/document/path/98393) |
| `event.meeting_change.join_meeting` | `MeetingChangeJoinMeetingEvent` | 自建 | — | [98348](https://developer.work.weixin.qq.com/document/path/98348) |
| `event.meeting_change.join_meeting_before_host` | `MeetingChangeJoinMeetingBeforeHostEvent` | 自建 | — | [98353](https://developer.work.weixin.qq.com/document/path/98353) |
| `event.meeting_change.join_waiting_room` | `MeetingChangeJoinWaitingRoomEvent` | 自建 | — | [98354](https://developer.work.weixin.qq.com/document/path/98354) |
| `event.meeting_change.medium_upload` | `MeetingChangeMediumUploadEvent` | 自建 | — | [98775](https://developer.work.weixin.qq.com/document/path/98775) |
| `event.meeting_change.meeting_end` | `MeetingChangeMeetingEndEvent` | 自建 | — | [98337](https://developer.work.weixin.qq.com/document/path/98337) |
| `event.meeting_change.meeting_mute_all` | `MeetingChangeMeetingMuteAllEvent` | 自建 | — | [98341](https://developer.work.weixin.qq.com/document/path/98341) |
| `event.meeting_change.meeting_room_response` | `MeetingChangeMeetingRoomResponseEvent` | 自建 | — | [98783](https://developer.work.weixin.qq.com/document/path/98783) |
| `event.meeting_change.meeting_start` | `MeetingChangeMeetingStartEvent` | 自建 | — | [98333](https://developer.work.weixin.qq.com/document/path/98333) |
| `event.meeting_change.meeting_unmute_all` | `MeetingChangeMeetingUnmuteAllEvent` | 自建 | — | [98345](https://developer.work.weixin.qq.com/document/path/98345) |
| `event.meeting_change.modify_meeting` | `MeetingChangeModifyMeetingEvent` | 代开发、自建、第三方 | — | [99081](https://developer.work.weixin.qq.com/document/path/99081)、[97451](https://developer.work.weixin.qq.com/document/path/97451)、[97459](https://developer.work.weixin.qq.com/document/path/97459) |
| `event.meeting_change.move_to_waiting_room` | `MeetingChangeMoveToWaitingRoomEvent` | 自建 | — | [98394](https://developer.work.weixin.qq.com/document/path/98394) |
| `event.meeting_change.open_screen_share` | `MeetingChangeOpenScreenShareEvent` | 自建 | — | [98395](https://developer.work.weixin.qq.com/document/path/98395) |
| `event.meeting_change.pause_recording` | `MeetingChangePauseRecordingEvent` | 自建 | — | [98399](https://developer.work.weixin.qq.com/document/path/98399) |
| `event.meeting_change.pstn_status_update` | `MeetingChangePstnStatusUpdateEvent` | 自建 | — | [98774](https://developer.work.weixin.qq.com/document/path/98774) |
| `event.meeting_change.quit_meeting` | `MeetingChangeQuitMeetingEvent` | 自建 | — | [98352](https://developer.work.weixin.qq.com/document/path/98352) |
| `event.meeting_change.quit_waiting_room` | `MeetingChangeQuitWaitingRoomEvent` | 自建 | — | [98355](https://developer.work.weixin.qq.com/document/path/98355) |
| `event.meeting_change.recording_complete` | `MeetingChangeRecordingCompleteEvent` | 自建 | — | [98402](https://developer.work.weixin.qq.com/document/path/98402) |
| `event.meeting_change.resume_recording` | `MeetingChangeResumeRecordingEvent` | 自建 | — | [98400](https://developer.work.weixin.qq.com/document/path/98400) |
| `event.meeting_change.role_change` | `MeetingChangeRoleChangeEvent` | 自建 | — | [98397](https://developer.work.weixin.qq.com/document/path/98397) |
| `event.meeting_change.start_recording` | `MeetingChangeStartRecordingEvent` | 自建 | — | [98398](https://developer.work.weixin.qq.com/document/path/98398) |
| `event.meeting_change.stop_recording` | `MeetingChangeStopRecordingEvent` | 自建 | — | [98401](https://developer.work.weixin.qq.com/document/path/98401) |
| `event.meeting_change.webinar_role_change` | `MeetingChangeWebinarRoleChangeEvent` | 自建 | — | [98771](https://developer.work.weixin.qq.com/document/path/98771) |
| `event.meeting_change.webinar_warm_up_upload` | `MeetingChangeWebinarWarmUpUploadEvent` | 自建 | — | [98773](https://developer.work.weixin.qq.com/document/path/98773) |
| `event.meeting_statistics.start_meeting` | `MeetingStatisticsStartMeetingEvent` | 自建 | — | [99648](https://developer.work.weixin.qq.com/document/path/99648) |
| `event.modify_calendar` | `ModifyCalendarEvent` | 代开发、自建、第三方 | — | [97730](https://developer.work.weixin.qq.com/document/path/97730)、[97808](https://developer.work.weixin.qq.com/document/path/97808)、[97772](https://developer.work.weixin.qq.com/document/path/97772) |
| `event.modify_schedule` | `ModifyScheduleEvent` | 代开发、自建、第三方 | — | [97731](https://developer.work.weixin.qq.com/document/path/97731)、[97809](https://developer.work.weixin.qq.com/document/path/97809)、[97773](https://developer.work.weixin.qq.com/document/path/97773) |
| `event.msgaudit_notify` | `MsgauditNotifyEvent` | 自建 | — | [95039](https://developer.work.weixin.qq.com/document/path/95039) |
| `event.open_approval_change` | `OpenApprovalChangeEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468)、[90269](https://developer.work.weixin.qq.com/document/path/90269)、[97114](https://developer.work.weixin.qq.com/document/path/97114)、[93798](https://developer.work.weixin.qq.com/document/path/93798) |
| `event.pic_photo_or_album` | `PicPhotoOrAlbumEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.pic_sysphoto` | `PicSysphotoEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.pic_weixin` | `PicWeixinEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.program_notify` | `ProgramNotifyEvent` | 代开发、自建、第三方 | — | [99998](https://developer.work.weixin.qq.com/document/path/99998)、[99843](https://developer.work.weixin.qq.com/document/path/99843)、[100048](https://developer.work.weixin.qq.com/document/path/100048) |
| `event.public_email_change.receive_email` | `PublicEmailChangeReceiveEmailEvent` | 自建 | — | [100180](https://developer.work.weixin.qq.com/document/path/100180) |
| `event.reopen_inactive_agent` | `ReopenInactiveAgentEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.respond_schedule` | `RespondScheduleEvent` | 代开发、自建、第三方 | — | [98111](https://developer.work.weixin.qq.com/document/path/98111)、[98099](https://developer.work.weixin.qq.com/document/path/98099)、[98110](https://developer.work.weixin.qq.com/document/path/98110) |
| `event.scancode_push` | `ScancodePushEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.scancode_waitmsg` | `ScancodeWaitmsgEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.security.change_domain_ip` | `SecurityChangeDomainIpEvent` | 自建 | — | [100080](https://developer.work.weixin.qq.com/document/path/100080) |
| `event.share_agent_change` | `ShareAgentChangeEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.share_chain_change` | `ShareChainChangeEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.smart_sheet_change.add_filed` | `SmartSheetChangeAddFiledEvent` | 代开发、自建、第三方 | — | [100987](https://developer.work.weixin.qq.com/document/path/100987)、[101016](https://developer.work.weixin.qq.com/document/path/101016)、[101018](https://developer.work.weixin.qq.com/document/path/101018) |
| `event.smart_sheet_change.add_record` | `SmartSheetChangeAddRecordEvent` | 代开发、自建、第三方 | — | [100986](https://developer.work.weixin.qq.com/document/path/100986)、[101017](https://developer.work.weixin.qq.com/document/path/101017)、[101019](https://developer.work.weixin.qq.com/document/path/101019) |
| `event.smart_sheet_change.delete_filed` | `SmartSheetChangeDeleteFiledEvent` | 代开发、自建、第三方 | — | [100987](https://developer.work.weixin.qq.com/document/path/100987)、[101016](https://developer.work.weixin.qq.com/document/path/101016)、[101018](https://developer.work.weixin.qq.com/document/path/101018) |
| `event.smart_sheet_change.delete_record` | `SmartSheetChangeDeleteRecordEvent` | 代开发、自建、第三方 | — | [100986](https://developer.work.weixin.qq.com/document/path/100986)、[101017](https://developer.work.weixin.qq.com/document/path/101017)、[101019](https://developer.work.weixin.qq.com/document/path/101019) |
| `event.smart_sheet_change.update_filed` | `SmartSheetChangeUpdateFiledEvent` | 代开发、自建、第三方 | — | [100987](https://developer.work.weixin.qq.com/document/path/100987)、[101016](https://developer.work.weixin.qq.com/document/path/101016)、[101018](https://developer.work.weixin.qq.com/document/path/101018) |
| `event.smart_sheet_change.update_record` | `SmartSheetChangeUpdateRecordEvent` | 代开发、自建、第三方 | — | [100986](https://developer.work.weixin.qq.com/document/path/100986)、[101017](https://developer.work.weixin.qq.com/document/path/101017)、[101019](https://developer.work.weixin.qq.com/document/path/101019) |
| `event.submit_vip_account_approval` | `SubmitVipAccountApprovalEvent` | 自建 | — | [99876](https://developer.work.weixin.qq.com/document/path/99876) |
| `event.subscribe` | `SubscribeEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.switch_workbench_mode` | `SwitchWorkbenchModeEvent` | 代开发、自建、第三方 | — | [92535](https://developer.work.weixin.qq.com/document/path/92535)、[94620](https://developer.work.weixin.qq.com/document/path/94620)、[96454](https://developer.work.weixin.qq.com/document/path/96454) |
| `event.sys_approval_change` | `SysApprovalChangeEvent` | 代开发、自建、第三方 | — | [91815](https://developer.work.weixin.qq.com/document/path/91815)、[96508](https://developer.work.weixin.qq.com/document/path/96508)、[92633](https://developer.work.weixin.qq.com/document/path/92633) |
| `event.template_card_event` | `TemplateCardEvent` | 代开发、自建、第三方 | 卡片更新 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.template_card_menu_event` | `TemplateCardMenuEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.unlicensed_notify` | `UnlicensedNotifyEvent` | 代开发、第三方 | — | [95716](https://developer.work.weixin.qq.com/document/path/95716)、[97195](https://developer.work.weixin.qq.com/document/path/97195) |
| `event.unsubscribe` | `UnsubscribeEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.upload_media_job_finish` | `UploadMediaJobFinishEvent` | 代开发、自建、第三方 | — | [96219](https://developer.work.weixin.qq.com/document/path/96219)、[97126](https://developer.work.weixin.qq.com/document/path/97126)、[96488](https://developer.work.weixin.qq.com/document/path/96488) |
| `event.view` | `ViewEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.view_miniprogram` | `ViewMiniprogramEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.wedrive_file_change.create_file` | `WedriveFileChangeCreateFileEvent` | 代开发、自建、第三方 | — | [97900](https://developer.work.weixin.qq.com/document/path/97900)、[97975](https://developer.work.weixin.qq.com/document/path/97975)、[97934](https://developer.work.weixin.qq.com/document/path/97934) |
| `event.wedrive_file_change.delete_file` | `WedriveFileChangeDeleteFileEvent` | 代开发、自建、第三方 | — | [97900](https://developer.work.weixin.qq.com/document/path/97900)、[97975](https://developer.work.weixin.qq.com/document/path/97975)、[97934](https://developer.work.weixin.qq.com/document/path/97934) |
| `event.wedrive_file_change.move_file` | `WedriveFileChangeMoveFileEvent` | 代开发、自建、第三方 | — | [97900](https://developer.work.weixin.qq.com/document/path/97900)、[97975](https://developer.work.weixin.qq.com/document/path/97975)、[97934](https://developer.work.weixin.qq.com/document/path/97934) |
| `event.wedrive_file_change.rename_file` | `WedriveFileChangeRenameFileEvent` | 代开发、自建、第三方 | — | [97900](https://developer.work.weixin.qq.com/document/path/97900)、[97975](https://developer.work.weixin.qq.com/document/path/97975)、[97934](https://developer.work.weixin.qq.com/document/path/97934) |
| `event.wedrive_file_change.update_file` | `WedriveFileChangeUpdateFileEvent` | 代开发、自建、第三方 | — | [97900](https://developer.work.weixin.qq.com/document/path/97900)、[97975](https://developer.work.weixin.qq.com/document/path/97975)、[97934](https://developer.work.weixin.qq.com/document/path/97934) |
| `event.wedrive_insufficient_capacity` | `WedriveInsufficientCapacityEvent` | 代开发、自建、第三方 | — | [97898](https://developer.work.weixin.qq.com/document/path/97898)、[97972](https://developer.work.weixin.qq.com/document/path/97972)、[97932](https://developer.work.weixin.qq.com/document/path/97932) |
| `event.wedrive_space_change.dismiss_space` | `WedriveSpaceChangeDismissSpaceEvent` | 代开发、自建、第三方 | — | [97899](https://developer.work.weixin.qq.com/document/path/97899)、[97973](https://developer.work.weixin.qq.com/document/path/97973)、[97933](https://developer.work.weixin.qq.com/document/path/97933)、[97901](https://developer.work.weixin.qq.com/document/path/97901)、[97976](https://developer.work.weixin.qq.com/document/path/97976)、[97935](https://developer.work.weixin.qq.com/document/path/97935) |
| `event.wedrive_space_change.space_member_change` | `WedriveSpaceChangeSpaceMemberChangeEvent` | 代开发、自建、第三方 | — | [97902](https://developer.work.weixin.qq.com/document/path/97902)、[97977](https://developer.work.weixin.qq.com/document/path/97977)、[97936](https://developer.work.weixin.qq.com/document/path/97936) |
| `event.wedrive_space_change.space_security_settings_change` | `WedriveSpaceChangeSpaceSecuritySettingsChangeEvent` | 代开发、自建、第三方 | — | [97903](https://developer.work.weixin.qq.com/document/path/97903)、[97978](https://developer.work.weixin.qq.com/document/path/97978)、[97937](https://developer.work.weixin.qq.com/document/path/97937) |

#### 套件与模板指令

| 分支 | 接收模型 | 适用身份 | 允许的被动回复 | 官方文档 |
| --- | --- | --- | --- | --- |
| `suite.approve_special_auth` | `SuiteApproveSpecialAuthEvent` | 代开发、第三方 | — | [98959](https://developer.work.weixin.qq.com/document/path/98959)、[98962](https://developer.work.weixin.qq.com/document/path/98962) |
| `suite.auth_data_permission` | `SuiteAuthDataPermissionEvent` | 代开发、第三方 | — | [101587](https://developer.work.weixin.qq.com/document/path/101587) |
| `suite.batch_job_result` | `SuiteBatchJobResultEvent` | 第三方 | — | [94956](https://developer.work.weixin.qq.com/document/path/94956) |
| `suite.cancel_auth` | `SuiteCancelAuthEvent` | 代开发、第三方 | — | [100964](https://developer.work.weixin.qq.com/document/path/100964)、[100965](https://developer.work.weixin.qq.com/document/path/100965) |
| `suite.cancel_data_permission` | `SuiteCancelDataPermissionEvent` | 代开发、第三方 | — | [101587](https://developer.work.weixin.qq.com/document/path/101587) |
| `suite.cancel_order` | `SuiteCancelOrderEvent` | 代开发、第三方 | — | [99353](https://developer.work.weixin.qq.com/document/path/99353)、[99392](https://developer.work.weixin.qq.com/document/path/99392) |
| `suite.cancel_special_auth` | `SuiteCancelSpecialAuthEvent` | 代开发、第三方 | — | [98959](https://developer.work.weixin.qq.com/document/path/98959)、[98962](https://developer.work.weixin.qq.com/document/path/98962) |
| `suite.change_auth` | `SuiteChangeAuthEvent` | 代开发、第三方 | — | [100964](https://developer.work.weixin.qq.com/document/path/100964)、[100965](https://developer.work.weixin.qq.com/document/path/100965)、[99487](https://developer.work.weixin.qq.com/document/path/99487)、[99401](https://developer.work.weixin.qq.com/document/path/99401) |
| `suite.change_contact.create_party` | `SuiteChangeContactCreatePartyEvent` | 第三方 | — | [90640](https://developer.work.weixin.qq.com/document/path/90640)、[92655](https://developer.work.weixin.qq.com/document/path/92655) |
| `suite.change_contact.create_user` | `SuiteChangeContactCreateUserEvent` | 第三方 | — | [90639](https://developer.work.weixin.qq.com/document/path/90639)、[92654](https://developer.work.weixin.qq.com/document/path/92654) |
| `suite.change_contact.delete_party` | `SuiteChangeContactDeletePartyEvent` | 第三方 | — | [90640](https://developer.work.weixin.qq.com/document/path/90640)、[92655](https://developer.work.weixin.qq.com/document/path/92655) |
| `suite.change_contact.delete_user` | `SuiteChangeContactDeleteUserEvent` | 第三方 | — | [90639](https://developer.work.weixin.qq.com/document/path/90639)、[92654](https://developer.work.weixin.qq.com/document/path/92654) |
| `suite.change_contact.update_party` | `SuiteChangeContactUpdatePartyEvent` | 第三方 | — | [90640](https://developer.work.weixin.qq.com/document/path/90640)、[92655](https://developer.work.weixin.qq.com/document/path/92655) |
| `suite.change_contact.update_tag` | `SuiteChangeContactUpdateTagEvent` | 第三方 | — | [90641](https://developer.work.weixin.qq.com/document/path/90641)、[92656](https://developer.work.weixin.qq.com/document/path/92656) |
| `suite.change_contact.update_user` | `SuiteChangeContactUpdateUserEvent` | 第三方 | — | [90639](https://developer.work.weixin.qq.com/document/path/90639)、[92654](https://developer.work.weixin.qq.com/document/path/92654) |
| `suite.change_editon` | `SuiteChangeEditonEvent` | 第三方 | — | [91933](https://developer.work.weixin.qq.com/document/path/91933) |
| `suite.change_external_chat.create` | `SuiteChangeExternalChatCreateEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_chat.dismiss` | `SuiteChangeExternalChatDismissEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_chat.update` | `SuiteChangeExternalChatUpdateEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_contact.add_external_contact` | `SuiteChangeExternalContactAddExternalContactEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.change_external_contact.add_half_external_contact` | `SuiteChangeExternalContactAddHalfExternalContactEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_contact.del_external_contact` | `SuiteChangeExternalContactDelExternalContactEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_contact.del_follow_user` | `SuiteChangeExternalContactDelFollowUserEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_contact.edit_external_contact` | `SuiteChangeExternalContactEditExternalContactEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_contact.transfer_fail` | `SuiteChangeExternalContactTransferFailEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_tag.create` | `SuiteChangeExternalTagCreateEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_tag.delete` | `SuiteChangeExternalTagDeleteEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_tag.shuffle` | `SuiteChangeExternalTagShuffleEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_tag.update` | `SuiteChangeExternalTagUpdateEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_order` | `SuiteChangeOrderEvent` | 代开发、第三方 | — | [91930](https://developer.work.weixin.qq.com/document/path/91930)、[99388](https://developer.work.weixin.qq.com/document/path/99388) |
| `suite.change_school_contact.create_department` | `SuiteChangeSchoolContactCreateDepartmentEvent` | 第三方 | — | [92050](https://developer.work.weixin.qq.com/document/path/92050) |
| `suite.change_school_contact.create_parent` | `SuiteChangeSchoolContactCreateParentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.create_student` | `SuiteChangeSchoolContactCreateStudentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.delete_department` | `SuiteChangeSchoolContactDeleteDepartmentEvent` | 第三方 | — | [92050](https://developer.work.weixin.qq.com/document/path/92050) |
| `suite.change_school_contact.delete_parent` | `SuiteChangeSchoolContactDeleteParentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.delete_student` | `SuiteChangeSchoolContactDeleteStudentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.subscribe` | `SuiteChangeSchoolContactSubscribeEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.unsubscribe` | `SuiteChangeSchoolContactUnsubscribeEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.update_department` | `SuiteChangeSchoolContactUpdateDepartmentEvent` | 第三方 | — | [92050](https://developer.work.weixin.qq.com/document/path/92050) |
| `suite.change_school_contact.update_parent` | `SuiteChangeSchoolContactUpdateParentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.update_student` | `SuiteChangeSchoolContactUpdateStudentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact_batch` | `SuiteChangeSchoolContactBatchEvent` | 第三方 | — | [97281](https://developer.work.weixin.qq.com/document/path/97281) |
| `suite.corp_arch_auth` | `SuiteCorpArchAuthEvent` | 第三方 | — | [97378](https://developer.work.weixin.qq.com/document/path/97378) |
| `suite.create_auth` | `SuiteCreateAuthEvent` | 代开发、第三方 | — | [100964](https://developer.work.weixin.qq.com/document/path/100964)、[100965](https://developer.work.weixin.qq.com/document/path/100965)、[99401](https://developer.work.weixin.qq.com/document/path/99401) |
| `suite.customer_acquisition.balance_exhausted` | `SuiteCustomerAcquisitionBalanceExhaustedEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.balance_increased` | `SuiteCustomerAcquisitionBalanceIncreasedEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.balance_low` | `SuiteCustomerAcquisitionBalanceLowEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.change_price` | `SuiteCustomerAcquisitionChangePriceEvent` | 第三方 | — | [99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.customer_start_chat` | `SuiteCustomerAcquisitionCustomerStartChatEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.delete_link` | `SuiteCustomerAcquisitionDeleteLinkEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.friend_request` | `SuiteCustomerAcquisitionFriendRequestEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.link_unavailable` | `SuiteCustomerAcquisitionLinkUnavailableEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.message_from_customer` | `SuiteCustomerAcquisitionMessageFromCustomerEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.open_profile` | `SuiteCustomerAcquisitionOpenProfileEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.quota_expire_soon` | `SuiteCustomerAcquisitionQuotaExpireSoonEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402) |
| `suite.customer_acquisition.service_balance_consumed` | `SuiteCustomerAcquisitionServiceBalanceConsumedEvent` | 第三方 | — | [99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.service_balance_exhausted` | `SuiteCustomerAcquisitionServiceBalanceExhaustedEvent` | 第三方 | — | [99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.service_balance_low` | `SuiteCustomerAcquisitionServiceBalanceLowEvent` | 第三方 | — | [99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition_permit_change` | `SuiteCustomerAcquisitionPermitChangeEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.device_data_auth_change` | `SuiteDeviceDataAuthChangeEvent` | 第三方 | — | [96103](https://developer.work.weixin.qq.com/document/path/96103) |
| `suite.expire_data_permission` | `SuiteExpireDataPermissionEvent` | 代开发、第三方 | — | [101587](https://developer.work.weixin.qq.com/document/path/101587) |
| `suite.expire_remind_data_permission` | `SuiteExpireRemindDataPermissionEvent` | 代开发、第三方 | — | [101587](https://developer.work.weixin.qq.com/document/path/101587) |
| `suite.open_order` | `SuiteOpenOrderEvent` | 代开发、第三方 | — | [91929](https://developer.work.weixin.qq.com/document/path/91929)、[99387](https://developer.work.weixin.qq.com/document/path/99387) |
| `suite.pay_for_app_success` | `SuitePayForAppSuccessEvent` | 代开发、第三方 | — | [91931](https://developer.work.weixin.qq.com/document/path/91931)、[99389](https://developer.work.weixin.qq.com/document/path/99389) |
| `suite.refund` | `SuiteRefundEvent` | 代开发、第三方 | — | [91932](https://developer.work.weixin.qq.com/document/path/91932)、[99390](https://developer.work.weixin.qq.com/document/path/99390) |
| `suite.reset_permanent_code` | `SuiteResetPermanentCodeEvent` | 代开发、第三方 | — | [94758](https://developer.work.weixin.qq.com/document/path/94758)、[97175](https://developer.work.weixin.qq.com/document/path/97175) |
| `suite.share_agent_change` | `SuiteShareAgentChangeEvent` | 第三方 | — | [93373](https://developer.work.weixin.qq.com/document/path/93373) |
| `suite.share_chain_change` | `SuiteShareChainChangeEvent` | 第三方 | — | [93373](https://developer.work.weixin.qq.com/document/path/93373) |
| `suite.suite_ticket` | `SuiteTicket` | 代开发、第三方 | — | [90628](https://developer.work.weixin.qq.com/document/path/90628)、[97173](https://developer.work.weixin.qq.com/document/path/97173) |

#### 硬件型号票据

| 分支 | 接收模型 | 适用身份 | 允许的被动回复 | 官方文档 |
| --- | --- | --- | --- | --- |
| `model.model_ticket` | `ModelTicket` | 型号 | — | [96053](https://developer.work.weixin.qq.com/document/path/96053)、[96062](https://developer.work.weixin.qq.com/document/path/96062) |

#### 被动回复

从 `wecom_py.callback.replies` 导入回复类。按接收分支允许的类别返回回复对象。“—”表示不支持被动回复，业务处理函数应返回 `None`。整卡更新使用 `UpdateTemplateCardReply(template_card=卡片对象)`，按钮更新仅限按钮交互、投票选择和多项选择型卡片。

| 消息类型或卡片子类型 | 回复或卡片模型 | 类别 | 官方文档 |
| --- | --- | --- | --- |
| `text` | `TextReply` | 普通回复 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `image` | `ImageReply` | 普通回复 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `voice` | `VoiceReply` | 普通回复 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `video` | `VideoReply` | 普通回复 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `news` | `NewsReply` | 普通回复 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_button` | `UpdateButtonReply` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_template_card.text_notice` | `TextNoticeCard` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_template_card.news_notice` | `NewsNoticeCard` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_template_card.button_interaction` | `ButtonCard` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_template_card.vote_interaction` | `VoteCard` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_template_card.multiple_interaction` | `MultipleCard` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
