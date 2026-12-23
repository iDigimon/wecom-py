# 企业微信接口索引

[安装与快速上手](README.md) · 52 个模块 · 828 个接口

[接收回调与被动回复](#callback)

按业务选择模块，点击接口名称可查看企业微信官方文档。表中的方法路径省略了 `wecom_py.api.` 前缀。

例如，调用 `user.UserAPI.get` 时，从 `wecom_py.api.user` 导入 `UserAPI`，再调用 `UserAPI(client).get(user_id=...)`。异步调用从 `wecom_py.aio_api.user` 导入同名类，并在调用前加上 `await`。

“受限身份”列仅列出明确不支持的应用身份。实际可访问的数据取决于企业授权和应用可见范围。

| 业务 | 模块 | 接口数 |
| --- | --- | ---: |
| 通讯录与应用消息 | [user](#user)、[department](#department)、[message](#message)、[media](#media)、[webhook](#webhook)、[cgi_bin](#cgi_bin) | 41 |
| 身份与授权 | [service](#service)、[corp_group](#corp_group)、[ai_bot](#ai_bot)、[open_hw](#open_hw)、[mini_program](#mini_program)、[sync](#sync) | 109 |
| 企业与应用管理 | [agent](#agent)、[auth](#auth)、[corp](#corp)、[batch](#batch)、[contact_rule](#contact_rule)、[export](#export)、[id_convert](#id_convert)、[tag](#tag)、[ticket](#ticket)、[menu](#menu)、[app_chat](#app_chat) | 63 |
| 客户联系与客服 | [external_contact](#external_contact)、[kf](#kf)、[chat_data](#chat_data)、[msg_audit](#msg_audit) | 165 |
| 办公与行业应用 | [oa](#oa)、[check_in](#check_in)、[hr](#hr)、[school](#school)、[health](#health)、[report](#report)、[exmail](#exmail)、[todo](#todo) | 140 |
| 文档与存储 | [we_doc](#we_doc)、[we_drive](#we_drive)、[doc_data](#doc_data) | 106 |
| 会议与通话 | [meeting](#meeting)、[living](#living)、[dial](#dial)、[pstn_cc](#pstn_cc) | 118 |
| 服务与收款 | [advanced_api](#advanced_api)、[advanced_feature](#advanced_feature)、[card](#card)、[license](#license)、[external_pay](#external_pay)、[mini_app_pay](#mini_app_pay)、[pay_tool](#pay_tool) | 60 |
| 设备与安全 | [device_data](#device_data)、[hardware](#hardware)、[security](#security) | 26 |

## 通讯录与应用消息

### user

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [登录二次验证](https://developer.work.weixin.qq.com/document/path/90203) | `user.UserAPI.auth_succ` | 企业 | — | `StatusResponse` | `GET /cgi-bin/user/authsucc` |
| [批量删除成员](https://developer.work.weixin.qq.com/document/path/90199) | `user.UserAPI.batch_delete` | 企业 | — | `StatusResponse` | `POST /cgi-bin/user/batchdelete` |
| [查询成员用户是否已授权](https://developer.work.weixin.qq.com/document/path/94514) | `user.UserAPI.check_member_auth` | 企业 | — | `CheckMemberAuthResponse` | `POST /cgi-bin/user/check_member_auth` |
| [userid转openid](https://developer.work.weixin.qq.com/document/path/90202) | `user.UserAPI.convert_to_open_id` | 企业 | — | `ConvertToOpenIdResponse` | `POST /cgi-bin/user/convert_to_openid` |
| [openid转userid](https://developer.work.weixin.qq.com/document/path/90202) | `user.UserAPI.convert_to_user_id` | 企业 | — | `ConvertToUserIdResponse` | `POST /cgi-bin/user/convert_to_userid` |
| [创建成员](https://developer.work.weixin.qq.com/document/path/90195) | `user.UserAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/user/create` |
| [删除成员](https://developer.work.weixin.qq.com/document/path/90198) | `user.UserAPI.delete` | 企业 | — | `StatusResponse` | `GET /cgi-bin/user/delete` |
| [读取成员](https://developer.work.weixin.qq.com/document/path/90196) | `user.UserAPI.get` | 企业 | — | `GetResponse` | `GET /cgi-bin/user/get` |
| [手机号获取userid](https://developer.work.weixin.qq.com/document/path/95402) | `user.UserAPI.get_user_id` | 企业 | — | `GetUserIdResponse` | `POST /cgi-bin/user/getuserid` |
| [邮箱获取userid](https://developer.work.weixin.qq.com/document/path/95895) | `user.UserAPI.get_user_id_by_email` | 企业 | — | `GetUserIdByEmailResponse` | `POST /cgi-bin/user/get_userid_by_email` |
| [通过授权码获取企业成员身份](https://developer.work.weixin.qq.com/document/path/91193) | `user.UserAPI.get_user_info` | 企业 | — | `GetUserInfoResponse` | `GET /cgi-bin/user/getuserinfo` |
| [获取部门成员详情](https://developer.work.weixin.qq.com/document/path/90201) | `user.UserAPI.list` | 企业 | — | `ListResponse` | `GET /cgi-bin/user/list` |
| [获取成员ID列表](https://developer.work.weixin.qq.com/document/path/96021) | `user.UserAPI.list_id` | 企业 | — | `ListIdResponse` | `POST /cgi-bin/user/list_id` |
| [获取成员授权列表](https://developer.work.weixin.qq.com/document/path/94513) | `user.UserAPI.list_member_auth` | 企业 | — | `ListMemberAuthResponse` | `POST /cgi-bin/user/list_member_auth` |
| [获取选人ticket对应的用户](https://developer.work.weixin.qq.com/document/path/94894) | `user.UserAPI.list_selected_ticket_user` | 企业 | — | `ListSelectedTicketUserResponse` | `POST /cgi-bin/user/list_selected_ticket_user` |
| [获取部门成员](https://developer.work.weixin.qq.com/document/path/90200) | `user.UserAPI.simple_list` | 企业 | — | `SimpleListResponse` | `GET /cgi-bin/user/simplelist` |
| [使用二次验证](https://developer.work.weixin.qq.com/document/path/99500) | `user.UserAPI.tfa_succ` | 企业 | — | `StatusResponse` | `POST /cgi-bin/user/tfa_succ` |
| [更新成员](https://developer.work.weixin.qq.com/document/path/90197) | `user.UserAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/user/update` |

### department

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建部门](https://developer.work.weixin.qq.com/document/path/90205) | `department.DepartmentAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/department/create` |
| [删除部门](https://developer.work.weixin.qq.com/document/path/90207) | `department.DepartmentAPI.delete` | 企业 | — | `StatusResponse` | `GET /cgi-bin/department/delete` |
| [获取单个部门详情](https://developer.work.weixin.qq.com/document/path/95351) | `department.DepartmentAPI.get` | 企业 | — | `GetResponse` | `GET /cgi-bin/department/get` |
| [获取部门列表](https://developer.work.weixin.qq.com/document/path/90208) | `department.DepartmentAPI.list` | 企业 | — | `ListResponse` | `GET /cgi-bin/department/list` |
| [获取子部门ID列表](https://developer.work.weixin.qq.com/document/path/95350) | `department.DepartmentAPI.simple_list` | 企业 | — | `SimpleListResponse` | `GET /cgi-bin/department/simplelist` |
| [更新部门](https://developer.work.weixin.qq.com/document/path/90206) | `department.DepartmentAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/department/update` |

### message

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [撤回应用消息](https://developer.work.weixin.qq.com/document/path/94867) | `message.MessageAPI.recall` | 企业 | — | `StatusResponse` | `POST /cgi-bin/message/recall` |
| [向指定成员、部门或标签发送应用消息](https://developer.work.weixin.qq.com/document/path/90236) | `message.MessageAPI.send` | 企业 | — | `SendResponse` | `POST /cgi-bin/message/send` |
| [更新模版卡片消息](https://developer.work.weixin.qq.com/document/path/94888) | `message.MessageAPI.update_template_card` | 企业 | — | `UpdateTemplateCardResponse` | `POST /cgi-bin/message/update_template_card` |

### media

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [下载指定的临时素材](https://developer.work.weixin.qq.com/document/path/90254) | `media.media.MediaAPI.get` | 企业 | — | `Union[bytes, MediaDownload]` | `GET /cgi-bin/media/get` |
| [获取高清语音素材](https://developer.work.weixin.qq.com/document/path/90255) | `media.get.GetAPI.js_sdk` | 企业 | — | `bytes` | `GET /cgi-bin/media/get/jssdk` |
| [查询异步任务结果](https://developer.work.weixin.qq.com/document/path/96219) | `media.media.MediaAPI.get_upload_by_url_result` | 企业 | — | `GetUploadByUrlResultResponse` | `POST /cgi-bin/media/get_upload_by_url_result` |
| [上传临时素材](https://developer.work.weixin.qq.com/document/path/90253) | `media.media.MediaAPI.upload` | 企业 | — | `MediaUploadResponse` | `POST /cgi-bin/media/upload` |
| [上传附件资源](https://developer.work.weixin.qq.com/document/path/95098) | `media.media.MediaAPI.upload_attachment` | 企业 | — | `MediaUploadResponse` | `POST /cgi-bin/media/upload_attachment` |
| [生成异步上传任务](https://developer.work.weixin.qq.com/document/path/96219) | `media.media.MediaAPI.upload_by_url` | 企业 | — | `UploadByUrlResponse` | `POST /cgi-bin/media/upload_by_url` |
| [上传图片](https://developer.work.weixin.qq.com/document/path/90256) | `media.media.MediaAPI.upload_img` | 企业 | — | `UploadImgResponse` | `POST /cgi-bin/media/uploadimg` |

### webhook

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [通过群机器人 Webhook 发送消息](https://developer.work.weixin.qq.com/document/path/99110) | `webhook.WebhookAPI.send` | Webhook key | — | `StatusResponse` | `POST /cgi-bin/webhook/send` |
| [为群机器人上传临时文件或语音素材](https://developer.work.weixin.qq.com/document/path/99110) | `webhook.WebhookAPI.upload_media` | Webhook key | — | `MediaUploadResponse` | `POST /cgi-bin/webhook/upload_media` |

### cgi_bin

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取企业微信接口IP段](https://developer.work.weixin.qq.com/document/path/92520) | `cgi_bin.CgiBinAPI.get_api_domain_ip` | 企业 | — | `GetApiDomainIpResponse` | `GET /cgi-bin/get_api_domain_ip` |
| [获取企业微信回调服务器的 IP 段](https://developer.work.weixin.qq.com/document/path/92521) | `cgi_bin.CgiBinAPI.get_callback_ip` | 企业 | — | `GetCallbackIpResponse` | `GET /cgi-bin/getcallbackip` |
| [获取企业的 JS-SDK 签名票据](https://developer.work.weixin.qq.com/document/path/90506) | `cgi_bin.CgiBinAPI.get_js_api_ticket` | 企业 | — | `GetJsApiTicketResponse` | `GET /cgi-bin/get_jsapi_ticket` |
| [打开个人聊天窗口schema](https://developer.work.weixin.qq.com/document/path/94345) | `cgi_bin.CgiBinAPI.get_launch_code` | 企业 | — | `GetLaunchCodeResponse` | `POST /cgi-bin/get_launch_code` |
| [获取当前企业应用的接口调用凭据](https://developer.work.weixin.qq.com/document/path/91039) | `cgi_bin.CgiBinAPI.get_token` | 企业 secret | — | `AccessTokenResponse` | `GET /cgi-bin/gettoken` |

## 身份与授权

### service

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加设备实例](https://developer.work.weixin.qq.com/document/path/90626) | `service.service.ServiceAPI.add_device` | 服务商 | — | `AddDeviceResponse` | `POST /cgi-bin/service/add_device` |
| [获取访问用户敏感信息](https://developer.work.weixin.qq.com/document/path/91122) | `service.auth.AuthAPI.get_user_detail_3rd` | 套件 | — | `GetUserDetail3rdResponse` | `POST /cgi-bin/service/auth/getuserdetail3rd` |
| [获取访问用户身份](https://developer.work.weixin.qq.com/document/path/91121) | `service.auth.AuthAPI.get_user_info_3rd` | 套件 | — | `GetUserInfo3rdResponse` | `GET /cgi-bin/service/auth/getuserinfo3rd` |
| [获取异步任务结果](https://developer.work.weixin.qq.com/document/path/91882) | `service.batch.BatchAPI.get_result` | 服务商 | — | `GetResultResponse` | `GET /cgi-bin/service/batch/getresult` |
| [批量将成员 userid 转为服务商的 open_userid](https://developer.work.weixin.qq.com/document/path/97062) | `service.batch.BatchAPI.user_id_to_open_user_id` | 服务商 | — | `UserIdToOpenUserIdResponse` | `POST /cgi-bin/service/batch/userid_to_openuserid` |
| [安装第三方应用](https://developer.work.weixin.qq.com/document/path/92823) | `service.service.ServiceAPI.batch_auth` | 企业 | — | `BatchAuthResponse` | `POST /cgi-bin/service/batch_auth` |
| [通讯录批量搜索](https://developer.work.weixin.qq.com/document/path/91844) | `service.contact.ContactAPI.batch_search` | 服务商 | — | `BatchSearchResponse` | `POST /cgi-bin/service/contact/batchsearch` |
| [异步通讯录id转译](https://developer.work.weixin.qq.com/document/path/91846) | `service.contact.ContactAPI.id_translate` | 服务商 | — | `IdTranslateResponse` | `POST /cgi-bin/service/contact/id_translate` |
| [通讯录单个搜索](https://developer.work.weixin.qq.com/document/path/91844) | `service.contact.ContactAPI.search` | 服务商 | — | `SearchResponse` | `POST /cgi-bin/service/contact/search` |
| [通讯录userid排序](https://developer.work.weixin.qq.com/document/path/92093) | `service.contact.ContactAPI.sort` | 服务商 | — | `SortResponse` | `POST /cgi-bin/service/contact/sort` |
| [corpid转换](https://developer.work.weixin.qq.com/document/path/96516) | `service.service.ServiceAPI.corp_id_to_open_corp_id` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/service/corpid_to_opencorpid` |
| [获取代支付流水](https://developer.work.weixin.qq.com/document/path/99602) | `service.customer_acquisition.CustomerAcquisitionAPI.get_bill_list` | 套件 | — | `GetBillListResponse` | `POST /cgi-bin/service/customer_acquisition/get_bill_list` |
| [取消授权通讯录应用](https://developer.work.weixin.qq.com/document/path/92824) | `service.service.ServiceAPI.del_contact_auth` | 企业 | — | `StatusResponse` | `GET /cgi-bin/service/del_contact_auth` |
| [删除设备实例](https://developer.work.weixin.qq.com/document/path/92770) | `service.service.ServiceAPI.del_device` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/service/del_device` |
| [设置迁移完成](https://developer.work.weixin.qq.com/document/path/96516) | `service.external_contact.ExternalContactAPI.finish_external_user_id_migration` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/service/externalcontact/finish_external_userid_migration` |
| [上传设备日志](https://developer.work.weixin.qq.com/document/path/91475) | `service.service.ServiceAPI.fetch_device_log` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/service/fetch_device_log` |
| [代开发应用设置迁移完成](https://developer.work.weixin.qq.com/document/path/96518) | `service.service.ServiceAPI.finish_open_id_migration` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/service/finish_openid_migration` |
| [充值账户余额查询](https://developer.work.weixin.qq.com/document/path/100137) | `service.service.ServiceAPI.get_account_balance` | 服务商 | — | `GetAccountBalanceResponse` | `GET /cgi-bin/service/get_account_balance` |
| [获取应用的管理员列表](https://developer.work.weixin.qq.com/document/path/90791) | `service.service.ServiceAPI.get_admin_list` | 套件 | — | `GetAdminListResponse` | `POST /cgi-bin/service/get_admin_list` |
| [获取应用二维码](https://developer.work.weixin.qq.com/document/path/95430) | `service.service.ServiceAPI.get_app_qr_code` | 套件 | — | `Union[bytes, StatusResponse]` | `POST /cgi-bin/service/get_app_qrcode` |
| [查询授权企业的应用授权信息](https://developer.work.weixin.qq.com/document/path/90604) | `service.service.ServiceAPI.get_auth_info` | 套件 | — | `GetAuthInfoResponse` | `POST /cgi-bin/service/get_auth_info` |
| [获取第三方应用在授权企业的调用凭据](https://developer.work.weixin.qq.com/document/path/90605) | `service.service.ServiceAPI.get_corp_token` | 套件 | — | `AccessTokenResponse` | `POST /cgi-bin/service/get_corp_token` |
| [获取带参授权链接](https://developer.work.weixin.qq.com/document/path/98744) | `service.service.ServiceAPI.get_customized_auth_url` | 服务商 | — | `GetCustomizedAuthUrlResponse` | `POST /cgi-bin/service/get_customized_auth_url` |
| [查询设备绑定信息](https://developer.work.weixin.qq.com/document/path/90753) | `service.service.ServiceAPI.get_device_auth_info` | 服务商 | — | `GetDeviceAuthInfoResponse` | `POST /cgi-bin/service/get_device_auth_info` |
| [获取登录服务商网站的用户信息](https://developer.work.weixin.qq.com/document/path/91125) | `service.service.ServiceAPI.get_login_info` | 服务商 | — | `GetLoginInfoResponse` | `POST /cgi-bin/service/get_login_info` |
| [获取订单详情](https://developer.work.weixin.qq.com/document/path/91909) | `service.service.ServiceAPI.get_order` | 套件 | — | `GetOrderResponse` | `POST /cgi-bin/service/get_order` |
| [获取订单列表](https://developer.work.weixin.qq.com/document/path/91910) | `service.service.ServiceAPI.get_order_list` | 套件 | — | `GetOrderListResponse` | `POST /cgi-bin/service/get_order_list` |
| [获取企业永久授权码](https://developer.work.weixin.qq.com/document/path/90603) | `service.service.ServiceAPI.get_permanent_code` | 套件 | — | `GetPermanentCodeResponse` | `POST /cgi-bin/service/get_permanent_code` |
| [获取预授权码](https://developer.work.weixin.qq.com/document/path/90601) | `service.service.ServiceAPI.get_pre_auth_code` | 套件 | — | `GetPreAuthCodeResponse` | `GET /cgi-bin/service/get_pre_auth_code` |
| [获取服务商的接口调用凭据](https://developer.work.weixin.qq.com/document/path/91200) | `service.service.ServiceAPI.get_provider_token` | 服务商 secret | — | `ProviderTokenResponse` | `POST /cgi-bin/service/get_provider_token` |
| [获取注册码](https://developer.work.weixin.qq.com/document/path/90581) | `service.service.ServiceAPI.get_register_code` | 服务商 | — | `GetRegisterCodeResponse` | `POST /cgi-bin/service/get_register_code` |
| [查询注册状态](https://developer.work.weixin.qq.com/document/path/90582) | `service.service.ServiceAPI.get_register_info` | 服务商 | — | `GetRegisterInfoResponse` | `POST /cgi-bin/service/get_register_info` |
| [获取第三方应用或代开发模板的调用凭据](https://developer.work.weixin.qq.com/document/path/90600) | `service.service.ServiceAPI.get_suite_token` | 套件 ticket | — | `SuiteTokenResponse` | `POST /cgi-bin/service/get_suite_token` |
| [获取访问用户身份](https://developer.work.weixin.qq.com/document/path/91711) | `service.service.ServiceAPI.get_user_info_3rd` | 套件 | — | `GetUserInfo3rdResponse` | `GET /cgi-bin/service/getuserinfo3rd` |
| [获取设备列表](https://developer.work.weixin.qq.com/document/path/91346) | `service.service.ServiceAPI.list_device` | 服务商 | — | `ListDeviceResponse` | `POST /cgi-bin/service/list_device` |
| [服务商上传临时素材](https://developer.work.weixin.qq.com/document/path/99310) | `service.media.MediaAPI.upload` | 服务商 | — | `MediaUploadResponse` | `POST /cgi-bin/service/media/upload` |
| [用小程序临时登录码换取用户身份和会话密钥](https://developer.work.weixin.qq.com/document/path/92423) | `service.mini_program.MiniProgramAPI.js_code_to_session` | 套件 | — | `JsCodeToSessionResponse` | `GET /cgi-bin/service/miniprogram/jscode2session` |
| [延长试用期](https://developer.work.weixin.qq.com/document/path/91913) | `service.service.ServiceAPI.prolong_try` | 套件 | — | `ProlongTryResponse` | `POST /cgi-bin/service/prolong_try` |
| [重置设备SecretNo](https://developer.work.weixin.qq.com/document/path/90631) | `service.service.ServiceAPI.reset_secret_no` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/service/reset_secret_no` |
| [获取家校访问用户身份](https://developer.work.weixin.qq.com/document/path/95790) | `service.school.SchoolAPI.get_user_info_3rd` | 套件 | — | `GetUserInfo3rdResponse` | `GET /cgi-bin/service/school/getuserinfo3rd` |
| [设置打印机支持状态](https://developer.work.weixin.qq.com/document/path/92782) | `service.service.ServiceAPI.set_printer_support_state` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/service/set_printer_support_state` |
| [设置企业相关配置](https://developer.work.weixin.qq.com/document/path/92821) | `service.service.ServiceAPI.set_school_config` | 企业 | — | `StatusResponse` | `POST /cgi-bin/service/set_school_config` |
| [设置授权配置](https://developer.work.weixin.qq.com/document/path/90602) | `service.service.ServiceAPI.set_session_info` | 套件 | — | `StatusResponse` | `POST /cgi-bin/service/set_session_info` |
| [查询授权企业的应用授权信息](https://developer.work.weixin.qq.com/document/path/100779) | `service.v2.V2API.get_auth_info` | 套件 | — | `GetAuthInfoResponse` | `POST /cgi-bin/service/v2/get_auth_info` |
| [用临时授权码换取企业永久授权码及授权信息](https://developer.work.weixin.qq.com/document/path/100776) | `service.v2.V2API.get_permanent_code` | 套件 | — | `GetPermanentCodeResponse` | `POST /cgi-bin/service/v2/get_permanent_code` |

### corp_group

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [external_userid查询pending_id](https://developer.work.weixin.qq.com/document/path/97357) | `corp_group.batch.BatchAPI.external_user_id_to_pending_id` | 企业 | — | `ExternalUserIdToPendingIdResponse` | `POST /cgi-bin/corpgroup/batch/external_userid_to_pending_id` |
| [获取企业上下游通讯录下的企业信息](https://developer.work.weixin.qq.com/document/path/95820) | `corp_group.corp.CorpAPI.get_chain_corp_info` | 企业 | — | `GetChainCorpInfoResponse` | `POST /cgi-bin/corpgroup/corp/get_chain_corpinfo` |
| [获取企业上下游通讯录分组下的企业详情列表](https://developer.work.weixin.qq.com/document/path/95820) | `corp_group.corp.CorpAPI.get_chain_corp_info_list` | 企业 | — | `GetChainCorpInfoListResponse` | `POST /cgi-bin/corpgroup/corp/get_chain_corpinfo_list` |
| [获取上下游通讯录分组](https://developer.work.weixin.qq.com/document/path/95820) | `corp_group.corp.CorpAPI.get_chain_group` | 企业 | — | `GetChainGroupResponse` | `POST /cgi-bin/corpgroup/corp/get_chain_group` |
| [获取上下游列表](https://developer.work.weixin.qq.com/document/path/95820) | `corp_group.corp.CorpAPI.get_chain_list` | 企业 | — | `GetChainListResponse` | `GET /cgi-bin/corpgroup/corp/get_chain_list` |
| [查询成员自定义id](https://developer.work.weixin.qq.com/document/path/97441) | `corp_group.corp.CorpAPI.get_chain_user_custom_id` | 企业 | — | `GetChainUserCustomIdResponse` | `POST /cgi-bin/corpgroup/corp/get_chain_user_custom_id` |
| [获取下级/下游企业的access_token](https://developer.work.weixin.qq.com/document/path/93359) | `corp_group.corp.CorpAPI.get_token` | 企业 | 第三方 | `AccessTokenResponse` | `POST /cgi-bin/corpgroup/corp/gettoken` |
| [获取应用共享信息](https://developer.work.weixin.qq.com/document/path/93403) | `corp_group.corp.CorpAPI.list_app_share_info` | 企业 | — | `ListAppShareInfoResponse` | `POST /cgi-bin/corpgroup/corp/list_app_share_info` |
| [移除企业](https://developer.work.weixin.qq.com/document/path/95822) | `corp_group.corp.CorpAPI.remove_corp` | 企业 | — | `StatusResponse` | `POST /cgi-bin/corpgroup/corp/remove_corp` |
| [获取下级企业加入的上下游](https://developer.work.weixin.qq.com/document/path/97442) | `corp_group.corp_group.CorpGroupAPI.get_corp_shared_chain_list` | 企业 | — | `GetCorpSharedChainListResponse` | `POST /cgi-bin/corpgroup/get_corp_shared_chain_list` |
| [获取异步任务结果](https://developer.work.weixin.qq.com/document/path/95823) | `corp_group.corp_group.CorpGroupAPI.get_result` | 企业 | — | `GetResultResponse` | `GET /cgi-bin/corpgroup/getresult` |
| [批量导入上下游联系人](https://developer.work.weixin.qq.com/document/path/95821) | `corp_group.corp_group.CorpGroupAPI.import_chain_contact` | 企业 | — | `ImportChainContactResponse` | `POST /cgi-bin/corpgroup/import_chain_contact` |
| [新增对接规则](https://developer.work.weixin.qq.com/document/path/95634) | `corp_group.rule.RuleAPI.add_rule` | 企业 | — | `AddRuleResponse` | `POST /cgi-bin/corpgroup/rule/add_rule` |
| [删除对接规则](https://developer.work.weixin.qq.com/document/path/95632) | `corp_group.rule.RuleAPI.delete_rule` | 企业 | — | `StatusResponse` | `POST /cgi-bin/corpgroup/rule/delete_rule` |
| [获取对接规则详情](https://developer.work.weixin.qq.com/document/path/95633) | `corp_group.rule.RuleAPI.get_rule_info` | 企业 | — | `GetRuleInfoResponse` | `POST /cgi-bin/corpgroup/rule/get_rule_info` |
| [获取对接规则id列表](https://developer.work.weixin.qq.com/document/path/95631) | `corp_group.rule.RuleAPI.list_ids` | 企业 | — | `ListIdsResponse` | `POST /cgi-bin/corpgroup/rule/list_ids` |
| [更新对接规则](https://developer.work.weixin.qq.com/document/path/95635) | `corp_group.rule.RuleAPI.modify_rule` | 企业 | — | `StatusResponse` | `POST /cgi-bin/corpgroup/rule/modify_rule` |
| [将 unionid 转换为上下游已添加客户的 external_userid](https://developer.work.weixin.qq.com/document/path/95818) | `corp_group.corp_group.CorpGroupAPI.union_id_to_external_user_id` | 企业 | — | `UnionIdToExternalUserIdResponse` | `POST /cgi-bin/corpgroup/unionid_to_external_userid` |
| [unionid查询pending_id](https://developer.work.weixin.qq.com/document/path/97357) | `corp_group.corp_group.CorpGroupAPI.union_id_to_pending_id` | 企业 | — | `UnionIdToPendingIdResponse` | `POST /cgi-bin/corpgroup/unionid_to_pending_id` |

### ai_bot

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [查询群聊同步开关](https://developer.work.weixin.qq.com/document/path/101948) | `ai_bot.ai_bot.AiBotAPI.get_compat_sync` | 机器人 | — | `GetCompatSyncResponse` | `GET /cgi-bin/aibot/get_compat_sync` |
| [获取调用凭证](https://developer.work.weixin.qq.com/document/path/101910) | `ai_bot.ai_bot.AiBotAPI.get_token` | 机器人签名 | — | `BotTokenResponse` | `POST /cgi-bin/aibot/get_token` |
| [使用响应码主动回复机器人消息](https://developer.work.weixin.qq.com/document/path/101138) | `ai_bot.ai_bot.AiBotAPI.response` | response_code | — | `StatusResponse` | `POST /cgi-bin/aibot/response` |
| [修改群聊同步开关](https://developer.work.weixin.qq.com/document/path/101948) | `ai_bot.ai_bot.AiBotAPI.set_compat_sync` | 机器人 | — | `StatusResponse` | `POST /cgi-bin/aibot/set_compat_sync` |
| [编辑帖子/评论](https://developer.work.weixin.qq.com/document/path/101924) | `ai_bot.topic.TopicAPI.edit` | 机器人 | — | `StatusResponse` | `POST /cgi-bin/aibot/topic/edit` |
| [获取聊天记录内容](https://developer.work.weixin.qq.com/document/path/101959) | `ai_bot.topic.TopicAPI.get_chat_record` | 机器人 | — | `GetChatRecordResponse` | `POST /cgi-bin/aibot/topic/get_chat_record` |
| [获取指定的帖子列表和内容](https://developer.work.weixin.qq.com/document/path/101913) | `ai_bot.topic.TopicAPI.get_post_list` | 机器人 | — | `GetPostListResponse` | `POST /cgi-bin/aibot/topic/get_post_list` |
| [获取指定的评论列表和内容](https://developer.work.weixin.qq.com/document/path/101913) | `ai_bot.topic.TopicAPI.get_reply_list` | 机器人 | — | `GetReplyListResponse` | `POST /cgi-bin/aibot/topic/get_reply_list` |
| [获取搜索结果详情](https://developer.work.weixin.qq.com/document/path/101923) | `ai_bot.topic.TopicAPI.get_search_result` | 机器人 | — | `GetSearchResultResponse` | `POST /cgi-bin/aibot/topic/get_search_result` |
| [获取频道列表](https://developer.work.weixin.qq.com/document/path/101925) | `ai_bot.topic.TopicAPI.get_topic_list` | 机器人 | — | `GetTopicListResponse` | `POST /cgi-bin/aibot/topic/get_topic_list` |
| [获取频道成员列表](https://developer.work.weixin.qq.com/document/path/101925) | `ai_bot.topic.TopicAPI.get_topic_member_list` | 机器人 | — | `GetTopicMemberListResponse` | `POST /cgi-bin/aibot/topic/get_topic_member_list` |
| [贴表情/取消贴表情](https://developer.work.weixin.qq.com/document/path/101915) | `ai_bot.topic.TopicAPI.post_emoji` | 机器人 | — | `StatusResponse` | `POST /cgi-bin/aibot/topic/post_emoji` |
| [撤回帖子/评论](https://developer.work.weixin.qq.com/document/path/101924) | `ai_bot.topic.TopicAPI.recall` | 机器人 | — | `StatusResponse` | `POST /cgi-bin/aibot/topic/recall` |
| [搜索频道列表](https://developer.work.weixin.qq.com/document/path/101923) | `ai_bot.topic.TopicAPI.search` | 机器人 | — | `SearchResponse` | `POST /cgi-bin/aibot/topic/search` |
| [发送帖子](https://developer.work.weixin.qq.com/document/path/101924) | `ai_bot.topic.TopicAPI.send_post` | 机器人 | — | `SendPostResponse` | `POST /cgi-bin/aibot/topic/send_post` |
| [发送评论](https://developer.work.weixin.qq.com/document/path/101915) | `ai_bot.topic.TopicAPI.send_reply` | 机器人 | — | `SendReplyResponse` | `POST /cgi-bin/aibot/topic/send_reply` |
| [上传分片](https://developer.work.weixin.qq.com/document/path/101917) | `ai_bot.ai_bot.AiBotAPI.upload_media_chunk` | 机器人 | — | `StatusResponse` | `POST /cgi-bin/aibot/upload_media_chunk` |
| [完成上传](https://developer.work.weixin.qq.com/document/path/101917) | `ai_bot.ai_bot.AiBotAPI.upload_media_finish` | 机器人 | — | `UploadMediaFinishResponse` | `POST /cgi-bin/aibot/upload_media_finish` |
| [上传初始化](https://developer.work.weixin.qq.com/document/path/101917) | `ai_bot.ai_bot.AiBotAPI.upload_media_init` | 机器人 | — | `UploadMediaInitResponse` | `POST /cgi-bin/aibot/upload_media_init` |

### open_hw

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取设备身份识别二维码](https://developer.work.weixin.qq.com/document/path/98024) | `open_hw.device.DeviceAPI.gen_id_dynamic_qr_code` | 型号 | — | `GenIdDynamicQrCodeResponse` | `POST /cgi-bin/openhw/device/gen_id_dynamic_qrcode` |
| [获取设备管理二维码](https://developer.work.weixin.qq.com/document/path/98023) | `open_hw.device.DeviceAPI.gen_login_qr_code` | 设备 | — | `GenLoginQrCodeResponse` | `POST /cgi-bin/openhw/device/gen_login_qrcode` |
| [获取设备详情](https://developer.work.weixin.qq.com/document/path/95982) | `open_hw.device.DeviceAPI.get_device_detail` | 型号 | — | `GetDeviceDetailResponse` | `POST /cgi-bin/openhw/device/get_device_detail` |
| [获取打印文件](https://developer.work.weixin.qq.com/document/path/96408) | `open_hw.device.DeviceAPI.get_printer_job_download_url` | 设备 | — | `GetPrinterJobDownloadUrlResponse` | `POST /cgi-bin/openhw/device/get_printer_job_download_url` |
| [获取打印任务列表](https://developer.work.weixin.qq.com/document/path/96407) | `open_hw.device.DeviceAPI.get_printer_job_list` | 设备 | — | `GetPrinterJobListResponse` | `POST /cgi-bin/openhw/device/get_printer_job_list` |
| [获取设备中指定成员的信息](https://developer.work.weixin.qq.com/document/path/96037) | `open_hw.device.DeviceAPI.get_user_info_by_ids` | 设备 | — | `GetUserInfoByIdsResponse` | `POST /cgi-bin/openhw/device/get_userinfo_by_ids` |
| [全量获取设备成员列表](https://developer.work.weixin.qq.com/document/path/95984) | `open_hw.device.DeviceAPI.get_user_info_by_page` | 设备 | — | `GetUserInfoByPageResponse` | `POST /cgi-bin/openhw/device/get_userinfo_by_page` |
| [上传扫描文件](https://developer.work.weixin.qq.com/document/path/96410) | `open_hw.device.DeviceAPI.push_scan_file` | 设备 | — | `StatusResponse` | `POST /cgi-bin/openhw/device/push_scan_file` |
| [上报门禁通行记录](https://developer.work.weixin.qq.com/document/path/95997) | `open_hw.device.DeviceAPI.report_access_data` | 设备 | — | `ReportAccessDataResponse` | `POST /cgi-bin/openhw/device/report_access_data` |
| [上报成员识别信息变化结果](https://developer.work.weixin.qq.com/document/path/96000) | `open_hw.device.DeviceAPI.report_bio_info_result` | 设备 | — | `StatusResponse` | `POST /cgi-bin/openhw/device/report_bio_info_result` |
| [上报考勤打卡记录](https://developer.work.weixin.qq.com/document/path/95985) | `open_hw.device.DeviceAPI.report_check_in_data` | 设备 | — | `ReportCheckInDataResponse` | `POST /cgi-bin/openhw/device/report_checkin_data` |
| [更新设备状态](https://developer.work.weixin.qq.com/document/path/95983) | `open_hw.device.DeviceAPI.report_device_status` | 设备 | — | `StatusResponse` | `POST /cgi-bin/openhw/device/report_device_status` |
| [上报设备固件升级结果](https://developer.work.weixin.qq.com/document/path/95999) | `open_hw.device.DeviceAPI.report_firmware_upgrade_result` | 设备 | — | `StatusResponse` | `POST /cgi-bin/openhw/device/report_firmware_upgrade_result` |
| [上报打印任务状态](https://developer.work.weixin.qq.com/document/path/96409) | `open_hw.device.DeviceAPI.report_printer_job_status` | 设备 | — | `StatusResponse` | `POST /cgi-bin/openhw/device/report_printer_job_status` |
| [上报打印机状态变更](https://developer.work.weixin.qq.com/document/path/96411) | `open_hw.device.DeviceAPI.report_printer_status` | 设备 | — | `StatusResponse` | `POST /cgi-bin/openhw/device/report_printer_status` |
| [上报远程开门结果](https://developer.work.weixin.qq.com/document/path/96048) | `open_hw.device.DeviceAPI.report_remote_open_result` | 设备 | — | `StatusResponse` | `POST /cgi-bin/openhw/device/report_remote_open_result` |
| [上报体温检测记录](https://developer.work.weixin.qq.com/document/path/95986) | `open_hw.device.DeviceAPI.report_temperature_data` | 设备 | — | `ReportTemperatureDataResponse` | `POST /cgi-bin/openhw/device/report_temperature_data` |
| [返回转码后的打印文件](https://developer.work.weixin.qq.com/document/path/96412) | `open_hw.device.DeviceAPI.set_printer_job_trans_result` | 设备 | — | `StatusResponse` | `POST /cgi-bin/openhw/device/set_printer_job_trans_result` |
| [获取设备授权密钥](https://developer.work.weixin.qq.com/document/path/95993) | `open_hw.open_hw.OpenHwAPI.get_device_secret` | 型号 | — | `GetDeviceSecretResponse` | `POST /cgi-bin/openhw/get_device_secret` |
| [获取设备调用凭证](https://developer.work.weixin.qq.com/document/path/96022) | `open_hw.open_hw.OpenHwAPI.get_device_token` | 型号 | — | `DeviceTokenResponse` | `POST /cgi-bin/openhw/get_device_token` |
| [获取设备型号调用凭证](https://developer.work.weixin.qq.com/document/path/95992) | `open_hw.open_hw.OpenHwAPI.get_model_token` | 型号 ticket | — | `ModelTokenResponse` | `POST /cgi-bin/openhw/get_model_token` |
| [录入设备](https://developer.work.weixin.qq.com/document/path/95980) | `open_hw.model.ModelAPI.register_sn` | 型号 | — | `RegisterSnResponse` | `POST /cgi-bin/openhw/model/register_sn` |
| [删除设备](https://developer.work.weixin.qq.com/document/path/95981) | `open_hw.model.ModelAPI.unregister_sn` | 型号 | — | `StatusResponse` | `POST /cgi-bin/openhw/model/unregister_sn` |

### mini_program

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [用小程序临时登录码换取用户身份和会话密钥](https://developer.work.weixin.qq.com/document/path/91507) | `mini_program.MiniProgramAPI.js_code_to_session` | 企业 | — | `JsCodeToSessionResponse` | `GET /cgi-bin/miniprogram/jscode2session` |
| [获取下级/下游企业小程序session](https://developer.work.weixin.qq.com/document/path/93355) | `mini_program.MiniProgramAPI.transfer_session` | 下游企业 | — | `TransferSessionResponse` | `POST /cgi-bin/miniprogram/transfer_session` |

### sync

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [设置通讯录同步完成](https://developer.work.weixin.qq.com/document/path/90584) | `sync.SyncAPI.contact_sync_success` | 注册同步 | — | `StatusResponse` | `GET /cgi-bin/sync/contact_sync_success` |

## 企业与应用管理

### agent

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [批量设置应用在用户工作台展示的数据](https://developer.work.weixin.qq.com/document/path/92535) | `agent.AgentAPI.batch_set_workbench_data` | 企业 | — | `StatusResponse` | `POST /cgi-bin/agent/batch_set_workbench_data` |
| [自建应用迁移成代开发应用](https://developer.work.weixin.qq.com/document/path/99617) | `agent.AgentAPI.claim_customized_app` | 企业 | — | `StatusResponse` | `POST /cgi-bin/agent/claim_customized_app` |
| [删除应用](https://developer.work.weixin.qq.com/document/path/92827) | `agent.AgentAPI.delete` | 企业 | — | `StatusResponse` | `POST /cgi-bin/agent/delete` |
| [获取指定的应用详情](https://developer.work.weixin.qq.com/document/path/90227) | `agent.AgentAPI.get` | 企业 | — | `GetResponse` | `GET /cgi-bin/agent/get` |
| [获取应用管理员列表](https://developer.work.weixin.qq.com/document/path/100073) | `agent.AgentAPI.get_admin_list` | 企业 | — | `GetAdminListResponse` | `POST /cgi-bin/agent/get_admin_list` |
| [获取应用权限详情](https://developer.work.weixin.qq.com/document/path/99052) | `agent.AgentAPI.get_permissions` | 企业 | — | `GetPermissionsResponse` | `POST /cgi-bin/agent/get_permissions` |
| [获取应用在用户工作台展示的数据](https://developer.work.weixin.qq.com/document/path/92535) | `agent.AgentAPI.get_workbench_data` | 企业 | — | `GetWorkbenchDataResponse` | `POST /cgi-bin/agent/get_workbench_data` |
| [获取应用在工作台展示的模版](https://developer.work.weixin.qq.com/document/path/92535) | `agent.AgentAPI.get_workbench_template` | 企业 | — | `GetWorkbenchTemplateResponse` | `POST /cgi-bin/agent/get_workbench_template` |
| [获取access_token对应的应用列表](https://developer.work.weixin.qq.com/document/path/90227) | `agent.AgentAPI.list` | 企业 | — | `ListResponse` | `GET /cgi-bin/agent/list` |
| [获取企业应用分组列表](https://developer.work.weixin.qq.com/document/path/92820) | `agent.AgentAPI.list_group` | 企业 | — | `ListGroupResponse` | `GET /cgi-bin/agent/list_group` |
| [自建应用迁移成代开发自建应用](https://developer.work.weixin.qq.com/document/path/96072) | `agent.AgentAPI.migrate_to_customized_app` | 企业 | — | `StatusResponse` | `POST /cgi-bin/agent/migrate_to_customized_app` |
| [批量设置分组](https://developer.work.weixin.qq.com/document/path/92820) | `agent.AgentAPI.replace_group` | 企业 | — | `StatusResponse` | `POST /cgi-bin/agent/replace_group` |
| [设置应用](https://developer.work.weixin.qq.com/document/path/90228) | `agent.AgentAPI.set` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/agent/set` |
| [设置授权应用可见范围](https://developer.work.weixin.qq.com/document/path/90583) | `agent.AgentAPI.set_scope` | 注册同步 | — | `SetScopeResponse` | `POST /cgi-bin/agent/set_scope` |
| [设置应用在用户工作台展示的数据](https://developer.work.weixin.qq.com/document/path/92535) | `agent.AgentAPI.set_workbench_data` | 企业 | — | `StatusResponse` | `POST /cgi-bin/agent/set_workbench_data` |
| [设置应用在工作台展示的模版](https://developer.work.weixin.qq.com/document/path/92535) | `agent.AgentAPI.set_workbench_template` | 企业 | — | `StatusResponse` | `POST /cgi-bin/agent/set_workbench_template` |

### auth

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取用户二次验证信息](https://developer.work.weixin.qq.com/document/path/99499) | `auth.AuthAPI.get_tfa_info` | 企业 | 代开发、第三方 | `GetTfaInfoResponse` | `POST /cgi-bin/auth/get_tfa_info` |
| [获取访问用户敏感信息](https://developer.work.weixin.qq.com/document/path/95833) | `auth.AuthAPI.get_user_detail` | 企业 | — | `GetUserDetailResponse` | `POST /cgi-bin/auth/getuserdetail` |
| [获取访问用户身份](https://developer.work.weixin.qq.com/document/path/91023) | `auth.AuthAPI.get_user_info` | 企业 | — | `GetUserInfoResponse` | `GET /cgi-bin/auth/getuserinfo` |

### corp

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取接口高频调用凭据](https://developer.work.weixin.qq.com/document/path/96168) | `corp.CorpAPI.apply_mass_call_ticket` | 企业 | — | `ApplyMassCallTicketResponse` | `GET /cgi-bin/corp/apply_mass_call_ticket` |
| [获取审批数据（旧）](https://developer.work.weixin.qq.com/document/path/91530) | `corp.CorpAPI.get_approval_data` | 企业 | — | `GetApprovalDataResponse` | `POST /cgi-bin/corp/getapprovaldata` |
| [获取加入企业二维码](https://developer.work.weixin.qq.com/document/path/91714) | `corp.CorpAPI.get_join_qr_code` | 企业 | — | `GetJoinQrCodeResponse` | `GET /cgi-bin/corp/get_join_qrcode` |
| [查询应用审批单的当前状态](https://developer.work.weixin.qq.com/document/path/90269) | `corp.CorpAPI.get_open_approval_data` | 企业 | — | `GetOpenApprovalDataResponse` | `POST /cgi-bin/corp/getopenapprovaldata` |
| [代开发应用查询迁移状态](https://developer.work.weixin.qq.com/document/path/96518) | `corp.CorpAPI.get_open_id_migration` | 企业 | 自建 | `GetOpenIdMigrationResponse` | `POST /cgi-bin/corp/get_openid_migration` |

### batch

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取异步任务结果](https://developer.work.weixin.qq.com/document/path/90983) | `batch.BatchAPI.get_result` | 企业 | — | `GetResultResponse` | `GET /cgi-bin/batch/getresult` |
| [邀请成员](https://developer.work.weixin.qq.com/document/path/90975) | `batch.BatchAPI.invite` | 企业 | — | `InviteResponse` | `POST /cgi-bin/batch/invite` |
| [将服务商或机器人的密文成员 ID 转为企业 userid](https://developer.work.weixin.qq.com/document/path/95884) | `batch.BatchAPI.open_user_id_to_user_id` | 企业 | 代开发、第三方 | `OpenUserIdToUserIdResponse` | `POST /cgi-bin/batch/openuserid_to_userid` |
| [全量覆盖部门](https://developer.work.weixin.qq.com/document/path/90982) | `batch.BatchAPI.replace_party` | 企业 | — | `ReplacePartyResponse` | `POST /cgi-bin/batch/replaceparty` |
| [全量覆盖成员](https://developer.work.weixin.qq.com/document/path/90981) | `batch.BatchAPI.replace_user` | 企业 | — | `ReplaceUserResponse` | `POST /cgi-bin/batch/replaceuser` |
| [增量更新成员](https://developer.work.weixin.qq.com/document/path/90980) | `batch.BatchAPI.sync_user` | 企业 | — | `SyncUserResponse` | `POST /cgi-bin/batch/syncuser` |
| [将企业 userid 转为服务商的 open_userid](https://developer.work.weixin.qq.com/document/path/96516) | `batch.BatchAPI.user_id_to_open_user_id` | 企业 | 自建 | `UserIdToOpenUserIdResponse` | `POST /cgi-bin/batch/userid_to_openuserid` |

### contact_rule

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建规则](https://developer.work.weixin.qq.com/document/path/101536) | `contact_rule.ContactRuleAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/contactrule/create` |
| [删除规则](https://developer.work.weixin.qq.com/document/path/101540) | `contact_rule.ContactRuleAPI.delete` | 企业 | — | `StatusResponse` | `POST /cgi-bin/contactrule/delete` |
| [读取规则列表](https://developer.work.weixin.qq.com/document/path/101537) | `contact_rule.ContactRuleAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/contactrule/list` |
| [修改规则](https://developer.work.weixin.qq.com/document/path/101539) | `contact_rule.ContactRuleAPI.update` | 企业 | — | `UpdateResponse` | `POST /cgi-bin/contactrule/update` |

### export

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [导出部门](https://developer.work.weixin.qq.com/document/path/94852) | `export.ExportAPI.department` | 企业 | — | `DepartmentResponse` | `POST /cgi-bin/export/department` |
| [获取导出结果](https://developer.work.weixin.qq.com/document/path/94854) | `export.ExportAPI.get_result` | 企业 | — | `GetResultResponse` | `GET /cgi-bin/export/get_result` |
| [导出成员](https://developer.work.weixin.qq.com/document/path/94849) | `export.ExportAPI.simple_user` | 企业 | — | `SimpleUserResponse` | `POST /cgi-bin/export/simple_user` |
| [导出标签成员](https://developer.work.weixin.qq.com/document/path/94853) | `export.ExportAPI.tag_user` | 企业 | — | `TagUserResponse` | `POST /cgi-bin/export/taguser` |
| [导出成员详情](https://developer.work.weixin.qq.com/document/path/94851) | `export.ExportAPI.user` | 企业 | — | `UserResponse` | `POST /cgi-bin/export/user` |

### id_convert

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [申请群ID的升级](https://developer.work.weixin.qq.com/document/path/99601) | `id_convert.id_convert.IdConvertAPI.apply_to_upgrade_chat_id` | 企业 | 自建、第三方 | `StatusResponse` | `POST /cgi-bin/idconvert/apply_to_upgrade_chatid` |
| [external_userid查询pending_id](https://developer.work.weixin.qq.com/document/path/95900) | `id_convert.batch.BatchAPI.external_user_id_to_pending_id` | 企业 | 自建 | `ExternalUserIdToPendingIdResponse` | `POST /cgi-bin/idconvert/batch/external_userid_to_pending_id` |
| [批量转换升级后的客户群 ID](https://developer.work.weixin.qq.com/document/path/99601) | `id_convert.id_convert.IdConvertAPI.chat_id` | 企业 | 自建、第三方 | `ChatIdResponse` | `POST /cgi-bin/idconvert/chatid` |
| [tmp_external_userid的转换](https://developer.work.weixin.qq.com/document/path/98729) | `id_convert.id_convert.IdConvertAPI.convert_tmp_external_user_id` | 企业 | — | `ConvertTmpExternalUserIdResponse` | `POST /cgi-bin/idconvert/convert_tmp_external_userid` |
| [客户标签ID的转换](https://developer.work.weixin.qq.com/document/path/96169) | `id_convert.id_convert.IdConvertAPI.external_tag_id` | 企业 | 自建 | `ExternalTagIdResponse` | `POST /cgi-bin/idconvert/external_tagid` |
| [微信客服ID的转换](https://developer.work.weixin.qq.com/document/path/97064) | `id_convert.id_convert.IdConvertAPI.open_kf_id` | 企业 | 自建 | `OpenKfIdResponse` | `POST /cgi-bin/idconvert/open_kfid` |
| [unionid转换为第三方external_userid](https://developer.work.weixin.qq.com/document/path/95900) | `id_convert.id_convert.IdConvertAPI.union_id_to_external_user_id` | 企业 | 自建 | `StatusResponse` | `POST /cgi-bin/idconvert/unionid_to_external_userid` |
| [为代开发模板新授权的企业升级群 ID](https://developer.work.weixin.qq.com/document/path/99601) | `id_convert.id_convert.IdConvertAPI.upgrade_chat_id_for_new_corp` | 套件 | — | `StatusResponse` | `GET /cgi-bin/idconvert/upgrade_chatid_for_new_corp` |

### tag

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [增加标签成员](https://developer.work.weixin.qq.com/document/path/90214) | `tag.TagAPI.add_tag_users` | 企业 | — | `TagUsersResponse` | `POST /cgi-bin/tag/addtagusers` |
| [创建标签](https://developer.work.weixin.qq.com/document/path/90210) | `tag.TagAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/tag/create` |
| [删除标签成员](https://developer.work.weixin.qq.com/document/path/90215) | `tag.TagAPI.del_tag_users` | 企业 | — | `TagUsersResponse` | `POST /cgi-bin/tag/deltagusers` |
| [删除标签](https://developer.work.weixin.qq.com/document/path/90212) | `tag.TagAPI.delete` | 企业 | — | `StatusResponse` | `GET /cgi-bin/tag/delete` |
| [获取标签成员](https://developer.work.weixin.qq.com/document/path/90213) | `tag.TagAPI.get` | 企业 | — | `GetResponse` | `GET /cgi-bin/tag/get` |
| [获取标签列表](https://developer.work.weixin.qq.com/document/path/90216) | `tag.TagAPI.list` | 企业 | — | `ListResponse` | `GET /cgi-bin/tag/list` |
| [更新标签名字](https://developer.work.weixin.qq.com/document/path/90211) | `tag.TagAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/tag/update` |

### ticket

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [按类型获取应用 JS-SDK 或微信卡券签名票据](https://developer.work.weixin.qq.com/document/path/90506) | `ticket.TicketAPI.get` | 企业 | — | `GetResponse` | `GET /cgi-bin/ticket/get` |

### menu

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建菜单](https://developer.work.weixin.qq.com/document/path/90231) | `menu.MenuAPI.create` | 企业 | — | `StatusResponse` | `POST /cgi-bin/menu/create` |
| [删除菜单](https://developer.work.weixin.qq.com/document/path/90233) | `menu.MenuAPI.delete` | 企业 | — | `StatusResponse` | `GET /cgi-bin/menu/delete` |
| [获取菜单](https://developer.work.weixin.qq.com/document/path/90232) | `menu.MenuAPI.get` | 企业 | — | `StatusResponse` | `GET /cgi-bin/menu/get` |

### app_chat

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建群聊会话](https://developer.work.weixin.qq.com/document/path/90245) | `app_chat.AppChatAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/appchat/create` |
| [获取群聊会话](https://developer.work.weixin.qq.com/document/path/98914) | `app_chat.AppChatAPI.get` | 企业 | — | `GetResponse` | `GET /cgi-bin/appchat/get` |
| [应用推送消息](https://developer.work.weixin.qq.com/document/path/90248) | `app_chat.AppChatAPI.send` | 企业 | — | `StatusResponse` | `POST /cgi-bin/appchat/send` |
| [修改群聊会话](https://developer.work.weixin.qq.com/document/path/98913) | `app_chat.AppChatAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/appchat/update` |

## 客户联系与客服

### external_contact

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [配置客户联系「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) | `external_contact.external_contact.ExternalContactAPI.add_contact_way` | 企业 | — | `AddContactWayResponse` | `POST /cgi-bin/externalcontact/add_contact_way` |
| [添加企业客户或班级标签](https://developer.work.weixin.qq.com/document/path/92305) | `external_contact.external_contact.ExternalContactAPI.add_corp_tag` | 企业 | — | `AddCorpTagResponse` | `POST /cgi-bin/externalcontact/add_corp_tag` |
| [添加规则配置](https://developer.work.weixin.qq.com/document/path/92289) | `external_contact.external_contact.ExternalContactAPI.add_follow_rule` | 企业 | — | `AddFollowRuleResponse` | `POST /cgi-bin/externalcontact/add_follow_rule` |
| [新建敏感词规则](https://developer.work.weixin.qq.com/document/path/95097) | `external_contact.external_contact.ExternalContactAPI.add_intercept_rule` | 企业 | — | `AddInterceptRuleResponse` | `POST /cgi-bin/externalcontact/add_intercept_rule` |
| [创建发表任务](https://developer.work.weixin.qq.com/document/path/95094) | `external_contact.external_contact.ExternalContactAPI.add_moment_task` | 企业 | — | `AddMomentTaskResponse` | `POST /cgi-bin/externalcontact/add_moment_task` |
| [创建企业群发](https://developer.work.weixin.qq.com/document/path/92135) | `external_contact.external_contact.ExternalContactAPI.add_msg_template` | 企业 | — | `AddMsgTemplateResponse` | `POST /cgi-bin/externalcontact/add_msg_template` |
| [批量导入家长](https://developer.work.weixin.qq.com/document/path/92310) | `external_contact.external_contact.ExternalContactAPI.add_pending_subsciber` | 企业 | — | `AddPendingSubsciberResponse` | `POST /cgi-bin/externalcontact/add_pending_subsciber` |
| [创建商品图册](https://developer.work.weixin.qq.com/document/path/95096) | `external_contact.external_contact.ExternalContactAPI.add_product_album` | 企业 | — | `AddProductAlbumResponse` | `POST /cgi-bin/externalcontact/add_product_album` |
| [为指定规则组创建企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) | `external_contact.external_contact.ExternalContactAPI.add_strategy_tag` | 企业 | — | `AddStrategyTagResponse` | `POST /cgi-bin/externalcontact/add_strategy_tag` |
| [批量获取客户详情](https://developer.work.weixin.qq.com/document/path/92994) | `external_contact.batch.BatchAPI.get_by_user` | 企业 | — | `GetByUserResponse` | `POST /cgi-bin/externalcontact/batch/get_by_user` |
| [手机号转外部联系人ID](https://developer.work.weixin.qq.com/document/path/92506) | `external_contact.external_contact.ExternalContactAPI.batch_to_external_user_id` | 企业 | — | `BatchToExternalUserIdResponse` | `POST /cgi-bin/externalcontact/batch_to_external_userid` |
| [停止企业群发](https://developer.work.weixin.qq.com/document/path/97611) | `external_contact.external_contact.ExternalContactAPI.cancel_group_msg_send` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/cancel_groupmsg_send` |
| [停止发表企业朋友圈](https://developer.work.weixin.qq.com/document/path/97612) | `external_contact.external_contact.ExternalContactAPI.cancel_moment_task` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/cancel_moment_task` |
| [检查用户是否配置了客户联系功能使用权限](https://developer.work.weixin.qq.com/document/path/96312) | `external_contact.external_contact.ExternalContactAPI.check_follow_user` | 企业 | — | `CheckFollowUserResponse` | `POST /cgi-bin/externalcontact/check_follow_user` |
| [结束临时会话](https://developer.work.weixin.qq.com/document/path/92228) | `external_contact.external_contact.ExternalContactAPI.close_temp_chat` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/close_temp_chat` |
| [获取已服务的外部联系人](https://developer.work.weixin.qq.com/document/path/99434) | `external_contact.external_contact.ExternalContactAPI.contact_list` | 企业 | 代开发、第三方 | `ContactListResponse` | `POST /cgi-bin/externalcontact/contact_list` |
| [外部联系人openid转换](https://developer.work.weixin.qq.com/document/path/92323) | `external_contact.external_contact.ExternalContactAPI.convert_to_open_id` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/convert_to_openid` |
| [创建获客链接](https://developer.work.weixin.qq.com/document/path/97297) | `external_contact.customer_acquisition.CustomerAcquisitionAPI.create_link` | 企业 | — | `CreateLinkResponse` | `POST /cgi-bin/externalcontact/customer_acquisition/create_link` |
| [生成代支付key](https://developer.work.weixin.qq.com/document/path/99603) | `external_contact.customer_acquisition.CustomerAcquisitionAPI.create_once_key` | 企业 | — | `CreateOnceKeyResponse` | `POST /cgi-bin/externalcontact/customer_acquisition/create_once_key` |
| [获取由获客链接添加的客户信息](https://developer.work.weixin.qq.com/document/path/97298) | `external_contact.customer_acquisition.CustomerAcquisitionAPI.customer` | 企业 | — | `CustomerResponse` | `POST /cgi-bin/externalcontact/customer_acquisition/customer` |
| [删除获客链接](https://developer.work.weixin.qq.com/document/path/97297) | `external_contact.customer_acquisition.CustomerAcquisitionAPI.delete_link` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/customer_acquisition/delete_link` |
| [获取获客链接详情](https://developer.work.weixin.qq.com/document/path/97297) | `external_contact.customer_acquisition.CustomerAcquisitionAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/externalcontact/customer_acquisition/get` |
| [获取成员多次收消息详情](https://developer.work.weixin.qq.com/document/path/100130) | `external_contact.customer_acquisition.CustomerAcquisitionAPI.get_chat_info` | 企业 | — | `GetChatInfoResponse` | `POST /cgi-bin/externalcontact/customer_acquisition/get_chat_info` |
| [获取组件授权信息](https://developer.work.weixin.qq.com/document/path/99610) | `external_contact.customer_acquisition.CustomerAcquisitionAPI.get_comp_auth_info` | 企业 | — | `GetCompAuthInfoResponse` | `POST /cgi-bin/externalcontact/customer_acquisition/get_comp_auth_info` |
| [获取获客链接列表](https://developer.work.weixin.qq.com/document/path/97297) | `external_contact.customer_acquisition.CustomerAcquisitionAPI.list_link` | 企业 | — | `ListLinkResponse` | `POST /cgi-bin/externalcontact/customer_acquisition/list_link` |
| [查询链接使用详情](https://developer.work.weixin.qq.com/document/path/97375) | `external_contact.customer_acquisition.CustomerAcquisitionAPI.statistic` | 企业 | — | `StatisticResponse` | `POST /cgi-bin/externalcontact/customer_acquisition/statistic` |
| [编辑获客链接](https://developer.work.weixin.qq.com/document/path/97297) | `external_contact.customer_acquisition.CustomerAcquisitionAPI.update_link` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/customer_acquisition/update_link` |
| [获取客户可建联成员](https://developer.work.weixin.qq.com/document/path/101146) | `external_contact.customer_acquisition_app.CustomerAcquisitionAppAPI.get_permit` | 企业 | 自建、代开发 | `GetPermitResponse` | `GET /cgi-bin/externalcontact/customer_acquisition_app/get_permit` |
| [查询剩余使用量](https://developer.work.weixin.qq.com/document/path/97375) | `external_contact.external_contact.ExternalContactAPI.customer_acquisition_quota` | 企业 | — | `CustomerAcquisitionQuotaResponse` | `GET /cgi-bin/externalcontact/customer_acquisition_quota` |
| [创建新的规则组](https://developer.work.weixin.qq.com/document/path/94883) | `external_contact.customer_strategy.CustomerStrategyAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/externalcontact/customer_strategy/create` |
| [删除规则组](https://developer.work.weixin.qq.com/document/path/94883) | `external_contact.customer_strategy.CustomerStrategyAPI.del_` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/customer_strategy/del` |
| [编辑规则组及其管理范围](https://developer.work.weixin.qq.com/document/path/94883) | `external_contact.customer_strategy.CustomerStrategyAPI.edit` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/customer_strategy/edit` |
| [获取规则组详情](https://developer.work.weixin.qq.com/document/path/94883) | `external_contact.customer_strategy.CustomerStrategyAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/externalcontact/customer_strategy/get` |
| [获取规则组管理范围](https://developer.work.weixin.qq.com/document/path/94883) | `external_contact.customer_strategy.CustomerStrategyAPI.get_range` | 企业 | — | `GetRangeResponse` | `POST /cgi-bin/externalcontact/customer_strategy/get_range` |
| [获取规则组列表](https://developer.work.weixin.qq.com/document/path/94883) | `external_contact.customer_strategy.CustomerStrategyAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/externalcontact/customer_strategy/list` |
| [删除企业已配置的「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) | `external_contact.external_contact.ExternalContactAPI.del_contact_way` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/del_contact_way` |
| [删除企业客户或班级标签](https://developer.work.weixin.qq.com/document/path/92305) | `external_contact.external_contact.ExternalContactAPI.del_corp_tag` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/del_corp_tag` |
| [删除规则配置](https://developer.work.weixin.qq.com/document/path/92289) | `external_contact.external_contact.ExternalContactAPI.del_follow_rule` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/del_follow_rule` |
| [删除敏感词规则](https://developer.work.weixin.qq.com/document/path/95097) | `external_contact.external_contact.ExternalContactAPI.del_intercept_rule` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/del_intercept_rule` |
| [批量删除家长](https://developer.work.weixin.qq.com/document/path/92310) | `external_contact.external_contact.ExternalContactAPI.del_pending_subsciber` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/del_pending_subsciber` |
| [删除指定规则组下的企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) | `external_contact.external_contact.ExternalContactAPI.del_strategy_tag` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/del_strategy_tag` |
| [删除商品图册](https://developer.work.weixin.qq.com/document/path/95096) | `external_contact.external_contact.ExternalContactAPI.delete_product_album` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/delete_product_album` |
| [编辑企业客户或班级标签](https://developer.work.weixin.qq.com/document/path/92305) | `external_contact.external_contact.ExternalContactAPI.edit_corp_tag` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/edit_corp_tag` |
| [编辑规则配置](https://developer.work.weixin.qq.com/document/path/92289) | `external_contact.external_contact.ExternalContactAPI.edit_follow_rule` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/edit_follow_rule` |
| [编辑指定规则组下的企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) | `external_contact.external_contact.ExternalContactAPI.edit_strategy_tag` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/edit_strategy_tag` |
| [编辑已关注「学校通知」的家长](https://developer.work.weixin.qq.com/document/path/92308) | `external_contact.external_contact.ExternalContactAPI.edit_subscriber` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/edit_subscriber` |
| [external_userid转换](https://developer.work.weixin.qq.com/document/path/95884) | `external_contact.external_contact.ExternalContactAPI.from_service_external_user_id` | 企业 | 代开发、第三方 | `FromServiceExternalUserIdResponse` | `POST /cgi-bin/externalcontact/from_service_external_userid` |
| [获取客户详情](https://developer.work.weixin.qq.com/document/path/92114) | `external_contact.external_contact.ExternalContactAPI.get` | 企业 | — | `GetResponse` | `GET /cgi-bin/externalcontact/get` |
| [获取企业已配置的「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) | `external_contact.external_contact.ExternalContactAPI.get_contact_way` | 企业 | — | `GetContactWayResponse` | `POST /cgi-bin/externalcontact/get_contact_way` |
| [获取企业客户或班级标签库](https://developer.work.weixin.qq.com/document/path/92305) | `external_contact.external_contact.ExternalContactAPI.get_corp_tag_list` | 企业 | — | `GetCorpTagListResponse` | `POST /cgi-bin/externalcontact/get_corp_tag_list` |
| [获取配置了客户联系功能的成员列表](https://developer.work.weixin.qq.com/document/path/92571) | `external_contact.external_contact.ExternalContactAPI.get_follow_user_list` | 企业 | — | `GetFollowUserListResponse` | `GET /cgi-bin/externalcontact/get_follow_user_list` |
| [获取群发记录列表](https://developer.work.weixin.qq.com/document/path/93338) | `external_contact.external_contact.ExternalContactAPI.get_group_msg_list_v2` | 企业 | — | `GetGroupMsgListV2Response` | `POST /cgi-bin/externalcontact/get_groupmsg_list_v2` |
| [获取企业群发成员执行结果](https://developer.work.weixin.qq.com/document/path/93338) | `external_contact.external_contact.ExternalContactAPI.get_group_msg_send_result` | 企业 | — | `GetGroupMsgSendResultResponse` | `POST /cgi-bin/externalcontact/get_groupmsg_send_result` |
| [获取群发成员发送任务列表](https://developer.work.weixin.qq.com/document/path/93338) | `external_contact.external_contact.ExternalContactAPI.get_group_msg_task` | 企业 | — | `GetGroupMsgTaskResponse` | `POST /cgi-bin/externalcontact/get_groupmsg_task` |
| [获取敏感词规则详情](https://developer.work.weixin.qq.com/document/path/95097) | `external_contact.external_contact.ExternalContactAPI.get_intercept_rule` | 企业 | — | `GetInterceptRuleResponse` | `POST /cgi-bin/externalcontact/get_intercept_rule` |
| [获取敏感词规则列表](https://developer.work.weixin.qq.com/document/path/95097) | `external_contact.external_contact.ExternalContactAPI.get_intercept_rule_list` | 企业 | — | `GetInterceptRuleListResponse` | `GET /cgi-bin/externalcontact/get_intercept_rule_list` |
| [获取客户朋友圈的互动数据](https://developer.work.weixin.qq.com/document/path/93333) | `external_contact.external_contact.ExternalContactAPI.get_moment_comments` | 企业 | — | `GetMomentCommentsResponse` | `POST /cgi-bin/externalcontact/get_moment_comments` |
| [获取客户朋友圈发表时选择的可见范围](https://developer.work.weixin.qq.com/document/path/93333) | `external_contact.external_contact.ExternalContactAPI.get_moment_customer_list` | 企业 | — | `GetMomentCustomerListResponse` | `POST /cgi-bin/externalcontact/get_moment_customer_list` |
| [获取企业全部的发表列表](https://developer.work.weixin.qq.com/document/path/93333) | `external_contact.external_contact.ExternalContactAPI.get_moment_list` | 企业 | — | `GetMomentListResponse` | `POST /cgi-bin/externalcontact/get_moment_list` |
| [获取客户朋友圈发表后的可见客户列表](https://developer.work.weixin.qq.com/document/path/93333) | `external_contact.external_contact.ExternalContactAPI.get_moment_send_result` | 企业 | — | `GetMomentSendResultResponse` | `POST /cgi-bin/externalcontact/get_moment_send_result` |
| [获取客户朋友圈企业发表的列表](https://developer.work.weixin.qq.com/document/path/93333) | `external_contact.external_contact.ExternalContactAPI.get_moment_task` | 企业 | — | `GetMomentTaskResponse` | `POST /cgi-bin/externalcontact/get_moment_task` |
| [获取任务创建结果](https://developer.work.weixin.qq.com/document/path/95094) | `external_contact.external_contact.ExternalContactAPI.get_moment_task_result` | 企业 | — | `GetMomentTaskResultResponse` | `GET /cgi-bin/externalcontact/get_moment_task_result` |
| [转换external_userid](https://developer.work.weixin.qq.com/document/path/96516) | `external_contact.external_contact.ExternalContactAPI.get_new_external_user_id` | 企业 | 自建 | `GetNewExternalUserIdResponse` | `POST /cgi-bin/externalcontact/get_new_external_userid` |
| [获取家长信息](https://developer.work.weixin.qq.com/document/path/92310) | `external_contact.external_contact.ExternalContactAPI.get_pending_subsciber` | 企业 | — | `GetPendingSubsciberResponse` | `POST /cgi-bin/externalcontact/get_pending_subsciber` |
| [获取商品图册](https://developer.work.weixin.qq.com/document/path/95096) | `external_contact.external_contact.ExternalContactAPI.get_product_album` | 企业 | — | `GetProductAlbumResponse` | `POST /cgi-bin/externalcontact/get_product_album` |
| [获取商品图册列表](https://developer.work.weixin.qq.com/document/path/95096) | `external_contact.external_contact.ExternalContactAPI.get_product_album_list` | 企业 | — | `GetProductAlbumListResponse` | `POST /cgi-bin/externalcontact/get_product_album_list` |
| [获取指定规则组下的企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) | `external_contact.external_contact.ExternalContactAPI.get_strategy_tag_list` | 企业 | — | `GetStrategyTagListResponse` | `POST /cgi-bin/externalcontact/get_strategy_tag_list` |
| [获取关注「学校通知」的模式](https://developer.work.weixin.qq.com/document/path/92318) | `external_contact.external_contact.ExternalContactAPI.get_subscribe_mode` | 企业 | — | `GetSubscribeModeResponse` | `GET /cgi-bin/externalcontact/get_subscribe_mode` |
| [获取「学校通知」二维码](https://developer.work.weixin.qq.com/document/path/92320) | `external_contact.external_contact.ExternalContactAPI.get_subscribe_qr_code` | 企业 | — | `GetSubscribeQrCodeResponse` | `GET /cgi-bin/externalcontact/get_subscribe_qr_code` |
| [获取待分配的离职成员列表](https://developer.work.weixin.qq.com/document/path/92124) | `external_contact.external_contact.ExternalContactAPI.get_unassigned_list` | 企业 | — | `GetUnassignedListResponse` | `POST /cgi-bin/externalcontact/get_unassigned_list` |
| [获取「联系客户统计」数据](https://developer.work.weixin.qq.com/document/path/92132) | `external_contact.external_contact.ExternalContactAPI.get_user_behavior_data` | 企业 | — | `GetUserBehaviorDataResponse` | `POST /cgi-bin/externalcontact/get_user_behavior_data` |
| [配置客户群进群方式](https://developer.work.weixin.qq.com/document/path/92229) | `external_contact.group_chat.GroupChatAPI.add_join_way` | 企业 | — | `AddJoinWayResponse` | `POST /cgi-bin/externalcontact/groupchat/add_join_way` |
| [删除客户群进群方式配置](https://developer.work.weixin.qq.com/document/path/92229) | `external_contact.group_chat.GroupChatAPI.del_join_way` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/groupchat/del_join_way` |
| [获取客户群详情](https://developer.work.weixin.qq.com/document/path/92122) | `external_contact.group_chat.GroupChatAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/externalcontact/groupchat/get` |
| [获取客户群进群方式配置](https://developer.work.weixin.qq.com/document/path/92229) | `external_contact.group_chat.GroupChatAPI.get_join_way` | 企业 | — | `GetJoinWayResponse` | `POST /cgi-bin/externalcontact/groupchat/get_join_way` |
| [转换客户群成员external_userid](https://developer.work.weixin.qq.com/document/path/96516) | `external_contact.group_chat.GroupChatAPI.get_new_external_user_id` | 企业 | 自建 | `GetNewExternalUserIdResponse` | `POST /cgi-bin/externalcontact/groupchat/get_new_external_userid` |
| [获取群模板列表](https://developer.work.weixin.qq.com/document/path/92229) | `external_contact.group_chat.GroupChatAPI.get_room_template_list` | 企业 | — | `GetRoomTemplateListResponse` | `POST /cgi-bin/externalcontact/groupchat/get_room_template_list` |
| [获取客户群列表](https://developer.work.weixin.qq.com/document/path/92120) | `external_contact.group_chat.GroupChatAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/externalcontact/groupchat/list` |
| [分配在职成员的客户群](https://developer.work.weixin.qq.com/document/path/95703) | `external_contact.group_chat.GroupChatAPI.on_job_transfer` | 企业 | — | `OnJobTransferResponse` | `POST /cgi-bin/externalcontact/groupchat/onjob_transfer` |
| [按群主聚合的方式](https://developer.work.weixin.qq.com/document/path/92133) | `external_contact.group_chat.GroupChatAPI.statistic` | 企业 | — | `StatisticResponse` | `POST /cgi-bin/externalcontact/groupchat/statistic` |
| [按自然日聚合的方式](https://developer.work.weixin.qq.com/document/path/92133) | `external_contact.group_chat.GroupChatAPI.statistic_group_by_day` | 企业 | — | `StatisticGroupByDayResponse` | `POST /cgi-bin/externalcontact/groupchat/statistic_group_by_day` |
| [分配离职成员的客户群](https://developer.work.weixin.qq.com/document/path/92127) | `external_contact.group_chat.GroupChatAPI.transfer` | 企业 | — | `TransferResponse` | `POST /cgi-bin/externalcontact/groupchat/transfer` |
| [更新客户群进群方式配置](https://developer.work.weixin.qq.com/document/path/92229) | `external_contact.group_chat.GroupChatAPI.update_join_way` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/groupchat/update_join_way` |
| [添加入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) | `external_contact.group_welcome_template.GroupWelcomeTemplateAPI.add` | 企业 | — | `AddResponse` | `POST /cgi-bin/externalcontact/group_welcome_template/add` |
| [删除入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) | `external_contact.group_welcome_template.GroupWelcomeTemplateAPI.del_` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/group_welcome_template/del` |
| [编辑入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) | `external_contact.group_welcome_template.GroupWelcomeTemplateAPI.edit` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/group_welcome_template/edit` |
| [获取入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) | `external_contact.group_welcome_template.GroupWelcomeTemplateAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/externalcontact/group_welcome_template/get` |
| [获取客户列表](https://developer.work.weixin.qq.com/document/path/92113) | `external_contact.external_contact.ExternalContactAPI.list` | 企业 | — | `ListResponse` | `GET /cgi-bin/externalcontact/list` |
| [获取企业已配置的「联系我」列表](https://developer.work.weixin.qq.com/document/path/92228) | `external_contact.external_contact.ExternalContactAPI.list_contact_way` | 企业 | — | `ListContactWayResponse` | `POST /cgi-bin/externalcontact/list_contact_way` |
| [获取家长可添加老师的规则配置](https://developer.work.weixin.qq.com/document/path/92289) | `external_contact.external_contact.ExternalContactAPI.list_follow_rule` | 企业 | — | `ListFollowRuleResponse` | `GET /cgi-bin/externalcontact/list_follow_rule` |
| [获取家长列表](https://developer.work.weixin.qq.com/document/path/92310) | `external_contact.external_contact.ExternalContactAPI.list_pending_subsciber` | 企业 | — | `ListPendingSubsciberResponse` | `POST /cgi-bin/externalcontact/list_pending_subsciber` |
| [获取已关注「学校通知」的家长列表](https://developer.work.weixin.qq.com/document/path/92288) | `external_contact.external_contact.ExternalContactAPI.list_subscriber` | 企业 | — | `ListSubscriberResponse` | `POST /cgi-bin/externalcontact/list_subscriber` |
| [编辑客户企业标签](https://developer.work.weixin.qq.com/document/path/92118) | `external_contact.external_contact.ExternalContactAPI.mark_tag` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/mark_tag` |
| [发送「学校通知」](https://developer.work.weixin.qq.com/document/path/91609) | `external_contact.message.MessageAPI.send` | 企业 | — | `SendResponse` | `POST /cgi-bin/externalcontact/message/send` |
| [创建新的规则组](https://developer.work.weixin.qq.com/document/path/94890) | `external_contact.moment_strategy.MomentStrategyAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/externalcontact/moment_strategy/create` |
| [删除规则组](https://developer.work.weixin.qq.com/document/path/94890) | `external_contact.moment_strategy.MomentStrategyAPI.del_` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/moment_strategy/del` |
| [编辑规则组及其管理范围](https://developer.work.weixin.qq.com/document/path/94890) | `external_contact.moment_strategy.MomentStrategyAPI.edit` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/moment_strategy/edit` |
| [获取规则组详情](https://developer.work.weixin.qq.com/document/path/94890) | `external_contact.moment_strategy.MomentStrategyAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/externalcontact/moment_strategy/get` |
| [获取规则组管理范围](https://developer.work.weixin.qq.com/document/path/94890) | `external_contact.moment_strategy.MomentStrategyAPI.get_range` | 企业 | — | `GetRangeResponse` | `POST /cgi-bin/externalcontact/moment_strategy/get_range` |
| [获取规则组列表](https://developer.work.weixin.qq.com/document/path/94890) | `external_contact.moment_strategy.MomentStrategyAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/externalcontact/moment_strategy/list` |
| [客户群opengid转换](https://developer.work.weixin.qq.com/document/path/94822) | `external_contact.external_contact.ExternalContactAPI.open_gid_to_chat_id` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/opengid_to_chatid` |
| [修改客户备注信息](https://developer.work.weixin.qq.com/document/path/92115) | `external_contact.external_contact.ExternalContactAPI.remark` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/remark` |
| [提醒成员群发](https://developer.work.weixin.qq.com/document/path/97610) | `external_contact.external_contact.ExternalContactAPI.remind_group_msg_send` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/remind_groupmsg_send` |
| [移除已关注「学校通知」的家长](https://developer.work.weixin.qq.com/document/path/92309) | `external_contact.external_contact.ExternalContactAPI.remove_subscriber` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/remove_subscriber` |
| [分配离职成员的客户](https://developer.work.weixin.qq.com/document/path/94081) | `external_contact.resigned.ResignedAPI.transfer_customer` | 企业 | — | `TransferCustomerResponse` | `POST /cgi-bin/externalcontact/resigned/transfer_customer` |
| [查询客户接替状态](https://developer.work.weixin.qq.com/document/path/94082) | `external_contact.resigned.ResignedAPI.transfer_result` | 企业 | — | `TransferResultResponse` | `POST /cgi-bin/externalcontact/resigned/transfer_result` |
| [发送新客户欢迎语](https://developer.work.weixin.qq.com/document/path/92137) | `external_contact.external_contact.ExternalContactAPI.send_welcome_msg` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/send_welcome_msg` |
| [设置关注「学校通知」的模式](https://developer.work.weixin.qq.com/document/path/92318) | `external_contact.external_contact.ExternalContactAPI.set_subscribe_mode` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/set_subscribe_mode` |
| [代开发应用external_userid转换](https://developer.work.weixin.qq.com/document/path/95195) | `external_contact.external_contact.ExternalContactAPI.to_service_external_user_id` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/to_service_external_userid` |
| [离职成员的外部联系人再分配](https://developer.work.weixin.qq.com/document/path/92304) | `external_contact.external_contact.ExternalContactAPI.transfer` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/transfer` |
| [分配在职成员的客户](https://developer.work.weixin.qq.com/document/path/92125) | `external_contact.external_contact.ExternalContactAPI.transfer_customer` | 企业 | — | `TransferCustomerResponse` | `POST /cgi-bin/externalcontact/transfer_customer` |
| [查询客户接替状态](https://developer.work.weixin.qq.com/document/path/94088) | `external_contact.external_contact.ExternalContactAPI.transfer_result` | 企业 | — | `TransferResultResponse` | `POST /cgi-bin/externalcontact/transfer_result` |
| [更新企业已配置的「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) | `external_contact.external_contact.ExternalContactAPI.update_contact_way` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/update_contact_way` |
| [修改敏感词规则](https://developer.work.weixin.qq.com/document/path/95097) | `external_contact.external_contact.ExternalContactAPI.update_intercept_rule` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/update_intercept_rule` |
| [修改家长信息](https://developer.work.weixin.qq.com/document/path/92310) | `external_contact.external_contact.ExternalContactAPI.update_pending_subsciber` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/update_pending_subsciber` |
| [编辑商品图册](https://developer.work.weixin.qq.com/document/path/95096) | `external_contact.external_contact.ExternalContactAPI.update_product_album` | 企业 | — | `StatusResponse` | `POST /cgi-bin/externalcontact/update_product_album` |

### kf

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加客服账号](https://developer.work.weixin.qq.com/document/path/94662) | `kf.account.AccountAPI.add` | 企业 | — | `AddResponse` | `POST /cgi-bin/kf/account/add` |
| [删除客服账号](https://developer.work.weixin.qq.com/document/path/94663) | `kf.account.AccountAPI.del_` | 企业 | — | `StatusResponse` | `POST /cgi-bin/kf/account/del` |
| [获取客服账号列表](https://developer.work.weixin.qq.com/document/path/94661) | `kf.account.AccountAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/kf/account/list` |
| [修改客服账号](https://developer.work.weixin.qq.com/document/path/94664) | `kf.account.AccountAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/kf/account/update` |
| [获取客服账号链接](https://developer.work.weixin.qq.com/document/path/94751) | `kf.kf.KfAPI.add_contact_way` | 企业 | — | `AddContactWayResponse` | `POST /cgi-bin/kf/add_contact_way` |
| [获取客户基础信息](https://developer.work.weixin.qq.com/document/path/95159) | `kf.customer.CustomerAPI.batch_get` | 企业 | — | `BatchGetResponse` | `POST /cgi-bin/kf/customer/batchget` |
| [为客户取消推荐](https://developer.work.weixin.qq.com/document/path/94674) | `kf.customer.CustomerAPI.cancel_upgrade_service` | 企业 | — | `StatusResponse` | `POST /cgi-bin/kf/customer/cancel_upgrade_service` |
| [获取配置的专员与客户群](https://developer.work.weixin.qq.com/document/path/94674) | `kf.customer.CustomerAPI.get_upgrade_service_config` | 企业 | — | `GetUpgradeServiceConfigResponse` | `GET /cgi-bin/kf/customer/get_upgrade_service_config` |
| [为客户升级为专员或客户群服务](https://developer.work.weixin.qq.com/document/path/94674) | `kf.customer.CustomerAPI.upgrade_service` | 企业 | — | `StatusResponse` | `POST /cgi-bin/kf/customer/upgrade_service` |
| [获取「客户数据统计」企业汇总数据](https://developer.work.weixin.qq.com/document/path/95489) | `kf.kf.KfAPI.get_corp_statistic` | 企业 | — | `GetCorpStatisticResponse` | `POST /cgi-bin/kf/get_corp_statistic` |
| [获取「客户数据统计」接待人员明细数据](https://developer.work.weixin.qq.com/document/path/95490) | `kf.kf.KfAPI.get_servicer_statistic` | 企业 | — | `GetServicerStatisticResponse` | `POST /cgi-bin/kf/get_servicer_statistic` |
| [获取客服数据统计](https://developer.work.weixin.qq.com/document/path/99367) | `kf.kf.KfAPI.get_statistic` | 企业 | — | `GetStatisticResponse` | `POST /cgi-bin/kf/get_statistic` |
| [添加分组](https://developer.work.weixin.qq.com/document/path/95971) | `kf.knowledge.KnowledgeAPI.add_group` | 企业 | — | `StatusResponse` | `POST /cgi-bin/kf/knowledge/add_group` |
| [添加问答](https://developer.work.weixin.qq.com/document/path/95972) | `kf.knowledge.KnowledgeAPI.add_intent` | 企业 | — | `AddIntentResponse` | `POST /cgi-bin/kf/knowledge/add_intent` |
| [删除分组](https://developer.work.weixin.qq.com/document/path/95971) | `kf.knowledge.KnowledgeAPI.del_group` | 企业 | — | `StatusResponse` | `POST /cgi-bin/kf/knowledge/del_group` |
| [删除问答](https://developer.work.weixin.qq.com/document/path/95972) | `kf.knowledge.KnowledgeAPI.del_intent` | 企业 | — | `StatusResponse` | `POST /cgi-bin/kf/knowledge/del_intent` |
| [获取分组列表](https://developer.work.weixin.qq.com/document/path/95971) | `kf.knowledge.KnowledgeAPI.list_group` | 企业 | — | `ListGroupResponse` | `POST /cgi-bin/kf/knowledge/list_group` |
| [获取问答列表](https://developer.work.weixin.qq.com/document/path/95972) | `kf.knowledge.KnowledgeAPI.list_intent` | 企业 | — | `ListIntentResponse` | `POST /cgi-bin/kf/knowledge/list_intent` |
| [修改分组](https://developer.work.weixin.qq.com/document/path/95971) | `kf.knowledge.KnowledgeAPI.mod_group` | 企业 | — | `StatusResponse` | `POST /cgi-bin/kf/knowledge/mod_group` |
| [修改问答](https://developer.work.weixin.qq.com/document/path/95972) | `kf.knowledge.KnowledgeAPI.mod_intent` | 企业 | — | `StatusResponse` | `POST /cgi-bin/kf/knowledge/mod_intent` |
| [撤回消息](https://developer.work.weixin.qq.com/document/path/96020) | `kf.kf.KfAPI.recall_msg` | 企业 | — | `StatusResponse` | `POST /cgi-bin/kf/recall_msg` |
| [发送消息](https://developer.work.weixin.qq.com/document/path/94744) | `kf.kf.KfAPI.send_msg` | 企业 | — | `SendMsgResponse` | `POST /cgi-bin/kf/send_msg` |
| [发送欢迎语等事件响应消息](https://developer.work.weixin.qq.com/document/path/95122) | `kf.kf.KfAPI.send_msg_on_event` | 企业 | — | `SendMsgOnEventResponse` | `POST /cgi-bin/kf/send_msg_on_event` |
| [获取会话状态](https://developer.work.weixin.qq.com/document/path/94669) | `kf.service_state.ServiceStateAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/kf/service_state/get` |
| [变更会话状态](https://developer.work.weixin.qq.com/document/path/94669) | `kf.service_state.ServiceStateAPI.trans` | 企业 | — | `TransResponse` | `POST /cgi-bin/kf/service_state/trans` |
| [添加接待人员](https://developer.work.weixin.qq.com/document/path/94646) | `kf.servicer.ServicerAPI.add` | 企业 | — | `AddResponse` | `POST /cgi-bin/kf/servicer/add` |
| [删除接待人员](https://developer.work.weixin.qq.com/document/path/94647) | `kf.servicer.ServicerAPI.del_` | 企业 | — | `DelResponse` | `POST /cgi-bin/kf/servicer/del` |
| [获取接待人员列表](https://developer.work.weixin.qq.com/document/path/94645) | `kf.servicer.ServicerAPI.list` | 企业 | — | `ListResponse` | `GET /cgi-bin/kf/servicer/list` |
| [接收消息和事件](https://developer.work.weixin.qq.com/document/path/94745) | `kf.kf.KfAPI.sync_msg` | 企业 | — | `SyncMsgResponse` | `POST /cgi-bin/kf/sync_msg` |

### chat_data

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取专区程序任务结果](https://developer.work.weixin.qq.com/document/path/99966) | `chat_data.ChatDataAPI.async_program_result` | 企业 | — | `AsyncProgramResultResponse` | `POST /cgi-bin/chatdata/async_program_result` |
| [创建专区程序调用任务](https://developer.work.weixin.qq.com/document/path/99966) | `chat_data.ChatDataAPI.async_program_task` | 企业 | — | `AsyncProgramTaskResponse` | `POST /cgi-bin/chatdata/async_program_task` |
| [获取专区调试模式状态](https://developer.work.weixin.qq.com/document/path/100113) | `chat_data.ChatDataAPI.check_debug_mode` | 企业 | — | `CheckDebugModeResponse` | `POST /cgi-bin/chatdata/check_debug_mode` |
| [关闭专区调试模式](https://developer.work.weixin.qq.com/document/path/100088) | `chat_data.ChatDataAPI.close_debug_mode` | 企业 | — | `StatusResponse` | `POST /cgi-bin/chatdata/close_debug_mode` |
| [获取会话存档授权成员列表](https://developer.work.weixin.qq.com/document/path/99962) | `chat_data.ChatDataAPI.get_auth_user_list` | 企业 | — | `GetAuthUserListResponse` | `POST /cgi-bin/chatdata/get_auth_user_list` |
| [获取数据与智能专区授权信息](https://developer.work.weixin.qq.com/document/path/100244) | `chat_data.ChatDataAPI.get_corp_auth_info` | 企业 | 自建 | `GetCorpAuthInfoResponse` | `POST /cgi-bin/chatdata/get_corp_auth_info` |
| [获取成员会话组件敏感信息隐藏配置](https://developer.work.weixin.qq.com/document/path/100139) | `chat_data.ChatDataAPI.get_hide_sensitive_info_config` | 企业 | — | `GetHideSensitiveInfoConfigResponse` | `POST /cgi-bin/chatdata/get_hide_sensitiveinfo_config` |
| [获取当前日志打印级别](https://developer.work.weixin.qq.com/document/path/100108) | `chat_data.ChatDataAPI.get_log_level` | 企业 | — | `GetLogLevelResponse` | `POST /cgi-bin/chatdata/get_log_level` |
| [开启专区调试模式](https://developer.work.weixin.qq.com/document/path/100087) | `chat_data.ChatDataAPI.open_debug_mode` | 企业 | — | `StatusResponse` | `POST /cgi-bin/chatdata/open_debug_mode` |
| [设置成员会话组件敏感信息隐藏配置](https://developer.work.weixin.qq.com/document/path/100139) | `chat_data.ChatDataAPI.set_hide_sensitive_info_config` | 企业 | — | `StatusResponse` | `POST /cgi-bin/chatdata/set_hide_sensitiveinfo_config` |
| [设置日志打印级别](https://developer.work.weixin.qq.com/document/path/100108) | `chat_data.ChatDataAPI.set_log_level` | 企业 | — | `StatusResponse` | `POST /cgi-bin/chatdata/set_log_level` |
| [设置公钥](https://developer.work.weixin.qq.com/document/path/99961) | `chat_data.ChatDataAPI.set_public_key` | 企业 | — | `StatusResponse` | `POST /cgi-bin/chatdata/set_public_key` |
| [设置专区接收回调事件](https://developer.work.weixin.qq.com/document/path/99963) | `chat_data.ChatDataAPI.set_receive_callback` | 企业 | — | `StatusResponse` | `POST /cgi-bin/chatdata/set_receive_callback` |
| [应用同步调用专区程序](https://developer.work.weixin.qq.com/document/path/99965) | `chat_data.ChatDataAPI.sync_call_program` | 企业 | — | `SyncCallProgramResponse` | `POST /cgi-bin/chatdata/sync_call_program` |
| [上传临时文件到专区](https://developer.work.weixin.qq.com/document/path/100174) | `chat_data.ChatDataAPI.upload_media` | 企业 | — | `MediaUploadResponse` | `POST /cgi-bin/chatdata/upload_media` |

### msg_audit

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [查询群聊中外部成员的会话存档同意情况](https://developer.work.weixin.qq.com/document/path/91782) | `msg_audit.msg_audit.MsgAuditAPI.check_room_agree` | 企业 | — | `CheckRoomAgreeResponse` | `POST /cgi-bin/msgaudit/check_room_agree` |
| [查询单聊中外部成员的会话存档同意情况](https://developer.work.weixin.qq.com/document/path/91782) | `msg_audit.msg_audit.MsgAuditAPI.check_single_agree` | 企业 | — | `CheckSingleAgreeResponse` | `POST /cgi-bin/msgaudit/check_single_agree` |
| [获取会话内容存档开启成员列表](https://developer.work.weixin.qq.com/document/path/91614) | `msg_audit.msg_audit.MsgAuditAPI.get_permit_user_list` | 企业 | — | `GetPermitUserListResponse` | `POST /cgi-bin/msgaudit/get_permit_user_list` |
| [获取会话内容](https://developer.work.weixin.qq.com/document/path/91774) | `msg_audit.msg_audit.MsgAuditAPI.get_robot_info` | 企业 | — | `GetRobotInfoResponse` | `GET /cgi-bin/msgaudit/get_robot_info` |
| [获取会话内容存档内部群信息](https://developer.work.weixin.qq.com/document/path/92951) | `msg_audit.group_chat.GroupChatAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/msgaudit/groupchat/get` |

## 办公与行业应用

### oa

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [提交审批申请](https://developer.work.weixin.qq.com/document/path/91853) | `oa.oa.OaAPI.apply_event` | 企业 | — | `ApplyEventResponse` | `POST /cgi-bin/oa/applyevent` |
| [复制/更新模板到企业](https://developer.work.weixin.qq.com/document/path/92630) | `oa.approval.ApprovalAPI.copy_template` | 企业 | 自建、代开发 | `CopyTemplateResponse` | `POST /cgi-bin/oa/approval/copytemplate` |
| [创建审批模板](https://developer.work.weixin.qq.com/document/path/97437) | `oa.approval.ApprovalAPI.create_template` | 企业 | 第三方 | `CreateTemplateResponse` | `POST /cgi-bin/oa/approval/create_template` |
| [更新审批模板](https://developer.work.weixin.qq.com/document/path/97438) | `oa.approval.ApprovalAPI.update_template` | 企业 | 第三方 | `StatusResponse` | `POST /cgi-bin/oa/approval/update_template` |
| [创建日历](https://developer.work.weixin.qq.com/document/path/92618) | `oa.calendar.CalendarAPI.add` | 企业 | — | `AddResponse` | `POST /cgi-bin/oa/calendar/add` |
| [删除日历](https://developer.work.weixin.qq.com/document/path/92620) | `oa.calendar.CalendarAPI.del_` | 企业 | — | `StatusResponse` | `POST /cgi-bin/oa/calendar/del` |
| [获取日历](https://developer.work.weixin.qq.com/document/path/92621) | `oa.calendar.CalendarAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/oa/calendar/get` |
| [更新日历](https://developer.work.weixin.qq.com/document/path/92619) | `oa.calendar.CalendarAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/oa/calendar/update` |
| [获取审批申请详情](https://developer.work.weixin.qq.com/document/path/91983) | `oa.oa.OaAPI.get_approval_detail` | 企业 | — | `GetApprovalDetailResponse` | `POST /cgi-bin/oa/getapprovaldetail` |
| [批量获取审批单号](https://developer.work.weixin.qq.com/document/path/91816) | `oa.oa.OaAPI.get_approval_info` | 企业 | — | `GetApprovalInfoResponse` | `POST /cgi-bin/oa/getapprovalinfo` |
| [获取审批模板详情](https://developer.work.weixin.qq.com/document/path/91982) | `oa.oa.OaAPI.get_template_detail` | 企业 | — | `GetTemplateDetailResponse` | `POST /cgi-bin/oa/gettemplatedetail` |
| [下载微盘文件](https://developer.work.weixin.qq.com/document/path/98021) | `oa.journal.JournalAPI.download_we_drive_file` | 企业 | 代开发、第三方 | `DownloadWeDriveFileResponse` | `POST /cgi-bin/oa/journal/download_wedrive_file` |
| [获取汇报记录详情](https://developer.work.weixin.qq.com/document/path/93394) | `oa.journal.JournalAPI.get_record_detail` | 企业 | 代开发、第三方 | `GetRecordDetailResponse` | `POST /cgi-bin/oa/journal/get_record_detail` |
| [批量获取汇报记录单号](https://developer.work.weixin.qq.com/document/path/93393) | `oa.journal.JournalAPI.get_record_list` | 企业 | 代开发、第三方 | `GetRecordListResponse` | `POST /cgi-bin/oa/journal/get_record_list` |
| [获取汇报统计数据](https://developer.work.weixin.qq.com/document/path/93395) | `oa.journal.JournalAPI.get_stat_list` | 企业 | 代开发、第三方 | `GetStatListResponse` | `POST /cgi-bin/oa/journal/get_stat_list` |
| [添加会议室](https://developer.work.weixin.qq.com/document/path/93619) | `oa.meeting_room.meeting_room.MeetingRoomAPI.add` | 企业 | — | `AddResponse` | `POST /cgi-bin/oa/meetingroom/add` |
| [预定会议室](https://developer.work.weixin.qq.com/document/path/93620) | `oa.meeting_room.meeting_room.MeetingRoomAPI.book` | 企业 | — | `BookResponse` | `POST /cgi-bin/oa/meetingroom/book` |
| [通过会议预定会议室](https://developer.work.weixin.qq.com/document/path/93620) | `oa.meeting_room.meeting_room.MeetingRoomAPI.book_by_meeting` | 企业 | — | `BookByMeetingResponse` | `POST /cgi-bin/oa/meetingroom/book_by_meeting` |
| [通过日程预定会议室](https://developer.work.weixin.qq.com/document/path/93620) | `oa.meeting_room.meeting_room.MeetingRoomAPI.book_by_schedule` | 企业 | — | `BookByScheduleResponse` | `POST /cgi-bin/oa/meetingroom/book_by_schedule` |
| [根据会议室预定ID查询预定详情](https://developer.work.weixin.qq.com/document/path/93620) | `oa.meeting_room.book_info.BookInfoAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/oa/meetingroom/bookinfo/get` |
| [取消预定会议室](https://developer.work.weixin.qq.com/document/path/93620) | `oa.meeting_room.meeting_room.MeetingRoomAPI.cancel_book` | 企业 | — | `StatusResponse` | `POST /cgi-bin/oa/meetingroom/cancel_book` |
| [删除会议室](https://developer.work.weixin.qq.com/document/path/93619) | `oa.meeting_room.meeting_room.MeetingRoomAPI.del_` | 企业 | — | `StatusResponse` | `POST /cgi-bin/oa/meetingroom/del` |
| [编辑会议室](https://developer.work.weixin.qq.com/document/path/93619) | `oa.meeting_room.meeting_room.MeetingRoomAPI.edit` | 企业 | — | `StatusResponse` | `POST /cgi-bin/oa/meetingroom/edit` |
| [查询会议室的预定信息](https://developer.work.weixin.qq.com/document/path/93620) | `oa.meeting_room.meeting_room.MeetingRoomAPI.get_booking_info` | 企业 | — | `GetBookingInfoResponse` | `POST /cgi-bin/oa/meetingroom/get_booking_info` |
| [查询会议室](https://developer.work.weixin.qq.com/document/path/93619) | `oa.meeting_room.meeting_room.MeetingRoomAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/oa/meetingroom/list` |
| [创建日程](https://developer.work.weixin.qq.com/document/path/92622) | `oa.schedule.ScheduleAPI.add` | 企业 | — | `AddResponse` | `POST /cgi-bin/oa/schedule/add` |
| [新增日程参与者](https://developer.work.weixin.qq.com/document/path/97721) | `oa.schedule.ScheduleAPI.add_attendees` | 企业 | — | `StatusResponse` | `POST /cgi-bin/oa/schedule/add_attendees` |
| [取消日程](https://developer.work.weixin.qq.com/document/path/92625) | `oa.schedule.ScheduleAPI.del_` | 企业 | — | `StatusResponse` | `POST /cgi-bin/oa/schedule/del` |
| [删除日程参与者](https://developer.work.weixin.qq.com/document/path/97722) | `oa.schedule.ScheduleAPI.del_attendees` | 企业 | — | `StatusResponse` | `POST /cgi-bin/oa/schedule/del_attendees` |
| [获取日程](https://developer.work.weixin.qq.com/document/path/92624) | `oa.schedule.ScheduleAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/oa/schedule/get` |
| [获取日历下的日程列表](https://developer.work.weixin.qq.com/document/path/92626) | `oa.schedule.ScheduleAPI.get_by_calendar` | 企业 | — | `GetByCalendarResponse` | `POST /cgi-bin/oa/schedule/get_by_calendar` |
| [更新日程](https://developer.work.weixin.qq.com/document/path/92623) | `oa.schedule.ScheduleAPI.update` | 企业 | — | `UpdateResponse` | `POST /cgi-bin/oa/schedule/update` |
| [获取企业假期管理配置](https://developer.work.weixin.qq.com/document/path/93375) | `oa.vacation.VacationAPI.get_corp_conf` | 企业 | — | `GetCorpConfResponse` | `GET /cgi-bin/oa/vacation/getcorpconf` |
| [获取成员假期余额](https://developer.work.weixin.qq.com/document/path/93376) | `oa.vacation.VacationAPI.get_user_vacation_quota` | 企业 | — | `GetUserVacationQuotaResponse` | `POST /cgi-bin/oa/vacation/getuservacationquota` |
| [修改成员假期余额](https://developer.work.weixin.qq.com/document/path/93377) | `oa.vacation.VacationAPI.set_one_user_quota` | 企业 | — | `StatusResponse` | `POST /cgi-bin/oa/vacation/setoneuserquota` |

### check_in

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [创建打卡规则](https://developer.work.weixin.qq.com/document/path/98041) | `check_in.CheckInAPI.add_check_in_option` | 企业 | 第三方 | `StatusResponse` | `POST /cgi-bin/checkin/add_checkin_option` |
| [添加打卡记录](https://developer.work.weixin.qq.com/document/path/99647) | `check_in.CheckInAPI.add_check_in_record` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/checkin/add_checkin_record` |
| [录入打卡人员人脸信息](https://developer.work.weixin.qq.com/document/path/93378) | `check_in.CheckInAPI.add_check_in_user_face` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/checkin/addcheckinuserface` |
| [清空打卡规则数组元素](https://developer.work.weixin.qq.com/document/path/98041) | `check_in.CheckInAPI.clear_check_in_option_array_field` | 企业 | 第三方 | `StatusResponse` | `POST /cgi-bin/checkin/clear_checkin_option_array_field` |
| [删除打卡规则](https://developer.work.weixin.qq.com/document/path/98041) | `check_in.CheckInAPI.del_check_in_option` | 企业 | 第三方 | `StatusResponse` | `POST /cgi-bin/checkin/del_checkin_option` |
| [获取打卡记录数据](https://developer.work.weixin.qq.com/document/path/90262) | `check_in.CheckInAPI.get_check_in_data` | 企业 | — | `GetCheckInDataResponse` | `POST /cgi-bin/checkin/getcheckindata` |
| [获取打卡日报数据](https://developer.work.weixin.qq.com/document/path/93374) | `check_in.CheckInAPI.get_check_in_day_data` | 企业 | — | `GetCheckInDayDataResponse` | `POST /cgi-bin/checkin/getcheckin_daydata` |
| [获取打卡月报数据](https://developer.work.weixin.qq.com/document/path/93387) | `check_in.CheckInAPI.get_check_in_month_data` | 企业 | — | `GetCheckInMonthDataResponse` | `POST /cgi-bin/checkin/getcheckin_monthdata` |
| [获取员工打卡规则](https://developer.work.weixin.qq.com/document/path/90263) | `check_in.CheckInAPI.get_check_in_option` | 企业 | — | `GetCheckInOptionResponse` | `POST /cgi-bin/checkin/getcheckinoption` |
| [获取打卡人员排班信息](https://developer.work.weixin.qq.com/document/path/93380) | `check_in.CheckInAPI.get_check_in_schedule_list` | 企业 | — | `GetCheckInScheduleListResponse` | `POST /cgi-bin/checkin/getcheckinschedulist` |
| [获取企业所有打卡规则](https://developer.work.weixin.qq.com/document/path/93384) | `check_in.CheckInAPI.get_corp_check_in_option` | 企业 | 第三方 | `GetCorpCheckInOptionResponse` | `POST /cgi-bin/checkin/getcorpcheckinoption` |
| [为打卡人员补卡](https://developer.work.weixin.qq.com/document/path/95803) | `check_in.CheckInAPI.punch_correction` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/checkin/punch_correction` |
| [为打卡人员排班](https://developer.work.weixin.qq.com/document/path/93385) | `check_in.CheckInAPI.set_check_in_schedule_list` | 企业 | — | `StatusResponse` | `POST /cgi-bin/checkin/setcheckinschedulist` |
| [修改打卡规则](https://developer.work.weixin.qq.com/document/path/98041) | `check_in.CheckInAPI.update_check_in_option` | 企业 | 第三方 | `StatusResponse` | `POST /cgi-bin/checkin/update_checkin_option` |

### hr

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取员工字段配置](https://developer.work.weixin.qq.com/document/path/99131) | `hr.HrAPI.get_fields` | 企业 | 代开发、第三方 | `StaffFieldsResponse` | `GET /cgi-bin/hr/get_fields` |
| [获取员工花名册信息](https://developer.work.weixin.qq.com/document/path/99132) | `hr.HrAPI.get_staff_info` | 企业 | 代开发、第三方 | `GetStaffInfoResponse` | `POST /cgi-bin/hr/get_staff_info` |
| [更新员工花名册信息](https://developer.work.weixin.qq.com/document/path/99133) | `hr.HrAPI.update_staff_info` | 企业 | 代开发、第三方 | `UpdateStaffInfoResponse` | `POST /cgi-bin/hr/update_staff_info` |

### school

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取可使用的家长范围](https://developer.work.weixin.qq.com/document/path/94895) | `school.agent.AgentAPI.get_allow_scope` | 企业 | — | `GetAllowScopeResponse` | `GET /cgi-bin/school/agent/get_allow_scope` |
| [创建部门](https://developer.work.weixin.qq.com/document/path/92340) | `school.department.DepartmentAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/school/department/create` |
| [删除部门](https://developer.work.weixin.qq.com/document/path/92342) | `school.department.DepartmentAPI.delete` | 企业 | — | `StatusResponse` | `GET /cgi-bin/school/department/delete` |
| [获取部门列表](https://developer.work.weixin.qq.com/document/path/92343) | `school.department.DepartmentAPI.list` | 企业 | — | `ListResponse` | `GET /cgi-bin/school/department/list` |
| [更新部门](https://developer.work.weixin.qq.com/document/path/92341) | `school.department.DepartmentAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/school/department/update` |
| [获取创建方式](https://developer.work.weixin.qq.com/document/path/92430) | `school.school.SchoolAPI.get_chat_create_mode` | 企业 | — | `GetChatCreateModeResponse` | `GET /cgi-bin/school/get_chat_create_mode` |
| [获取学生付款结果](https://developer.work.weixin.qq.com/document/path/94470) | `school.school.SchoolAPI.get_payment_result` | 企业 | — | `GetPaymentResultResponse` | `POST /cgi-bin/school/get_payment_result` |
| [获取「老师可查看班级」的模式](https://developer.work.weixin.qq.com/document/path/92652) | `school.school.SchoolAPI.get_teacher_view_mode` | 企业 | — | `GetTeacherViewModeResponse` | `GET /cgi-bin/school/get_teacher_view_mode` |
| [获取订单详情](https://developer.work.weixin.qq.com/document/path/94471) | `school.school.SchoolAPI.get_trade` | 企业 | — | `GetTradeResponse` | `POST /cgi-bin/school/get_trade` |
| [获取家校访问用户身份](https://developer.work.weixin.qq.com/document/path/95791) | `school.school.SchoolAPI.get_user_info` | 企业 | — | `GetUserInfoResponse` | `GET /cgi-bin/school/getuserinfo` |
| [获取直播详情](https://developer.work.weixin.qq.com/document/path/93740) | `school.living.LivingAPI.get_living_info` | 企业 | — | `GetLivingInfoResponse` | `GET /cgi-bin/school/living/get_living_info` |
| [获取未观看直播统计](https://developer.work.weixin.qq.com/document/path/93742) | `school.living.LivingAPI.get_unwatch_stat` | 企业 | — | `GetUnwatchStatResponse` | `POST /cgi-bin/school/living/get_unwatch_stat` |
| [获取未观看直播统计V2](https://developer.work.weixin.qq.com/document/path/95795) | `school.living.LivingAPI.get_unwatch_stat_v2` | 企业 | — | `GetUnwatchStatV2Response` | `POST /cgi-bin/school/living/get_unwatch_stat_v2` |
| [获取观看直播统计](https://developer.work.weixin.qq.com/document/path/93741) | `school.living.LivingAPI.get_watch_stat` | 企业 | — | `GetWatchStatResponse` | `POST /cgi-bin/school/living/get_watch_stat` |
| [获取观看直播统计V2](https://developer.work.weixin.qq.com/document/path/95793) | `school.living.LivingAPI.get_watch_stat_v2` | 企业 | — | `GetWatchStatV2Response` | `POST /cgi-bin/school/living/get_watch_stat_v2` |
| [设置家校通讯录自动同步模式](https://developer.work.weixin.qq.com/document/path/92345) | `school.school.SchoolAPI.set_arch_sync_mode` | 企业 | — | `StatusResponse` | `POST /cgi-bin/school/set_arch_sync_mode` |
| [设置创建方式](https://developer.work.weixin.qq.com/document/path/92430) | `school.school.SchoolAPI.set_chat_create_mode` | 企业 | — | `StatusResponse` | `POST /cgi-bin/school/set_chat_create_mode` |
| [设置家长可使用的应用](https://developer.work.weixin.qq.com/document/path/92822) | `school.school.SchoolAPI.set_parent_visible_agent` | 企业 | — | `SetParentVisibleAgentResponse` | `POST /cgi-bin/school/set_parent_visible_agent` |
| [设置「老师可查看班级」的模式](https://developer.work.weixin.qq.com/document/path/92652) | `school.school.SchoolAPI.set_teacher_view_mode` | 企业 | — | `StatusResponse` | `POST /cgi-bin/school/set_teacher_view_mode` |
| [修改自动升年级的配置](https://developer.work.weixin.qq.com/document/path/92949) | `school.school.SchoolAPI.set_upgrade_info` | 企业 | — | `SetUpgradeInfoResponse` | `POST /cgi-bin/school/set_upgrade_info` |
| [批量创建家长](https://developer.work.weixin.qq.com/document/path/92334) | `school.user.UserAPI.batch_create_parent` | 企业 | — | `BatchCreateParentResponse` | `POST /cgi-bin/school/user/batch_create_parent` |
| [批量创建学生](https://developer.work.weixin.qq.com/document/path/92328) | `school.user.UserAPI.batch_create_student` | 企业 | — | `BatchCreateStudentResponse` | `POST /cgi-bin/school/user/batch_create_student` |
| [批量删除家长](https://developer.work.weixin.qq.com/document/path/92335) | `school.user.UserAPI.batch_delete_parent` | 企业 | — | `BatchDeleteParentResponse` | `POST /cgi-bin/school/user/batch_delete_parent` |
| [批量删除学生](https://developer.work.weixin.qq.com/document/path/92329) | `school.user.UserAPI.batch_delete_student` | 企业 | — | `BatchDeleteStudentResponse` | `POST /cgi-bin/school/user/batch_delete_student` |
| [批量更新家长](https://developer.work.weixin.qq.com/document/path/92336) | `school.user.UserAPI.batch_update_parent` | 企业 | — | `BatchUpdateParentResponse` | `POST /cgi-bin/school/user/batch_update_parent` |
| [批量更新学生](https://developer.work.weixin.qq.com/document/path/92330) | `school.user.UserAPI.batch_update_student` | 企业 | — | `BatchUpdateStudentResponse` | `POST /cgi-bin/school/user/batch_update_student` |
| [创建家长](https://developer.work.weixin.qq.com/document/path/92331) | `school.user.UserAPI.create_parent` | 企业 | — | `StatusResponse` | `POST /cgi-bin/school/user/create_parent` |
| [创建学生](https://developer.work.weixin.qq.com/document/path/92325) | `school.user.UserAPI.create_student` | 企业 | — | `StatusResponse` | `POST /cgi-bin/school/user/create_student` |
| [删除家长](https://developer.work.weixin.qq.com/document/path/92332) | `school.user.UserAPI.delete_parent` | 企业 | — | `StatusResponse` | `GET /cgi-bin/school/user/delete_parent` |
| [删除学生](https://developer.work.weixin.qq.com/document/path/92326) | `school.user.UserAPI.delete_student` | 企业 | — | `StatusResponse` | `GET /cgi-bin/school/user/delete_student` |
| [读取学生或家长](https://developer.work.weixin.qq.com/document/path/92337) | `school.user.UserAPI.get` | 企业 | — | `GetResponse` | `GET /cgi-bin/school/user/get` |
| [获取企业成员健康码](https://developer.work.weixin.qq.com/document/path/96794) | `school.user.UserAPI.get_health_qr_code` | 企业 | — | `GetHealthQrCodeResponse` | `POST /cgi-bin/school/user/get_health_qrcode` |
| [获取企业成员健康信息](https://developer.work.weixin.qq.com/document/path/96793) | `school.user.UserAPI.get_teacher_customize_health_info` | 企业 | — | `GetTeacherCustomizeHealthInfoResponse` | `POST /cgi-bin/school/user/get_teacher_customize_health_info` |
| [获取部门学生详情](https://developer.work.weixin.qq.com/document/path/92338) | `school.user.UserAPI.list` | 企业 | — | `ListResponse` | `GET /cgi-bin/school/user/list` |
| [获取部门家长详情](https://developer.work.weixin.qq.com/document/path/92446) | `school.user.UserAPI.list_parent` | 企业 | — | `ListParentResponse` | `GET /cgi-bin/school/user/list_parent` |
| [更新家长](https://developer.work.weixin.qq.com/document/path/92333) | `school.user.UserAPI.update_parent` | 企业 | — | `StatusResponse` | `POST /cgi-bin/school/user/update_parent` |
| [更新学生](https://developer.work.weixin.qq.com/document/path/92327) | `school.user.UserAPI.update_student` | 企业 | — | `StatusResponse` | `POST /cgi-bin/school/user/update_student` |

### health

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取健康上报使用统计](https://developer.work.weixin.qq.com/document/path/93676) | `health.HealthAPI.get_health_report_stat` | 企业 | 代开发、第三方 | `GetHealthReportStatResponse` | `POST /cgi-bin/health/get_health_report_stat` |
| [获取用户填写答案](https://developer.work.weixin.qq.com/document/path/93679) | `health.HealthAPI.get_report_answer` | 企业 | 代开发、第三方 | `GetReportAnswerResponse` | `POST /cgi-bin/health/get_report_answer` |
| [获取健康上报任务ID列表](https://developer.work.weixin.qq.com/document/path/93677) | `health.HealthAPI.get_report_job_ids` | 企业 | 代开发、第三方 | `GetReportJobIdsResponse` | `POST /cgi-bin/health/get_report_jobids` |
| [获取健康上报任务详情](https://developer.work.weixin.qq.com/document/path/93678) | `health.HealthAPI.get_report_job_info` | 企业 | 代开发、第三方 | `GetReportJobInfoResponse` | `POST /cgi-bin/health/get_report_job_info` |

### report

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加网格](https://developer.work.weixin.qq.com/document/path/94478) | `report.grid.GridAPI.add` | 企业 | 第三方 | `AddResponse` | `POST /cgi-bin/report/grid/add` |
| [添加事件类别](https://developer.work.weixin.qq.com/document/path/94536) | `report.grid.GridAPI.add_cata` | 企业 | 第三方 | `AddCataResponse` | `POST /cgi-bin/report/grid/add_cata` |
| [删除网格](https://developer.work.weixin.qq.com/document/path/94480) | `report.grid.GridAPI.delete` | 企业 | 第三方 | `StatusResponse` | `POST /cgi-bin/report/grid/delete` |
| [删除事件类别](https://developer.work.weixin.qq.com/document/path/94538) | `report.grid.GridAPI.delete_cata` | 企业 | 第三方 | `StatusResponse` | `POST /cgi-bin/report/grid/delete_cata` |
| [获取用户负责及参与的网格列表](https://developer.work.weixin.qq.com/document/path/94482) | `report.grid.GridAPI.get_user_grid_info` | 企业 | 第三方 | `GetUserGridInfoResponse` | `POST /cgi-bin/report/grid/get_user_grid_info` |
| [获取网格列表](https://developer.work.weixin.qq.com/document/path/94481) | `report.grid.GridAPI.list` | 企业 | 代开发、第三方 | `ListResponse` | `POST /cgi-bin/report/grid/list` |
| [获取事件类别列表](https://developer.work.weixin.qq.com/document/path/94540) | `report.grid.GridAPI.list_cata` | 企业 | 第三方 | `ListCataResponse` | `POST /cgi-bin/report/grid/list_cata` |
| [编辑网格](https://developer.work.weixin.qq.com/document/path/94479) | `report.grid.GridAPI.update` | 企业 | 第三方 | `UpdateResponse` | `POST /cgi-bin/report/grid/update` |
| [修改事件类别](https://developer.work.weixin.qq.com/document/path/94537) | `report.grid.GridAPI.update_cata` | 企业 | 第三方 | `StatusResponse` | `POST /cgi-bin/report/grid/update_cata` |
| [获取上报事件分类统计](https://developer.work.weixin.qq.com/document/path/93534) | `report.patrol.PatrolAPI.category_statistic` | 企业 | 代开发、第三方 | `CategoryStatisticResponse` | `POST /cgi-bin/report/patrol/category_statistic` |
| [获取单位巡查上报数据统计](https://developer.work.weixin.qq.com/document/path/93532) | `report.patrol.PatrolAPI.get_corp_status` | 企业 | 代开发、第三方 | `GetCorpStatusResponse` | `POST /cgi-bin/report/patrol/get_corp_status` |
| [获取配置的网格及网格负责人](https://developer.work.weixin.qq.com/document/path/93531) | `report.patrol.PatrolAPI.get_grid_info` | 企业 | 代开发、第三方 | `GetGridInfoResponse` | `GET /cgi-bin/report/patrol/get_grid_info` |
| [获取巡查上报的事件详情信息](https://developer.work.weixin.qq.com/document/path/93535) | `report.patrol.PatrolAPI.get_order_info` | 企业 | 代开发、第三方 | `GetOrderInfoResponse` | `POST /cgi-bin/report/patrol/get_order_info` |
| [获取巡查上报事件列表](https://developer.work.weixin.qq.com/document/path/93536) | `report.patrol.PatrolAPI.get_order_list` | 企业 | 代开发、第三方 | `GetOrderListResponse` | `POST /cgi-bin/report/patrol/get_order_list` |
| [获取个人巡查上报数据统计](https://developer.work.weixin.qq.com/document/path/93533) | `report.patrol.PatrolAPI.get_user_status` | 企业 | 代开发、第三方 | `GetUserStatusResponse` | `POST /cgi-bin/report/patrol/get_user_status` |
| [获取上报事件分类统计](https://developer.work.weixin.qq.com/document/path/93517) | `report.resident.ResidentAPI.category_statistic` | 企业 | 代开发、第三方 | `CategoryStatisticResponse` | `POST /cgi-bin/report/resident/category_statistic` |
| [获取单位居民上报数据统计](https://developer.work.weixin.qq.com/document/path/93515) | `report.resident.ResidentAPI.get_corp_status` | 企业 | 代开发、第三方 | `GetCorpStatusResponse` | `POST /cgi-bin/report/resident/get_corp_status` |
| [获取配置的网格及网格负责人](https://developer.work.weixin.qq.com/document/path/93514) | `report.resident.ResidentAPI.get_grid_info` | 企业 | 代开发、第三方 | `GetGridInfoResponse` | `GET /cgi-bin/report/resident/get_grid_info` |
| [获取居民上报的事件详情信息](https://developer.work.weixin.qq.com/document/path/93519) | `report.resident.ResidentAPI.get_order_info` | 企业 | 代开发、第三方 | `GetOrderInfoResponse` | `POST /cgi-bin/report/resident/get_order_info` |
| [获取居民上报事件列表](https://developer.work.weixin.qq.com/document/path/93518) | `report.resident.ResidentAPI.get_order_list` | 企业 | 代开发、第三方 | `GetOrderListResponse` | `POST /cgi-bin/report/resident/get_order_list` |
| [获取个人居民上报数据统计](https://developer.work.weixin.qq.com/document/path/93516) | `report.resident.ResidentAPI.get_user_status` | 企业 | 代开发、第三方 | `GetUserStatusResponse` | `POST /cgi-bin/report/resident/get_user_status` |

### exmail

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [禁用/启用邮箱账号](https://developer.work.weixin.qq.com/document/path/95512) | `exmail.account.AccountAPI.act_email` | 企业 | — | `StatusResponse` | `POST /cgi-bin/exmail/account/act_email` |
| [发送普通邮件](https://developer.work.weixin.qq.com/document/path/97445) | `exmail.app.AppAPI.compose_send` | 企业 | — | `StatusResponse` | `POST /cgi-bin/exmail/app/compose_send` |
| [查询应用邮箱账号](https://developer.work.weixin.qq.com/document/path/97991) | `exmail.app.AppAPI.get_email_alias` | 企业 | — | `GetEmailAliasResponse` | `POST /cgi-bin/exmail/app/get_email_alias` |
| [获取收件箱邮件列表](https://developer.work.weixin.qq.com/document/path/97369) | `exmail.app.AppAPI.get_mail_list` | 企业 | — | `GetMailListResponse` | `POST /cgi-bin/exmail/app/get_mail_list` |
| [获取邮件内容](https://developer.work.weixin.qq.com/document/path/97979) | `exmail.app.AppAPI.read_mail` | 企业 | — | `ReadMailResponse` | `POST /cgi-bin/exmail/app/read_mail` |
| [更新应用邮箱账号](https://developer.work.weixin.qq.com/document/path/97373) | `exmail.app.AppAPI.update_email_alias` | 企业 | — | `StatusResponse` | `POST /cgi-bin/exmail/app/update_email_alias` |
| [创建邮件群组](https://developer.work.weixin.qq.com/document/path/95510) | `exmail.group.GroupAPI.create` | 企业 | — | `StatusResponse` | `POST /cgi-bin/exmail/group/create` |
| [删除邮件群组](https://developer.work.weixin.qq.com/document/path/97996) | `exmail.group.GroupAPI.delete` | 企业 | — | `StatusResponse` | `POST /cgi-bin/exmail/group/delete` |
| [获取邮件群组详情](https://developer.work.weixin.qq.com/document/path/97997) | `exmail.group.GroupAPI.get` | 企业 | — | `GetResponse` | `GET /cgi-bin/exmail/group/get` |
| [模糊搜索邮件群组](https://developer.work.weixin.qq.com/document/path/97998) | `exmail.group.GroupAPI.search` | 企业 | — | `SearchResponse` | `GET /cgi-bin/exmail/group/search` |
| [更新邮件群组](https://developer.work.weixin.qq.com/document/path/97995) | `exmail.group.GroupAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/exmail/group/update` |
| [获取邮件未读数](https://developer.work.weixin.qq.com/document/path/95514) | `exmail.mail.MailAPI.get_new_count` | 企业 | — | `GetNewCountResponse` | `POST /cgi-bin/exmail/mail/get_newcount` |
| [创建公共邮箱](https://developer.work.weixin.qq.com/document/path/95511) | `exmail.public_mail.PublicMailAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/exmail/publicmail/create` |
| [删除公共邮箱](https://developer.work.weixin.qq.com/document/path/98001) | `exmail.public_mail.PublicMailAPI.delete` | 企业 | — | `StatusResponse` | `POST /cgi-bin/exmail/publicmail/delete` |
| [删除客户端专用密码](https://developer.work.weixin.qq.com/document/path/100184) | `exmail.public_mail.PublicMailAPI.delete_auth_code` | 企业 | — | `StatusResponse` | `POST /cgi-bin/exmail/publicmail/delete_auth_code` |
| [获取公共邮箱详情](https://developer.work.weixin.qq.com/document/path/98002) | `exmail.public_mail.PublicMailAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/exmail/publicmail/get` |
| [获取客户端专用密码列表](https://developer.work.weixin.qq.com/document/path/100183) | `exmail.public_mail.PublicMailAPI.get_auth_code_list` | 企业 | — | `GetAuthCodeListResponse` | `POST /cgi-bin/exmail/publicmail/get_auth_code_list` |
| [模糊搜索公共邮箱](https://developer.work.weixin.qq.com/document/path/98003) | `exmail.public_mail.PublicMailAPI.search` | 企业 | — | `SearchResponse` | `GET /cgi-bin/exmail/publicmail/search` |
| [更新公共邮箱](https://developer.work.weixin.qq.com/document/path/98000) | `exmail.public_mail.PublicMailAPI.update` | 企业 | — | `UpdateResponse` | `POST /cgi-bin/exmail/publicmail/update` |
| [获取用户功能属性](https://developer.work.weixin.qq.com/document/path/95513) | `exmail.user_option.UserOptionAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/exmail/useroption/get` |
| [更改用户功能属性](https://developer.work.weixin.qq.com/document/path/98008) | `exmail.user_option.UserOptionAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/exmail/useroption/update` |
| [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99316) | `exmail.vip.VipAPI.batch_add` | 企业 | — | `BatchAddResponse` | `POST /cgi-bin/exmail/vip/batch_add` |
| [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99317) | `exmail.vip.VipAPI.batch_del` | 企业 | — | `BatchDelResponse` | `POST /cgi-bin/exmail/vip/batch_del` |
| [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99318) | `exmail.vip.VipAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/exmail/vip/list` |

### todo

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取待办详情](https://developer.work.weixin.qq.com/document/path/101524) | `todo.TodoAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/todo/get` |
| [更新待办状态](https://developer.work.weixin.qq.com/document/path/101534) | `todo.TodoAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/todo/update` |

## 文档与存储

### we_doc

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [新建文档](https://developer.work.weixin.qq.com/document/path/97460) | `we_doc.we_doc.WeDocAPI.create_doc` | 企业 | — | `CreateDocResponse` | `POST /cgi-bin/wedoc/create_doc` |
| [创建收集表](https://developer.work.weixin.qq.com/document/path/97462) | `we_doc.we_doc.WeDocAPI.create_form` | 企业 | — | `CreateFormResponse` | `POST /cgi-bin/wedoc/create_form` |
| [删除文档](https://developer.work.weixin.qq.com/document/path/97735) | `we_doc.we_doc.WeDocAPI.del_doc` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/del_doc` |
| [获取文档权限信息](https://developer.work.weixin.qq.com/document/path/97461) | `we_doc.we_doc.WeDocAPI.doc_get_auth` | 企业 | — | `DocGetAuthResponse` | `POST /cgi-bin/wedoc/doc_get_auth` |
| [分享文档](https://developer.work.weixin.qq.com/document/path/97733) | `we_doc.we_doc.WeDocAPI.doc_share` | 企业 | — | `DocShareResponse` | `POST /cgi-bin/wedoc/doc_share` |
| [编辑文档内容](https://developer.work.weixin.qq.com/document/path/97626) | `we_doc.document.DocumentAPI.batch_update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/document/batch_update` |
| [获取文档数据](https://developer.work.weixin.qq.com/document/path/101161) | `we_doc.document.DocumentAPI.get` | 企业 | — | `GetResponse` | `POST /cgi-bin/wedoc/document/get` |
| [上传文档文件](https://developer.work.weixin.qq.com/document/path/101870) | `we_doc.we_doc.WeDocAPI.file_upload` | 企业 | — | `FileUploadResponse` | `POST /cgi-bin/wedoc/file_upload` |
| [分块上传完成](https://developer.work.weixin.qq.com/document/path/101871) | `we_doc.we_doc.WeDocAPI.file_upload_finish` | 企业 | — | `FileUploadFinishResponse` | `POST /cgi-bin/wedoc/file_upload_finish` |
| [分块上传初始化](https://developer.work.weixin.qq.com/document/path/101871) | `we_doc.we_doc.WeDocAPI.file_upload_init` | 企业 | — | `FileUploadInitResponse` | `POST /cgi-bin/wedoc/file_upload_init` |
| [分块上传文件](https://developer.work.weixin.qq.com/document/path/101871) | `we_doc.we_doc.WeDocAPI.file_upload_part` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/file_upload_part` |
| [获取文档基础信息](https://developer.work.weixin.qq.com/document/path/97734) | `we_doc.we_doc.WeDocAPI.get_doc_base_info` | 企业 | — | `GetDocBaseInfoResponse` | `POST /cgi-bin/wedoc/get_doc_base_info` |
| [读取收集表答案](https://developer.work.weixin.qq.com/document/path/97819) | `we_doc.we_doc.WeDocAPI.get_form_answer` | 企业 | — | `GetFormAnswerResponse` | `POST /cgi-bin/wedoc/get_form_answer` |
| [获取收集表信息](https://developer.work.weixin.qq.com/document/path/97817) | `we_doc.we_doc.WeDocAPI.get_form_info` | 企业 | — | `GetFormInfoResponse` | `POST /cgi-bin/wedoc/get_form_info` |
| [收集表的统计信息查询](https://developer.work.weixin.qq.com/document/path/97818) | `we_doc.we_doc.WeDocAPI.get_form_statistic` | 企业 | — | `GetFormStatisticResponse` | `POST /cgi-bin/wedoc/get_form_statistic` |
| [上传文档图片](https://developer.work.weixin.qq.com/document/path/99933) | `we_doc.we_doc.WeDocAPI.image_upload` | 企业 | — | `ImageUploadResponse` | `POST /cgi-bin/wedoc/image_upload` |
| [修改文档加入规则](https://developer.work.weixin.qq.com/document/path/97778) | `we_doc.we_doc.WeDocAPI.mod_doc_join_rule` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/mod_doc_join_rule` |
| [修改文档成员与权限](https://developer.work.weixin.qq.com/document/path/97781) | `we_doc.we_doc.WeDocAPI.mod_doc_member` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/mod_doc_member` |
| [修改文档安全设置](https://developer.work.weixin.qq.com/document/path/97782) | `we_doc.we_doc.WeDocAPI.mod_doc_safty_setting` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/mod_doc_safty_setting` |
| [编辑收集表](https://developer.work.weixin.qq.com/document/path/97816) | `we_doc.we_doc.WeDocAPI.modify_form` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/modify_form` |
| [重命名文档](https://developer.work.weixin.qq.com/document/path/97736) | `we_doc.we_doc.WeDocAPI.rename_doc` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/rename_doc` |
| [添加内容块](https://developer.work.weixin.qq.com/document/path/101623) | `we_doc.smart_doc.SmartDocAPI.add_blocks` | 企业 | — | `AddBlocksResponse` | `POST /cgi-bin/wedoc/smartdoc/add_blocks` |
| [添加页面](https://developer.work.weixin.qq.com/document/path/101620) | `we_doc.smart_doc.SmartDocAPI.add_page` | 企业 | — | `AddPageResponse` | `POST /cgi-bin/wedoc/smartdoc/add_page` |
| [添加数据表](https://developer.work.weixin.qq.com/document/path/101629) | `we_doc.smart_doc.SmartDocAPI.add_smart_sheet` | 企业 | — | `AddSmartSheetResponse` | `POST /cgi-bin/wedoc/smartdoc/add_smartsheet` |
| [取消发布智能文档](https://developer.work.weixin.qq.com/document/path/101617) | `we_doc.smart_doc.SmartDocAPI.cancel_publish` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartdoc/cancel_publish` |
| [删除内容块](https://developer.work.weixin.qq.com/document/path/101625) | `we_doc.smart_doc.SmartDocAPI.delete_blocks` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartdoc/delete_blocks` |
| [删除页面](https://developer.work.weixin.qq.com/document/path/101622) | `we_doc.smart_doc.SmartDocAPI.delete_page` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartdoc/delete_page` |
| [删除数据表](https://developer.work.weixin.qq.com/document/path/101630) | `we_doc.smart_doc.SmartDocAPI.delete_smart_sheet` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartdoc/delete_smartsheet` |
| [提交导出任务](https://developer.work.weixin.qq.com/document/path/101627) | `we_doc.smart_doc.SmartDocAPI.export_task` | 企业 | — | `ExportTaskResponse` | `POST /cgi-bin/wedoc/smartdoc/export_task` |
| [获取内容块列表](https://developer.work.weixin.qq.com/document/path/101626) | `we_doc.smart_doc.SmartDocAPI.get_block_list` | 企业 | — | `GetBlockListResponse` | `POST /cgi-bin/wedoc/smartdoc/get_block_list` |
| [查询任务结果](https://developer.work.weixin.qq.com/document/path/101627) | `we_doc.smart_doc.SmartDocAPI.get_export_result` | 企业 | — | `GetExportResultResponse` | `POST /cgi-bin/wedoc/smartdoc/get_export_result` |
| [获取页面结构](https://developer.work.weixin.qq.com/document/path/101619) | `we_doc.smart_doc.SmartDocAPI.get_page_hierarchy` | 企业 | — | `GetPageHierarchyResponse` | `POST /cgi-bin/wedoc/smartdoc/get_page_hierarchy` |
| [获取数据源](https://developer.work.weixin.qq.com/document/path/101628) | `we_doc.smart_doc.SmartDocAPI.get_smart_sheet_info` | 企业 | — | `GetSmartSheetInfoResponse` | `POST /cgi-bin/wedoc/smartdoc/get_smartsheet_info` |
| [发布智能文档](https://developer.work.weixin.qq.com/document/path/101616) | `we_doc.smart_doc.SmartDocAPI.publish` | 企业 | — | `PublishResponse` | `POST /cgi-bin/wedoc/smartdoc/publish` |
| [修改发布页可查看范围](https://developer.work.weixin.qq.com/document/path/101618) | `we_doc.smart_doc.SmartDocAPI.publish_setting` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartdoc/publish_setting` |
| [更新内容块](https://developer.work.weixin.qq.com/document/path/101624) | `we_doc.smart_doc.SmartDocAPI.update_blocks` | 企业 | — | `UpdateBlocksResponse` | `POST /cgi-bin/wedoc/smartdoc/update_blocks` |
| [更新页面](https://developer.work.weixin.qq.com/document/path/101621) | `we_doc.smart_doc.SmartDocAPI.update_page` | 企业 | — | `UpdatePageResponse` | `POST /cgi-bin/wedoc/smartdoc/update_page` |
| [更新数据表](https://developer.work.weixin.qq.com/document/path/101631) | `we_doc.smart_doc.SmartDocAPI.update_smart_sheet` | 企业 | — | `UpdateSmartSheetResponse` | `POST /cgi-bin/wedoc/smartdoc/update_smartsheet` |
| [添加编组](https://developer.work.weixin.qq.com/document/path/101100) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.add_field_group` | 企业 | — | `AddFieldGroupResponse` | `POST /cgi-bin/wedoc/smartsheet/add_field_group` |
| [添加字段](https://developer.work.weixin.qq.com/document/path/99904) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.add_fields` | 企业 | — | `AddFieldsResponse` | `POST /cgi-bin/wedoc/smartsheet/add_fields` |
| [添加记录](https://developer.work.weixin.qq.com/document/path/99907) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.add_records` | 企业 | — | `AddRecordsResponse` | `POST /cgi-bin/wedoc/smartsheet/add_records` |
| [添加子表](https://developer.work.weixin.qq.com/document/path/99896) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.add_sheet` | 企业 | — | `AddSheetResponse` | `POST /cgi-bin/wedoc/smartsheet/add_sheet` |
| [添加视图](https://developer.work.weixin.qq.com/document/path/99900) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.add_view` | 企业 | — | `AddViewResponse` | `POST /cgi-bin/wedoc/smartsheet/add_view` |
| [新增智能表格指定成员额外权限](https://developer.work.weixin.qq.com/document/path/99935) | `we_doc.smart_sheet.content_priv.ContentPrivAPI.create_rule` | 企业 | — | `CreateRuleResponse` | `POST /cgi-bin/wedoc/smartsheet/content_priv/create_rule` |
| [删除智能表格指定成员额外权限](https://developer.work.weixin.qq.com/document/path/99935) | `we_doc.smart_sheet.content_priv.ContentPrivAPI.delete_rule` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartsheet/content_priv/delete_rule` |
| [查询智能表格子表权限](https://developer.work.weixin.qq.com/document/path/99935) | `we_doc.smart_sheet.content_priv.ContentPrivAPI.get_sheet_priv` | 企业 | — | `GetSheetPrivResponse` | `POST /cgi-bin/wedoc/smartsheet/content_priv/get_sheet_priv` |
| [更新智能表格指定成员额外权限](https://developer.work.weixin.qq.com/document/path/99935) | `we_doc.smart_sheet.content_priv.ContentPrivAPI.mod_rule_member` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartsheet/content_priv/mod_rule_member` |
| [更新智能表格子表权限](https://developer.work.weixin.qq.com/document/path/99935) | `we_doc.smart_sheet.content_priv.ContentPrivAPI.update_sheet_priv` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartsheet/content_priv/update_sheet_priv` |
| [删除编组](https://developer.work.weixin.qq.com/document/path/101102) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.delete_field_groups` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartsheet/delete_field_groups` |
| [删除字段](https://developer.work.weixin.qq.com/document/path/99905) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.delete_fields` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartsheet/delete_fields` |
| [删除记录](https://developer.work.weixin.qq.com/document/path/99908) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.delete_records` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartsheet/delete_records` |
| [删除子表](https://developer.work.weixin.qq.com/document/path/99899) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.delete_sheet` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartsheet/delete_sheet` |
| [删除视图](https://developer.work.weixin.qq.com/document/path/99901) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.delete_views` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartsheet/delete_views` |
| [获取编组](https://developer.work.weixin.qq.com/document/path/101103) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.get_field_groups` | 企业 | — | `GetFieldGroupsResponse` | `POST /cgi-bin/wedoc/smartsheet/get_field_groups` |
| [查询字段](https://developer.work.weixin.qq.com/document/path/101157) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.get_fields` | 企业 | — | `GetFieldsResponse` | `POST /cgi-bin/wedoc/smartsheet/get_fields` |
| [查询记录](https://developer.work.weixin.qq.com/document/path/101158) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.get_records` | 企业 | — | `GetRecordsResponse` | `POST /cgi-bin/wedoc/smartsheet/get_records` |
| [查询子表](https://developer.work.weixin.qq.com/document/path/101154) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.get_sheet` | 企业 | — | `GetSheetResponse` | `POST /cgi-bin/wedoc/smartsheet/get_sheet` |
| [查询视图](https://developer.work.weixin.qq.com/document/path/101155) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.get_views` | 企业 | — | `GetViewsResponse` | `POST /cgi-bin/wedoc/smartsheet/get_views` |
| [获取群聊会话](https://developer.work.weixin.qq.com/document/path/101028) | `we_doc.smart_sheet.group_chat.GroupChatAPI.get` | 企业 | 代开发、第三方 | `GetResponse` | `POST /cgi-bin/wedoc/smartsheet/groupchat/get` |
| [获取群聊列表](https://developer.work.weixin.qq.com/document/path/100989) | `we_doc.smart_sheet.group_chat.GroupChatAPI.list` | 企业 | 代开发、第三方 | `ListResponse` | `POST /cgi-bin/wedoc/smartsheet/groupchat/list` |
| [修改群聊会话](https://developer.work.weixin.qq.com/document/path/101029) | `we_doc.smart_sheet.group_chat.GroupChatAPI.update` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/wedoc/smartsheet/groupchat/update` |
| [更新编组](https://developer.work.weixin.qq.com/document/path/101101) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.update_field_group` | 企业 | — | `UpdateFieldGroupResponse` | `POST /cgi-bin/wedoc/smartsheet/update_field_group` |
| [更新字段](https://developer.work.weixin.qq.com/document/path/99906) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.update_fields` | 企业 | — | `UpdateFieldsResponse` | `POST /cgi-bin/wedoc/smartsheet/update_fields` |
| [更新记录](https://developer.work.weixin.qq.com/document/path/99909) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.update_records` | 企业 | — | `UpdateRecordsResponse` | `POST /cgi-bin/wedoc/smartsheet/update_records` |
| [更新子表](https://developer.work.weixin.qq.com/document/path/99898) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.update_sheet` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedoc/smartsheet/update_sheet` |
| [更新视图](https://developer.work.weixin.qq.com/document/path/99902) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.update_view` | 企业 | — | `UpdateViewResponse` | `POST /cgi-bin/wedoc/smartsheet/update_view` |
| [通过 Webhook 添加或更新智能表格记录](https://developer.work.weixin.qq.com/document/path/101240) | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.webhook` | Webhook key | — | `WebhookResponse` | `POST /cgi-bin/wedoc/smartsheet/webhook` |
| [编辑表格内容](https://developer.work.weixin.qq.com/document/path/101168) | `we_doc.spreadsheet.SpreadsheetAPI.batch_update` | 企业 | — | `BatchUpdateResponse` | `POST /cgi-bin/wedoc/spreadsheet/batch_update` |
| [获取表格行列信息](https://developer.work.weixin.qq.com/document/path/97711) | `we_doc.spreadsheet.SpreadsheetAPI.get_sheet_properties` | 企业 | — | `GetSheetPropertiesResponse` | `POST /cgi-bin/wedoc/spreadsheet/get_sheet_properties` |
| [获取表格数据](https://developer.work.weixin.qq.com/document/path/97661) | `we_doc.spreadsheet.SpreadsheetAPI.get_sheet_range_data` | 企业 | — | `GetSheetRangeDataResponse` | `POST /cgi-bin/wedoc/spreadsheet/get_sheet_range_data` |
| [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99516) | `we_doc.vip.VipAPI.batch_add` | 企业 | 代开发、第三方 | `BatchAddResponse` | `POST /cgi-bin/wedoc/vip/batch_add` |
| [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99517) | `we_doc.vip.VipAPI.batch_del` | 企业 | 代开发、第三方 | `BatchDelResponse` | `POST /cgi-bin/wedoc/vip/batch_del` |
| [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99518) | `we_doc.vip.VipAPI.list` | 企业 | 代开发、第三方 | `ListResponse` | `POST /cgi-bin/wedoc/vip/list` |

### we_drive

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [新增指定人](https://developer.work.weixin.qq.com/document/path/93039) | `we_drive.we_drive.WeDriveAPI.file_acl_add` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/file_acl_add` |
| [删除指定人](https://developer.work.weixin.qq.com/document/path/93040) | `we_drive.we_drive.WeDriveAPI.file_acl_del` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/file_acl_del` |
| [新建文件/微文档](https://developer.work.weixin.qq.com/document/path/93034) | `we_drive.we_drive.WeDriveAPI.file_create` | 企业 | — | `FileCreateResponse` | `POST /cgi-bin/wedrive/file_create` |
| [删除文件](https://developer.work.weixin.qq.com/document/path/93037) | `we_drive.we_drive.WeDriveAPI.file_delete` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/file_delete` |
| [下载文件](https://developer.work.weixin.qq.com/document/path/93033) | `we_drive.we_drive.WeDriveAPI.file_download` | 企业 | — | `FileDownloadResponse` | `POST /cgi-bin/wedrive/file_download` |
| [获取微盘文件信息](https://developer.work.weixin.qq.com/document/path/93038) | `we_drive.we_drive.WeDriveAPI.file_info` | 企业 | — | `FileInfoResponse` | `POST /cgi-bin/wedrive/file_info` |
| [获取文件列表](https://developer.work.weixin.qq.com/document/path/93031) | `we_drive.we_drive.WeDriveAPI.file_list` | 企业 | — | `FileListResponse` | `POST /cgi-bin/wedrive/file_list` |
| [移动文件](https://developer.work.weixin.qq.com/document/path/93036) | `we_drive.we_drive.WeDriveAPI.file_move` | 企业 | — | `FileMoveResponse` | `POST /cgi-bin/wedrive/file_move` |
| [重命名文件](https://developer.work.weixin.qq.com/document/path/93035) | `we_drive.we_drive.WeDriveAPI.file_rename` | 企业 | — | `FileRenameResponse` | `POST /cgi-bin/wedrive/file_rename` |
| [修改文件安全设置](https://developer.work.weixin.qq.com/document/path/97892) | `we_drive.we_drive.WeDriveAPI.file_secure_setting` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/file_secure_setting` |
| [设置微盘文件的分享权限](https://developer.work.weixin.qq.com/document/path/93041) | `we_drive.we_drive.WeDriveAPI.file_setting` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/file_setting` |
| [获取分享链接](https://developer.work.weixin.qq.com/document/path/93042) | `we_drive.we_drive.WeDriveAPI.file_share` | 企业 | — | `FileShareResponse` | `POST /cgi-bin/wedrive/file_share` |
| [上传文件](https://developer.work.weixin.qq.com/document/path/93032) | `we_drive.we_drive.WeDriveAPI.file_upload` | 企业 | — | `FileUploadResponse` | `POST /cgi-bin/wedrive/file_upload` |
| [分块上传完成](https://developer.work.weixin.qq.com/document/path/98004) | `we_drive.we_drive.WeDriveAPI.file_upload_finish` | 企业 | — | `FileUploadFinishResponse` | `POST /cgi-bin/wedrive/file_upload_finish` |
| [分块上传初始化](https://developer.work.weixin.qq.com/document/path/98004) | `we_drive.we_drive.WeDriveAPI.file_upload_init` | 企业 | — | `FileUploadInitResponse` | `POST /cgi-bin/wedrive/file_upload_init` |
| [分块上传文件](https://developer.work.weixin.qq.com/document/path/98004) | `we_drive.we_drive.WeDriveAPI.file_upload_part` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/file_upload_part` |
| [获取文件权限信息](https://developer.work.weixin.qq.com/document/path/97891) | `we_drive.we_drive.WeDriveAPI.get_file_permission` | 企业 | — | `GetFilePermissionResponse` | `POST /cgi-bin/wedrive/get_file_permission` |
| [获取盘容量信息](https://developer.work.weixin.qq.com/document/path/95856) | `we_drive.we_drive.WeDriveAPI.mng_capacity` | 企业 | — | `MngCapacityResponse` | `POST /cgi-bin/wedrive/mng_capacity` |
| [获取盘专业版信息](https://developer.work.weixin.qq.com/document/path/95856) | `we_drive.we_drive.WeDriveAPI.mng_pro_info` | 企业 | — | `MngProInfoResponse` | `POST /cgi-bin/wedrive/mng_pro_info` |
| [获取空间信息](https://developer.work.weixin.qq.com/document/path/97878) | `we_drive.we_drive.WeDriveAPI.new_space_info` | 企业 | — | `NewSpaceInfoResponse` | `POST /cgi-bin/wedrive/new_space_info` |
| [添加成员/部门](https://developer.work.weixin.qq.com/document/path/93027) | `we_drive.we_drive.WeDriveAPI.space_acl_add` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/space_acl_add` |
| [移除成员/部门](https://developer.work.weixin.qq.com/document/path/93028) | `we_drive.we_drive.WeDriveAPI.space_acl_del` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/space_acl_del` |
| [新建空间](https://developer.work.weixin.qq.com/document/path/93023) | `we_drive.we_drive.WeDriveAPI.space_create` | 企业 | — | `SpaceCreateResponse` | `POST /cgi-bin/wedrive/space_create` |
| [解散空间](https://developer.work.weixin.qq.com/document/path/93025) | `we_drive.we_drive.WeDriveAPI.space_dismiss` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/space_dismiss` |
| [获取空间信息](https://developer.work.weixin.qq.com/document/path/93026) | `we_drive.we_drive.WeDriveAPI.space_info` | 企业 | — | `SpaceInfoResponse` | `POST /cgi-bin/wedrive/space_info` |
| [重命名空间](https://developer.work.weixin.qq.com/document/path/93024) | `we_drive.we_drive.WeDriveAPI.space_rename` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/space_rename` |
| [修改微盘空间权限](https://developer.work.weixin.qq.com/document/path/93029) | `we_drive.we_drive.WeDriveAPI.space_setting` | 企业 | — | `StatusResponse` | `POST /cgi-bin/wedrive/space_setting` |
| [获取邀请链接](https://developer.work.weixin.qq.com/document/path/93030) | `we_drive.we_drive.WeDriveAPI.space_share` | 企业 | — | `SpaceShareResponse` | `POST /cgi-bin/wedrive/space_share` |
| [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99512) | `we_drive.vip.VipAPI.batch_add` | 企业 | 代开发、第三方 | `BatchAddResponse` | `POST /cgi-bin/wedrive/vip/batch_add` |
| [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99513) | `we_drive.vip.VipAPI.batch_del` | 企业 | 代开发、第三方 | `BatchDelResponse` | `POST /cgi-bin/wedrive/vip/batch_del` |
| [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99514) | `we_drive.vip.VipAPI.list` | 企业 | 代开发、第三方 | `ListResponse` | `POST /cgi-bin/wedrive/vip/list` |

### doc_data

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取文件内容存档授权信息](https://developer.work.weixin.qq.com/document/path/101488) | `doc_data.DocDataAPI.get_auth_info` | 企业 | 自建、代开发 | `GetAuthInfoResponse` | `POST /cgi-bin/docdata/get_auth_info` |
| [获取文件内容存档授权成员列表](https://developer.work.weixin.qq.com/document/path/101873) | `doc_data.DocDataAPI.get_auth_user_list` | 企业 | — | `GetAuthUserListResponse` | `POST /cgi-bin/docdata/get_auth_user_list` |

## 会议与通话

### meeting

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [添加会议高级布局](https://developer.work.weixin.qq.com/document/path/98861) | `meeting.advanced_layout.AdvancedLayoutAPI.add` | 企业 | — | `AddResponse` | `POST /cgi-bin/meeting/advanced_layout/add` |
| [设置高级布局](https://developer.work.weixin.qq.com/document/path/98869) | `meeting.advanced_layout.AdvancedLayoutAPI.apply` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/advanced_layout/apply` |
| [批量删除布局](https://developer.work.weixin.qq.com/document/path/98866) | `meeting.advanced_layout.AdvancedLayoutAPI.batch_delete` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/advanced_layout/batch_delete` |
| [获取用户布局](https://developer.work.weixin.qq.com/document/path/98865) | `meeting.advanced_layout.AdvancedLayoutAPI.get_user_layout` | 企业 | — | `GetUserLayoutResponse` | `POST /cgi-bin/meeting/advanced_layout/get_user_layout` |
| [获取会议布局列表](https://developer.work.weixin.qq.com/document/path/98862) | `meeting.advanced_layout.AdvancedLayoutAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/meeting/advanced_layout/list` |
| [修改会议高级布局](https://developer.work.weixin.qq.com/document/path/98868) | `meeting.advanced_layout.AdvancedLayoutAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/advanced_layout/update` |
| [取消预约会议](https://developer.work.weixin.qq.com/document/path/99048) | `meeting.meeting.MeetingAPI.cancel` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/cancel` |
| [获取成员设备是否入会](https://developer.work.weixin.qq.com/document/path/98165) | `meeting.meeting.MeetingAPI.check_device_in_meeting` | 企业 | 代开发、第三方 | `CheckDeviceInMeetingResponse` | `POST /cgi-bin/meeting/check_device_in_meeting` |
| [创建预约会议](https://developer.work.weixin.qq.com/document/path/99104) | `meeting.meeting.MeetingAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/meeting/create` |
| [创建用户专属参会链接](https://developer.work.weixin.qq.com/document/path/98818) | `meeting.meeting.MeetingAPI.create_customer_short_url` | 企业 | 代开发、第三方 | `CreateCustomerShortUrlResponse` | `POST /cgi-bin/meeting/create_customer_short_url` |
| [审批会议报名信息](https://developer.work.weixin.qq.com/document/path/98807) | `meeting.enroll.EnrollAPI.approve` | 企业 | 代开发、第三方 | `ApproveResponse` | `POST /cgi-bin/meeting/enroll/approve` |
| [删除会议报名信息](https://developer.work.weixin.qq.com/document/path/98817) | `meeting.enroll.EnrollAPI.delete` | 企业 | 代开发、第三方 | `DeleteResponse` | `POST /cgi-bin/meeting/enroll/delete` |
| [获取会议报名配置](https://developer.work.weixin.qq.com/document/path/98800) | `meeting.enroll.EnrollAPI.get_config` | 企业 | 代开发、第三方 | `GetConfigResponse` | `POST /cgi-bin/meeting/enroll/get_config` |
| [导入会议报名信息](https://developer.work.weixin.qq.com/document/path/98816) | `meeting.enroll.EnrollAPI.import_` | 企业 | 代开发、第三方 | `ImportResponse` | `POST /cgi-bin/meeting/enroll/import` |
| [获取会议报名信息](https://developer.work.weixin.qq.com/document/path/98810) | `meeting.enroll.EnrollAPI.list` | 企业 | 代开发、第三方 | `ListResponse` | `POST /cgi-bin/meeting/enroll/list` |
| [获取会议成员报名 ID](https://developer.work.weixin.qq.com/document/path/98794) | `meeting.enroll.EnrollAPI.query_by_tmp_open_id` | 企业 | 代开发、第三方 | `QueryByTmpOpenIdResponse` | `POST /cgi-bin/meeting/enroll/query_by_tmp_openid` |
| [修改会议报名配置](https://developer.work.weixin.qq.com/document/path/98797) | `meeting.enroll.EnrollAPI.set_config` | 企业 | 代开发、第三方 | `SetConfigResponse` | `POST /cgi-bin/meeting/enroll/set_config` |
| [获取已参会成员列表](https://developer.work.weixin.qq.com/document/path/98156) | `meeting.meeting.MeetingAPI.get_attendee_list` | 企业 | 代开发、第三方 | `GetAttendeeListResponse` | `POST /cgi-bin/meeting/get_attendee_list` |
| [获取用户专属参会链接](https://developer.work.weixin.qq.com/document/path/98819) | `meeting.meeting.MeetingAPI.get_customer_short_url` | 企业 | 代开发、第三方 | `GetCustomerShortUrlResponse` | `POST /cgi-bin/meeting/get_customer_short_url` |
| [获取会议嘉宾列表](https://developer.work.weixin.qq.com/document/path/99039) | `meeting.meeting.MeetingAPI.get_guests` | 企业 | 代开发、第三方 | `GetGuestsResponse` | `POST /cgi-bin/meeting/get_guests` |
| [获取会议详情](https://developer.work.weixin.qq.com/document/path/99049) | `meeting.meeting.MeetingAPI.get_info` | 企业 | — | `GetInfoResponse` | `POST /cgi-bin/meeting/get_info` |
| [获取会议受邀成员列表](https://developer.work.weixin.qq.com/document/path/98160) | `meeting.meeting.MeetingAPI.get_invitees` | 企业 | 代开发、第三方 | `GetInviteesResponse` | `POST /cgi-bin/meeting/get_invitees` |
| [获取会议健康度](https://developer.work.weixin.qq.com/document/path/98821) | `meeting.meeting.MeetingAPI.get_quality` | 企业 | 代开发、第三方 | `GetQualityResponse` | `POST /cgi-bin/meeting/get_quality` |
| [获取实时会中成员列表](https://developer.work.weixin.qq.com/document/path/98157) | `meeting.meeting.MeetingAPI.get_real_time_attendee_list` | 企业 | 代开发、第三方 | `GetRealTimeAttendeeListResponse` | `POST /cgi-bin/meeting/get_realtime_attendee_list` |
| [获取成员会议ID列表](https://developer.work.weixin.qq.com/document/path/99050) | `meeting.meeting.MeetingAPI.get_user_meeting_id` | 企业 | — | `GetUserMeetingIdResponse` | `POST /cgi-bin/meeting/get_user_meetingid` |
| [添加会议基础布局](https://developer.work.weixin.qq.com/document/path/98845) | `meeting.layout.LayoutAPI.add` | 企业 | — | `AddResponse` | `POST /cgi-bin/meeting/layout/add` |
| [添加会议背景](https://developer.work.weixin.qq.com/document/path/98851) | `meeting.layout.LayoutAPI.add_background` | 企业 | — | `AddBackgroundResponse` | `POST /cgi-bin/meeting/layout/add_background` |
| [批量删除会议背景](https://developer.work.weixin.qq.com/document/path/98854) | `meeting.layout.LayoutAPI.batch_delete_background` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/layout/batch_delete_background` |
| [删除会议背景](https://developer.work.weixin.qq.com/document/path/98853) | `meeting.layout.LayoutAPI.delete_background` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/layout/delete_background` |
| [获取会议背景列表](https://developer.work.weixin.qq.com/document/path/98856) | `meeting.layout.LayoutAPI.list_background` | 企业 | — | `ListBackgroundResponse` | `POST /cgi-bin/meeting/layout/list_background` |
| [获取布局模板列表](https://developer.work.weixin.qq.com/document/path/98844) | `meeting.layout.LayoutAPI.list_template` | 企业 | — | `ListTemplateResponse` | `GET /cgi-bin/meeting/layout/list_template` |
| [设置会议默认布局](https://developer.work.weixin.qq.com/document/path/98847) | `meeting.layout.LayoutAPI.set_default` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/layout/set_default` |
| [设置会议默认背景](https://developer.work.weixin.qq.com/document/path/98852) | `meeting.layout.LayoutAPI.set_default_background` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/layout/set_default_background` |
| [修改会议基础布局](https://developer.work.weixin.qq.com/document/path/98846) | `meeting.layout.LayoutAPI.update` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/layout/update` |
| [挂断 MRA 呼叫](https://developer.work.weixin.qq.com/document/path/98789) | `meeting.mra.MraAPI.hang_up` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/mra/hangup` |
| [获取 MRA 状态信息](https://developer.work.weixin.qq.com/document/path/98786) | `meeting.mra.MraAPI.query_status` | 企业 | 代开发、第三方 | `QueryStatusResponse` | `POST /cgi-bin/meeting/mra/query_status` |
| [切换 MRA 默认布局](https://developer.work.weixin.qq.com/document/path/98787) | `meeting.mra.MraAPI.set_default_layout` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/mra/set_default_layout` |
| [设置 MRA 举手或手放下](https://developer.work.weixin.qq.com/document/path/98788) | `meeting.mra.MraAPI.set_raise_hand` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/mra/set_raise_hand` |
| [批量外呼](https://developer.work.weixin.qq.com/document/path/98823) | `meeting.phone.PhoneAPI.call_out` | 企业 | 代开发、第三方 | `CallOutResponse` | `POST /cgi-bin/meeting/phone/callout` |
| [获取会议的外呼状态](https://developer.work.weixin.qq.com/document/path/98824) | `meeting.phone.PhoneAPI.get_call_out_status` | 企业 | 代开发、第三方 | `GetCallOutStatusResponse` | `POST /cgi-bin/meeting/phone/get_callout_status` |
| [获取电话入会的成员ID](https://developer.work.weixin.qq.com/document/path/98825) | `meeting.phone.PhoneAPI.get_tmp_open_id` | 企业 | 代开发、第三方 | `GetTmpOpenIdResponse` | `POST /cgi-bin/meeting/phone/get_tmp_openid` |
| [创建会议投票主题](https://developer.work.weixin.qq.com/document/path/98834) | `meeting.poll.PollAPI.create_theme` | 企业 | — | `CreateThemeResponse` | `POST /cgi-bin/meeting/poll/create_theme` |
| [删除会议投票](https://developer.work.weixin.qq.com/document/path/98839) | `meeting.poll.PollAPI.delete` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/poll/delete` |
| [结束会议投票](https://developer.work.weixin.qq.com/document/path/98841) | `meeting.poll.PollAPI.finish` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/poll/finish` |
| [获取会议投票详情](https://developer.work.weixin.qq.com/document/path/98838) | `meeting.poll.PollAPI.get_poll_detail` | 企业 | — | `GetPollDetailResponse` | `POST /cgi-bin/meeting/poll/get_poll_detail` |
| [获取会议投票列表](https://developer.work.weixin.qq.com/document/path/98836) | `meeting.poll.PollAPI.get_poll_list` | 企业 | — | `GetPollListResponse` | `POST /cgi-bin/meeting/poll/get_poll_list` |
| [获取会议投票主题信息](https://developer.work.weixin.qq.com/document/path/98837) | `meeting.poll.PollAPI.get_theme_info` | 企业 | — | `GetThemeInfoResponse` | `POST /cgi-bin/meeting/poll/get_theme_info` |
| [发起会议投票](https://developer.work.weixin.qq.com/document/path/98840) | `meeting.poll.PollAPI.start` | 企业 | — | `StartResponse` | `POST /cgi-bin/meeting/poll/start` |
| [修改会议投票主题](https://developer.work.weixin.qq.com/document/path/98835) | `meeting.poll.PollAPI.update_theme` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/poll/update_theme` |
| [关闭成员屏幕共享](https://developer.work.weixin.qq.com/document/path/98185) | `meeting.real_control.RealControlAPI.close_screen_share` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/realcontrol/close_screen_share` |
| [结束会议](https://developer.work.weixin.qq.com/document/path/98187) | `meeting.real_control.RealControlAPI.dismiss` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/realcontrol/dismiss` |
| [移出成员](https://developer.work.weixin.qq.com/document/path/98181) | `meeting.real_control.RealControlAPI.kick_out_users` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/realcontrol/kickout_users` |
| [管理等候室成员](https://developer.work.weixin.qq.com/document/path/98186) | `meeting.real_control.RealControlAPI.manage_waiting_room_users` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/realcontrol/manage_waiting_room_users` |
| [静音成员](https://developer.work.weixin.qq.com/document/path/98184) | `meeting.real_control.RealControlAPI.mute_user` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/realcontrol/mute_user` |
| [管理会中设置](https://developer.work.weixin.qq.com/document/path/98175) | `meeting.real_control.RealControlAPI.set` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/realcontrol/set` |
| [管理联席主持人](https://developer.work.weixin.qq.com/document/path/98180) | `meeting.real_control.RealControlAPI.set_co_host` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/realcontrol/set_cohost` |
| [修改成员在会中显示的昵称](https://developer.work.weixin.qq.com/document/path/98188) | `meeting.real_control.RealControlAPI.set_nicknames` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/realcontrol/set_nicknames` |
| [关闭或开启成员视频](https://developer.work.weixin.qq.com/document/path/98189) | `meeting.real_control.RealControlAPI.switch_user_video` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/realcontrol/switch_user_video` |
| [删除会议录制](https://developer.work.weixin.qq.com/document/path/98206) | `meeting.record.record.RecordAPI.delete` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/record/delete` |
| [删除单个录制文件](https://developer.work.weixin.qq.com/document/path/98207) | `meeting.record.record.RecordAPI.delete_file` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/record/delete_file` |
| [获取单个录制文件详情](https://developer.work.weixin.qq.com/document/path/98205) | `meeting.record.record.RecordAPI.get_file` | 企业 | 代开发、第三方 | `GetFileResponse` | `POST /cgi-bin/meeting/record/get_file` |
| [获取会议录制地址](https://developer.work.weixin.qq.com/document/path/98196) | `meeting.record.record.RecordAPI.get_file_list` | 企业 | 代开发、第三方 | `GetFileListResponse` | `POST /cgi-bin/meeting/record/get_file_list` |
| [获取录制文件访问统计](https://developer.work.weixin.qq.com/document/path/98209) | `meeting.record.record.RecordAPI.get_statistics` | 企业 | 代开发、第三方 | `GetStatisticsResponse` | `POST /cgi-bin/meeting/record/get_statistics` |
| [获取会议录制列表](https://developer.work.weixin.qq.com/document/path/98192) | `meeting.record.record.RecordAPI.list` | 企业 | 代开发、第三方 | `ListResponse` | `POST /cgi-bin/meeting/record/list` |
| [获取录制转写详情](https://developer.work.weixin.qq.com/document/path/98211) | `meeting.record.transcript.TranscriptAPI.get_detail` | 企业 | 代开发、第三方 | `GetDetailResponse` | `POST /cgi-bin/meeting/record/transcript/get_detail` |
| [获取录制转写段落信息](https://developer.work.weixin.qq.com/document/path/98212) | `meeting.record.transcript.TranscriptAPI.get_paragraph_list` | 企业 | 代开发、第三方 | `GetParagraphListResponse` | `POST /cgi-bin/meeting/record/transcript/get_paragraph_list` |
| [获取录制转写搜索结果](https://developer.work.weixin.qq.com/document/path/98213) | `meeting.record.transcript.TranscriptAPI.search` | 企业 | 代开发、第三方 | `SearchResponse` | `POST /cgi-bin/meeting/record/transcript/search` |
| [修改会议录制共享设置](https://developer.work.weixin.qq.com/document/path/98208) | `meeting.record.record.RecordAPI.update_sharing_config` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/record/update_sharing_config` |
| [预定Rooms会议室](https://developer.work.weixin.qq.com/document/path/98791) | `meeting.rooms.RoomsAPI.book` | 企业 | 代开发、第三方 | `BookResponse` | `POST /cgi-bin/meeting/rooms/book` |
| [呼叫Rooms会议室](https://developer.work.weixin.qq.com/document/path/98804) | `meeting.rooms.RoomsAPI.call` | 企业 | 代开发、第三方 | `CallResponse` | `POST /cgi-bin/meeting/rooms/call` |
| [取消呼叫Rooms会议室](https://developer.work.weixin.qq.com/document/path/98805) | `meeting.rooms.RoomsAPI.cancel_call` | 企业 | — | `StatusResponse` | `POST /cgi-bin/meeting/rooms/cancel_call` |
| [获取Rooms会议室配置项](https://developer.work.weixin.qq.com/document/path/98802) | `meeting.rooms.RoomsAPI.get_config` | 企业 | — | `GetConfigResponse` | `POST /cgi-bin/meeting/rooms/get_config` |
| [获取Rooms会议室详情](https://developer.work.weixin.qq.com/document/path/98793) | `meeting.rooms.RoomsAPI.get_info` | 企业 | 代开发、第三方 | `GetInfoResponse` | `POST /cgi-bin/meeting/rooms/get_info` |
| [获取Rooms会议室资源](https://developer.work.weixin.qq.com/document/path/98809) | `meeting.rooms.RoomsAPI.get_inventory` | 企业 | — | `GetInventoryResponse` | `POST /cgi-bin/meeting/rooms/get_inventory` |
| [获取Rooms会议室应答状态](https://developer.work.weixin.qq.com/document/path/98806) | `meeting.rooms.RoomsAPI.get_response_status` | 企业 | — | `GetResponseStatusResponse` | `POST /cgi-bin/meeting/rooms/get_response_status` |
| [获取Rooms会议室列表](https://developer.work.weixin.qq.com/document/path/98795) | `meeting.rooms.RoomsAPI.list` | 企业 | 代开发、第三方 | `ListResponse` | `POST /cgi-bin/meeting/rooms/list` |
| [获取控制器列表](https://developer.work.weixin.qq.com/document/path/98799) | `meeting.rooms.RoomsAPI.list_controllers` | 企业 | 代开发、第三方 | `ListControllersResponse` | `POST /cgi-bin/meeting/rooms/list_controllers` |
| [获取设备列表](https://developer.work.weixin.qq.com/document/path/98798) | `meeting.rooms.RoomsAPI.list_devices` | 企业 | 代开发、第三方 | `ListDevicesResponse` | `POST /cgi-bin/meeting/rooms/list_devices` |
| [获取Rooms会议室下的会议列表](https://developer.work.weixin.qq.com/document/path/98796) | `meeting.rooms.RoomsAPI.list_meetings` | 企业 | 代开发、第三方 | `ListMeetingsResponse` | `POST /cgi-bin/meeting/rooms/list_meetings` |
| [释放Rooms会议室](https://developer.work.weixin.qq.com/document/path/98792) | `meeting.rooms.RoomsAPI.release` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/rooms/release` |
| [更新会议嘉宾列表](https://developer.work.weixin.qq.com/document/path/99040) | `meeting.meeting.MeetingAPI.set_guests` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/set_guests` |
| [更新会议受邀成员列表](https://developer.work.weixin.qq.com/document/path/98162) | `meeting.meeting.MeetingAPI.set_invitees` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/set_invitees` |
| [获取会议发起记录](https://developer.work.weixin.qq.com/document/path/99651) | `meeting.statistics.StatisticsAPI.get_start_list` | 企业 | — | `GetStartListResponse` | `POST /cgi-bin/meeting/statistics/get_start_list` |
| [修改预约会议](https://developer.work.weixin.qq.com/document/path/99047) | `meeting.meeting.MeetingAPI.update` | 企业 | — | `UpdateResponse` | `POST /cgi-bin/meeting/update` |
| [查询分配高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99508) | `meeting.vip.VipAPI.batch_add_job_result` | 企业 | 代开发、第三方 | `BatchAddJobResultResponse` | `POST /cgi-bin/meeting/vip/batch_add_job_result` |
| [查询取消高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99509) | `meeting.vip.VipAPI.batch_del_job_result` | 企业 | 代开发、第三方 | `BatchDelJobResultResponse` | `POST /cgi-bin/meeting/vip/batch_del_job_result` |
| [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99510) | `meeting.vip.VipAPI.list` | 企业 | 代开发、第三方 | `ListResponse` | `POST /cgi-bin/meeting/vip/list` |
| [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99508) | `meeting.vip.VipAPI.submit_batch_add_job` | 企业 | 代开发、第三方 | `SubmitBatchAddJobResponse` | `POST /cgi-bin/meeting/vip/submit_batch_add_job` |
| [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99509) | `meeting.vip.VipAPI.submit_batch_del_job` | 企业 | 代开发、第三方 | `SubmitBatchDelJobResponse` | `POST /cgi-bin/meeting/vip/submit_batch_del_job` |
| [获取实时等候室成员列表](https://developer.work.weixin.qq.com/document/path/98163) | `meeting.waiting_room.WaitingRoomAPI.get_current_user_list` | 企业 | 代开发、第三方 | `GetCurrentUserListResponse` | `POST /cgi-bin/meeting/waitingroom/get_current_user_list` |
| [获取等候室成员记录](https://developer.work.weixin.qq.com/document/path/98164) | `meeting.waiting_room.WaitingRoomAPI.get_user_list` | 企业 | 代开发、第三方 | `GetUserListResponse` | `POST /cgi-bin/meeting/waitingroom/get_user_list` |
| [取消网络研讨会](https://developer.work.weixin.qq.com/document/path/98870) | `meeting.webinar.webinar.WebinarAPI.cancel` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/webinar/cancel` |
| [创建网络研讨会](https://developer.work.weixin.qq.com/document/path/98842) | `meeting.webinar.webinar.WebinarAPI.create` | 企业 | 代开发、第三方 | `CreateResponse` | `POST /cgi-bin/meeting/webinar/create` |
| [审批网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98877) | `meeting.webinar.enroll.EnrollAPI.approve` | 企业 | 代开发、第三方 | `ApproveResponse` | `POST /cgi-bin/meeting/webinar/enroll/approve` |
| [删除网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98881) | `meeting.webinar.enroll.EnrollAPI.delete` | 企业 | 代开发、第三方 | `DeleteResponse` | `POST /cgi-bin/meeting/webinar/enroll/delete` |
| [获取网络研讨会报名配置](https://developer.work.weixin.qq.com/document/path/98874) | `meeting.webinar.enroll.EnrollAPI.get_config` | 企业 | 代开发、第三方 | `GetConfigResponse` | `POST /cgi-bin/meeting/webinar/enroll/get_config` |
| [导入网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98880) | `meeting.webinar.enroll.EnrollAPI.import_` | 企业 | 代开发、第三方 | `ImportResponse` | `POST /cgi-bin/meeting/webinar/enroll/import` |
| [获取网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98876) | `meeting.webinar.enroll.EnrollAPI.list` | 企业 | 代开发、第三方 | `ListResponse` | `POST /cgi-bin/meeting/webinar/enroll/list` |
| [获取网络研讨会成员报名 ID](https://developer.work.weixin.qq.com/document/path/98873) | `meeting.webinar.enroll.EnrollAPI.query_by_tmp_open_id` | 企业 | 代开发、第三方 | `QueryByTmpOpenIdResponse` | `POST /cgi-bin/meeting/webinar/enroll/query_by_tmp_openid` |
| [修改网络研讨会报名配置](https://developer.work.weixin.qq.com/document/path/98875) | `meeting.webinar.enroll.EnrollAPI.set_config` | 企业 | 代开发、第三方 | `SetConfigResponse` | `POST /cgi-bin/meeting/webinar/enroll/set_config` |
| [获取网络研讨会详情](https://developer.work.weixin.qq.com/document/path/98860) | `meeting.webinar.webinar.WebinarAPI.get` | 企业 | 代开发、第三方 | `GetResponse` | `POST /cgi-bin/meeting/webinar/get` |
| [获取网络研讨会嘉宾列表](https://developer.work.weixin.qq.com/document/path/98871) | `meeting.webinar.webinar.WebinarAPI.list_guest` | 企业 | 代开发、第三方 | `ListGuestResponse` | `POST /cgi-bin/meeting/webinar/list_guest` |
| [修改网络研讨会](https://developer.work.weixin.qq.com/document/path/98843) | `meeting.webinar.webinar.WebinarAPI.update` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/webinar/update` |
| [更新网络研讨会嘉宾列表](https://developer.work.weixin.qq.com/document/path/98872) | `meeting.webinar.webinar.WebinarAPI.update_guest_list` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/webinar/update_guest_list` |
| [管理网络研讨会暖场配置](https://developer.work.weixin.qq.com/document/path/98882) | `meeting.webinar.webinar.WebinarAPI.update_warm_up` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/meeting/webinar/update_warm_up` |

### living

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [取消预约直播](https://developer.work.weixin.qq.com/document/path/93638) | `living.LivingAPI.cancel` | 企业 | — | `StatusResponse` | `POST /cgi-bin/living/cancel` |
| [创建预约直播](https://developer.work.weixin.qq.com/document/path/93637) | `living.LivingAPI.create` | 企业 | — | `CreateResponse` | `POST /cgi-bin/living/create` |
| [删除直播回放](https://developer.work.weixin.qq.com/document/path/93743) | `living.LivingAPI.delete_replay_data` | 企业 | — | `StatusResponse` | `POST /cgi-bin/living/delete_replay_data` |
| [获取在微信中观看直播及回放的凭证](https://developer.work.weixin.qq.com/document/path/93641) | `living.LivingAPI.get_living_code` | 企业 | — | `GetLivingCodeResponse` | `POST /cgi-bin/living/get_living_code` |
| [获取直播详情](https://developer.work.weixin.qq.com/document/path/93635) | `living.LivingAPI.get_living_info` | 企业 | — | `GetLivingInfoResponse` | `GET /cgi-bin/living/get_living_info` |
| [获取跳转小程序商城的直播观众信息](https://developer.work.weixin.qq.com/document/path/94442) | `living.LivingAPI.get_living_share_info` | 企业 | — | `GetLivingShareInfoResponse` | `POST /cgi-bin/living/get_living_share_info` |
| [获取老师直播ID列表](https://developer.work.weixin.qq.com/document/path/93739) | `living.LivingAPI.get_user_all_living_id` | 企业 | — | `GetUserAllLivingIdResponse` | `POST /cgi-bin/living/get_user_all_livingid` |
| [获取成员直播ID列表](https://developer.work.weixin.qq.com/document/path/92735) | `living.LivingAPI.get_user_living_id` | 企业 | — | `GetUserLivingIdResponse` | `POST /cgi-bin/living/get_user_livingid` |
| [获取直播观看明细](https://developer.work.weixin.qq.com/document/path/93636) | `living.LivingAPI.get_watch_stat` | 企业 | — | `GetWatchStatResponse` | `POST /cgi-bin/living/get_watch_stat` |
| [修改预约直播](https://developer.work.weixin.qq.com/document/path/93640) | `living.LivingAPI.modify` | 企业 | — | `StatusResponse` | `POST /cgi-bin/living/modify` |

### dial

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取公费电话拨打记录](https://developer.work.weixin.qq.com/document/path/93662) | `dial.DialAPI.get_dial_record` | 企业 | 代开发、第三方 | `GetDialRecordResponse` | `POST /cgi-bin/dial/get_dial_record` |

### pstn_cc

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [发起语音电话](https://developer.work.weixin.qq.com/document/path/91627) | `pstn_cc.PstnCcAPI.call` | 企业 | 代开发、第三方 | `CallResponse` | `POST /cgi-bin/pstncc/call` |
| [获取接听状态](https://developer.work.weixin.qq.com/document/path/91628) | `pstn_cc.PstnCcAPI.get_states` | 企业 | 代开发、第三方 | `GetStatesResponse` | `POST /cgi-bin/pstncc/getstates` |

## 服务与收款

### advanced_api

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [取消订单](https://developer.work.weixin.qq.com/document/path/100298) | `advanced_api.AdvancedApiAPI.cancel_order` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/advanced_api/cancel_order` |
| [为企业下单购买高级接口](https://developer.work.weixin.qq.com/document/path/100297) | `advanced_api.AdvancedApiAPI.create_order` | 服务商 | — | `CreateOrderResponse` | `POST /cgi-bin/advanced_api/create_order` |
| [获取企业已购信息](https://developer.work.weixin.qq.com/document/path/100302) | `advanced_api.AdvancedApiAPI.get_corp_buy_info` | 服务商 | — | `GetCorpBuyInfoResponse` | `POST /cgi-bin/advanced_api/get_corp_buy_info` |
| [获取订单详情](https://developer.work.weixin.qq.com/document/path/100301) | `advanced_api.AdvancedApiAPI.get_order` | 服务商 | — | `GetOrderResponse` | `POST /cgi-bin/advanced_api/get_order` |
| [获取订单列表](https://developer.work.weixin.qq.com/document/path/100300) | `advanced_api.AdvancedApiAPI.list_order` | 服务商 | — | `ListOrderResponse` | `POST /cgi-bin/advanced_api/list_order` |
| [使用余额支付订单](https://developer.work.weixin.qq.com/document/path/100299) | `advanced_api.AdvancedApiAPI.submit_pay` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/advanced_api/submit_pay` |

### advanced_feature

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [批量获取申请单ID](https://developer.work.weixin.qq.com/document/path/99883) | `advanced_feature.AdvancedFeatureAPI.get_apply_id_list` | 企业 | 代开发、第三方 | `GetApplyIdListResponse` | `POST /cgi-bin/advanced_feature/get_apply_id_list` |
| [获取申请单详细信息](https://developer.work.weixin.qq.com/document/path/99885) | `advanced_feature.AdvancedFeatureAPI.get_approval_info` | 企业 | 代开发、第三方 | `GetApprovalInfoResponse` | `POST /cgi-bin/advanced_feature/get_approval_info` |
| [设置审批单审批信息](https://developer.work.weixin.qq.com/document/path/99880) | `advanced_feature.AdvancedFeatureAPI.set_approval_detail` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/advanced_feature/set_approval_detail` |

### card

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [查询电子发票](https://developer.work.weixin.qq.com/document/path/90284) | `card.invoice.reimburse.ReimburseAPI.get_invoice_info` | 企业 | — | `GetInvoiceInfoResponse` | `POST /cgi-bin/card/invoice/reimburse/getinvoiceinfo` |
| [批量查询电子发票](https://developer.work.weixin.qq.com/document/path/90287) | `card.invoice.reimburse.ReimburseAPI.get_invoice_info_batch` | 企业 | — | `GetInvoiceInfoBatchResponse` | `POST /cgi-bin/card/invoice/reimburse/getinvoiceinfobatch` |
| [更新发票状态](https://developer.work.weixin.qq.com/document/path/90285) | `card.invoice.reimburse.ReimburseAPI.update_invoice_status` | 企业 | — | `StatusResponse` | `POST /cgi-bin/card/invoice/reimburse/updateinvoicestatus` |
| [批量更新发票状态](https://developer.work.weixin.qq.com/document/path/90286) | `card.invoice.reimburse.ReimburseAPI.update_status_batch` | 企业 | — | `StatusResponse` | `POST /cgi-bin/card/invoice/reimburse/updatestatusbatch` |

### license

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [激活账号](https://developer.work.weixin.qq.com/document/path/95553) | `license.LicenseAPI.active_account` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/license/active_account` |
| [指定账号类型激活](https://developer.work.weixin.qq.com/document/path/95553) | `license.LicenseAPI.active_account_by_type` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/license/active_account_by_type` |
| [批量激活账号](https://developer.work.weixin.qq.com/document/path/95553) | `license.LicenseAPI.batch_active_account` | 服务商 | — | `BatchActiveAccountResponse` | `POST /cgi-bin/license/batch_active_account` |
| [批量获取激活码详情](https://developer.work.weixin.qq.com/document/path/95552) | `license.LicenseAPI.batch_get_active_info_by_code` | 服务商 | — | `BatchGetActiveInfoByCodeResponse` | `POST /cgi-bin/license/batch_get_active_info_by_code` |
| [分配激活码给下游/下级企业](https://developer.work.weixin.qq.com/document/path/96059) | `license.LicenseAPI.batch_share_active_code` | 服务商 | — | `BatchShareActiveCodeResponse` | `POST /cgi-bin/license/batch_share_active_code` |
| [账号继承](https://developer.work.weixin.qq.com/document/path/95673) | `license.LicenseAPI.batch_transfer_license` | 服务商 | — | `BatchTransferLicenseResponse` | `POST /cgi-bin/license/batch_transfer_license` |
| [取消订单](https://developer.work.weixin.qq.com/document/path/96106) | `license.LicenseAPI.cancel_order` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/license/cancel_order` |
| [下单购买账号](https://developer.work.weixin.qq.com/document/path/95644) | `license.LicenseAPI.create_new_order` | 服务商 | — | `CreateNewOrderResponse` | `POST /cgi-bin/license/create_new_order` |
| [创建多企业新购任务](https://developer.work.weixin.qq.com/document/path/98892) | `license.LicenseAPI.create_new_order_job` | 服务商 | — | `CreateNewOrderJobResponse` | `POST /cgi-bin/license/create_new_order_job` |
| [创建续期任务](https://developer.work.weixin.qq.com/document/path/95646) | `license.LicenseAPI.create_renew_order_job` | 服务商 | — | `CreateRenewOrderJobResponse` | `POST /cgi-bin/license/create_renew_order_job` |
| [获取激活码详情](https://developer.work.weixin.qq.com/document/path/95552) | `license.LicenseAPI.get_active_info_by_code` | 服务商 | — | `GetActiveInfoByCodeResponse` | `POST /cgi-bin/license/get_active_info_by_code` |
| [获取成员的激活详情](https://developer.work.weixin.qq.com/document/path/95555) | `license.LicenseAPI.get_active_info_by_user` | 服务商 | — | `GetActiveInfoByUserResponse` | `POST /cgi-bin/license/get_active_info_by_user` |
| [获取应用的接口许可状态](https://developer.work.weixin.qq.com/document/path/95844) | `license.LicenseAPI.get_app_license_info` | 服务商 | — | `GetAppLicenseInfoResponse` | `POST /cgi-bin/license/get_app_license_info` |
| [查询企业的许可自动激活状态](https://developer.work.weixin.qq.com/document/path/95874) | `license.LicenseAPI.get_auto_active_status` | 服务商 | — | `GetAutoActiveStatusResponse` | `POST /cgi-bin/license/get_auto_active_status` |
| [获取订单详情](https://developer.work.weixin.qq.com/document/path/95648) | `license.LicenseAPI.get_order` | 服务商 | — | `GetOrderResponse` | `POST /cgi-bin/license/get_order` |
| [获取多企业订单详情](https://developer.work.weixin.qq.com/document/path/98893) | `license.LicenseAPI.get_union_order` | 服务商 | — | `GetUnionOrderResponse` | `POST /cgi-bin/license/get_union_order` |
| [获取企业的账号列表](https://developer.work.weixin.qq.com/document/path/95544) | `license.LicenseAPI.list_actived_account` | 服务商 | — | `ListActivedAccountResponse` | `POST /cgi-bin/license/list_actived_account` |
| [获取订单列表](https://developer.work.weixin.qq.com/document/path/95647) | `license.LicenseAPI.list_order` | 服务商 | — | `ListOrderResponse` | `POST /cgi-bin/license/list_order` |
| [获取订单中的账号列表](https://developer.work.weixin.qq.com/document/path/95649) | `license.LicenseAPI.list_order_account` | 服务商 | — | `ListOrderAccountResponse` | `POST /cgi-bin/license/list_order_account` |
| [获取多企业新购订单提交结果](https://developer.work.weixin.qq.com/document/path/98892) | `license.LicenseAPI.new_order_job_result` | 服务商 | — | `NewOrderJobResultResponse` | `POST /cgi-bin/license/new_order_job_result` |
| [获取订单支付结果](https://developer.work.weixin.qq.com/document/path/99415) | `license.LicenseAPI.pay_job_result` | 服务商 | — | `PayJobResultResponse` | `POST /cgi-bin/license/pay_job_result` |
| [设置企业的许可自动激活状态](https://developer.work.weixin.qq.com/document/path/95873) | `license.LicenseAPI.set_auto_active_status` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/license/set_auto_active_status` |
| [提交多企业新购订单](https://developer.work.weixin.qq.com/document/path/98892) | `license.LicenseAPI.submit_new_order_job` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/license/submit_new_order_job` |
| [提交续期订单](https://developer.work.weixin.qq.com/document/path/95646) | `license.LicenseAPI.submit_order_job` | 服务商 | — | `SubmitOrderJobResponse` | `POST /cgi-bin/license/submit_order_job` |
| [提交余额支付订单任务](https://developer.work.weixin.qq.com/document/path/99415) | `license.LicenseAPI.submit_pay_job` | 服务商 | — | `SubmitPayJobResponse` | `POST /cgi-bin/license/submit_pay_job` |
| [民生优惠条件查询](https://developer.work.weixin.qq.com/document/path/96515) | `license.LicenseAPI.support_policy_query` | 服务商 | — | `SupportPolicyQueryResponse` | `POST /cgi-bin/license/support_policy_query` |

### external_pay

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取对外收款记录](https://developer.work.weixin.qq.com/document/path/93667) | `external_pay.ExternalPayAPI.get_bill_list` | 企业 | — | `GetBillListResponse` | `POST /cgi-bin/externalpay/get_bill_list` |
| [获取资金流水](https://developer.work.weixin.qq.com/document/path/98100) | `external_pay.ExternalPayAPI.get_fund_flow` | 企业 | 代开发、第三方 | `GetFundFlowResponse` | `POST /cgi-bin/externalpay/get_fund_flow` |
| [查询商户号详情](https://developer.work.weixin.qq.com/document/path/93666) | `external_pay.ExternalPayAPI.get_merchant` | 企业 | 代开发、第三方 | `GetMerchantResponse` | `POST /cgi-bin/externalpay/getmerchant` |
| [获取收款项目的商户单号](https://developer.work.weixin.qq.com/document/path/95944) | `external_pay.ExternalPayAPI.get_payment_info` | 企业 | — | `GetPaymentInfoResponse` | `POST /cgi-bin/externalpay/get_payment_info` |
| [设置商户号使用范围](https://developer.work.weixin.qq.com/document/path/93666) | `external_pay.ExternalPayAPI.set_mch_use_scope` | 企业 | 代开发、第三方 | `StatusResponse` | `POST /cgi-bin/externalpay/set_mch_use_scope` |

### mini_app_pay

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [提交创建对外收款账户的申请单](https://developer.work.weixin.qq.com/document/path/98973) | `mini_app_pay.MiniAppPayAPI.apply_mch` | 企业 | 代开发、第三方 | `ApplyMchResponse` | `POST /cgi-bin/miniapppay/apply_mch` |
| [关闭订单](https://developer.work.weixin.qq.com/document/path/97324) | `mini_app_pay.MiniAppPayAPI.close_order` | 企业 | — | `StatusResponse` | `POST /cgi-bin/miniapppay/close_order` |
| [小程序下单](https://developer.work.weixin.qq.com/document/path/97322) | `mini_app_pay.MiniAppPayAPI.create_order` | 企业 | — | `CreateOrderResponse` | `POST /cgi-bin/miniapppay/create_order` |
| [查询申请单状态](https://developer.work.weixin.qq.com/document/path/98974) | `mini_app_pay.MiniAppPayAPI.get_applyment_status` | 企业 | 代开发、第三方 | `GetApplymentStatusResponse` | `POST /cgi-bin/miniapppay/get_applyment_status` |
| [交易账单申请](https://developer.work.weixin.qq.com/document/path/98115) | `mini_app_pay.MiniAppPayAPI.get_bill` | 企业 | — | `GetBillResponse` | `POST /cgi-bin/miniapppay/get_bill` |
| [查询订单](https://developer.work.weixin.qq.com/document/path/97323) | `mini_app_pay.MiniAppPayAPI.get_order` | 企业 | — | `GetOrderResponse` | `POST /cgi-bin/miniapppay/get_order` |
| [查询退款](https://developer.work.weixin.qq.com/document/path/97352) | `mini_app_pay.MiniAppPayAPI.get_refund_detail` | 企业 | — | `GetRefundDetailResponse` | `POST /cgi-bin/miniapppay/get_refund_detail` |
| [获取支付签名](https://developer.work.weixin.qq.com/document/path/98130) | `mini_app_pay.MiniAppPayAPI.get_sign` | 企业 | — | `GetSignResponse` | `POST /cgi-bin/miniapppay/get_sign` |
| [申请退款](https://developer.work.weixin.qq.com/document/path/97333) | `mini_app_pay.MiniAppPayAPI.refund` | 企业 | — | `RefundResponse` | `POST /cgi-bin/miniapppay/refund` |
| [提交图片](https://developer.work.weixin.qq.com/document/path/98972) | `mini_app_pay.MiniAppPayAPI.upload_image` | 企业 | 代开发、第三方 | `UploadImageResponse` | `POST /cgi-bin/miniapppay/upload_image` |

### pay_tool

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [取消收款订单](https://developer.work.weixin.qq.com/document/path/98046) | `pay_tool.PayToolAPI.close_order` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/paytool/close_order` |
| [获取发票列表](https://developer.work.weixin.qq.com/document/path/99436) | `pay_tool.PayToolAPI.get_invoice_list` | 服务商 | — | `GetInvoiceListResponse` | `POST /cgi-bin/paytool/get_invoice_list` |
| [获取收款订单详情](https://developer.work.weixin.qq.com/document/path/98054) | `pay_tool.PayToolAPI.get_order_detail` | 服务商 | — | `GetOrderDetailResponse` | `POST /cgi-bin/paytool/get_order_detail` |
| [获取收款订单列表](https://developer.work.weixin.qq.com/document/path/98053) | `pay_tool.PayToolAPI.get_order_list` | 服务商 | — | `GetOrderListResponse` | `POST /cgi-bin/paytool/get_order_list` |
| [标记开票状态](https://developer.work.weixin.qq.com/document/path/99437) | `pay_tool.PayToolAPI.mark_invoice_status` | 服务商 | — | `StatusResponse` | `POST /cgi-bin/paytool/mark_invoice_status` |
| [创建收款订单](https://developer.work.weixin.qq.com/document/path/98045) | `pay_tool.PayToolAPI.open_order` | 服务商 | — | `OpenOrderResponse` | `POST /cgi-bin/paytool/open_order` |

## 设备与安全

### device_data

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [写入门禁通行规则](https://developer.work.weixin.qq.com/document/path/96031) | `device_data.DeviceDataAPI.add_access_control_rule` | 企业 | — | `AddAccessControlRuleResponse` | `POST /cgi-bin/devicedata/add_accesscontrol_rule` |
| [删除门禁通行规则](https://developer.work.weixin.qq.com/document/path/96227) | `device_data.DeviceDataAPI.del_access_control_rule` | 企业 | — | `StatusResponse` | `POST /cgi-bin/devicedata/del_accesscontrol_rule` |
| [获取门禁通行原始数据](https://developer.work.weixin.qq.com/document/path/96029) | `device_data.DeviceDataAPI.get_access_control_data` | 企业 | — | `GetAccessControlDataResponse` | `POST /cgi-bin/devicedata/get_accesscontrol_data` |
| [读取门禁通行规则](https://developer.work.weixin.qq.com/document/path/96030) | `device_data.DeviceDataAPI.get_access_control_rule` | 企业 | — | `GetAccessControlRuleResponse` | `POST /cgi-bin/devicedata/get_accesscontrol_rule` |
| [获取硬件授权结果](https://developer.work.weixin.qq.com/document/path/96097) | `device_data.DeviceDataAPI.get_auth_info` | 企业 | — | `GetAuthInfoResponse` | `POST /cgi-bin/devicedata/get_auth_info` |
| [获取考勤打卡原始数据](https://developer.work.weixin.qq.com/document/path/96027) | `device_data.DeviceDataAPI.get_check_in_data` | 企业 | — | `GetCheckInDataResponse` | `POST /cgi-bin/devicedata/get_checkin_data` |
| [获取温度检测原始数据](https://developer.work.weixin.qq.com/document/path/96028) | `device_data.DeviceDataAPI.get_temperature_data` | 企业 | — | `GetTemperatureDataResponse` | `POST /cgi-bin/devicedata/get_temperature_data` |
| [修改门禁通行规则](https://developer.work.weixin.qq.com/document/path/96221) | `device_data.DeviceDataAPI.mod_access_control_rule` | 企业 | — | `ModAccessControlRuleResponse` | `POST /cgi-bin/devicedata/mod_accesscontrol_rule` |

### hardware

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取设备自定义参数](https://developer.work.weixin.qq.com/document/path/92739) | `hardware.HardwareAPI.get_device_feature` | 服务商 | — | `GetDeviceFeatureResponse` | `POST /cgi-bin/hardware/get_device_feature` |
| [获取设备打卡数据](https://developer.work.weixin.qq.com/document/path/94126) | `hardware.HardwareAPI.get_hardware_check_in_data` | 企业 | 代开发 | `GetHardwareCheckInDataResponse` | `POST /cgi-bin/hardware/get_hardware_checkin_data` |

### security

| 接口（官方文档） | 方法路径 | 凭据 | 受限身份 | 返回类型 | HTTP 请求 |
| --- | --- | --- | --- | --- | --- |
| [获取管理端操作日志](https://developer.work.weixin.qq.com/document/path/100179) | `security.admin_oper_log.AdminOperLogAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/security/admin_oper_log/list` |
| [查询成员的文件操作记录](https://developer.work.weixin.qq.com/document/path/98079) | `security.security.SecurityAPI.get_file_oper_record` | 企业 | 代开发、第三方 | `GetFileOperRecordResponse` | `POST /cgi-bin/security/get_file_oper_record` |
| [查询成员的截屏及录屏操作记录](https://developer.work.weixin.qq.com/document/path/100128) | `security.security.SecurityAPI.get_screen_oper_record` | 企业 | 代开发、第三方 | `GetScreenOperRecordResponse` | `POST /cgi-bin/security/get_screen_oper_record` |
| [获取企业微信域名IP信息](https://developer.work.weixin.qq.com/document/path/100079) | `security.security.SecurityAPI.get_server_domain_ip` | 企业 | — | `GetServerDomainIpResponse` | `GET /cgi-bin/security/get_server_domain_ip` |
| [获取成员操作记录](https://developer.work.weixin.qq.com/document/path/100178) | `security.member_oper_log.MemberOperLogAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/security/member_oper_log/list` |
| [确认为可信设备](https://developer.work.weixin.qq.com/document/path/98920) | `security.trust_device.TrustDeviceAPI.approve` | 企业 | — | `ApproveResponse` | `POST /cgi-bin/security/trustdevice/approve` |
| [删除设备信息](https://developer.work.weixin.qq.com/document/path/98920) | `security.trust_device.TrustDeviceAPI.delete` | 企业 | — | `StatusResponse` | `POST /cgi-bin/security/trustdevice/delete` |
| [获取成员使用设备](https://developer.work.weixin.qq.com/document/path/98920) | `security.trust_device.TrustDeviceAPI.get_by_user` | 企业 | — | `GetByUserResponse` | `POST /cgi-bin/security/trustdevice/get_by_user` |
| [导入可信企业设备](https://developer.work.weixin.qq.com/document/path/98920) | `security.trust_device.TrustDeviceAPI.import_` | 企业 | — | `ImportResponse` | `POST /cgi-bin/security/trustdevice/import` |
| [获取设备信息](https://developer.work.weixin.qq.com/document/path/98920) | `security.trust_device.TrustDeviceAPI.list` | 企业 | — | `ListResponse` | `POST /cgi-bin/security/trustdevice/list` |
| [驳回可信设备申请](https://developer.work.weixin.qq.com/document/path/98920) | `security.trust_device.TrustDeviceAPI.reject` | 企业 | — | `RejectResponse` | `POST /cgi-bin/security/trustdevice/reject` |
| [查询分配高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99503) | `security.vip.VipAPI.batch_add_job_result` | 企业 | 代开发、第三方 | `BatchAddJobResultResponse` | `POST /cgi-bin/security/vip/batch_add_job_result` |
| [查询取消高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99505) | `security.vip.VipAPI.batch_del_job_result` | 企业 | 代开发、第三方 | `BatchDelJobResultResponse` | `POST /cgi-bin/security/vip/batch_del_job_result` |
| [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99506) | `security.vip.VipAPI.list` | 企业 | 代开发、第三方 | `ListResponse` | `POST /cgi-bin/security/vip/list` |
| [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99503) | `security.vip.VipAPI.submit_batch_add_job` | 企业 | 代开发、第三方 | `SubmitBatchAddJobResponse` | `POST /cgi-bin/security/vip/submit_batch_add_job` |
| [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99505) | `security.vip.VipAPI.submit_batch_del_job` | 企业 | 代开发、第三方 | `SubmitBatchDelJobResponse` | `POST /cgi-bin/security/vip/submit_batch_del_job` |

## 接收回调

### callback

以下 226 个接收分支按协议标识列出，包含同一事件的不同子类型和文档中出现的不同拼写。回调不计入出站接口数。

从 `wecom_py.callback.models` 导入接收模型，使用 `callback.on(模型类)` 注册处理函数。应用消息按 `MsgType`、事件按 `Event`、套件指令按 `InfoType` 区分，末尾的子类型对应 `ChangeType`。未识别的应用事件使用 `UnknownEvent`。

企业与套件回调采用 XML，硬件仅接收 JSON 型号票据。套件指令成功时返回 `success`，应用数据无回复时返回空正文。票据由 SDK 内置处理。型号票据的固定成功状态码和正文尚待核实，默认返回 HTTP 200 和空正文，可用 `model_ack` 指定正文。

| 分支 | 接收模型 | 适用身份 | 允许的被动回复 | 官方文档 |
| --- | --- | --- | --- | --- |
| `event.LOCATION` | `LocationReportEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.active_restored` | `ActiveRestoredEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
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
| `event.change_school_contact.create_deparmtment` | `ChangeSchoolContactCreateDeparmtmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.create_department` | `ChangeSchoolContactCreateDepartmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.create_parent` | `ChangeSchoolContactCreateParentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.create_student` | `ChangeSchoolContactCreateStudentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.delete_deparmtment` | `ChangeSchoolContactDeleteDeparmtmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.delete_department` | `ChangeSchoolContactDeleteDepartmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.delete_parent` | `ChangeSchoolContactDeleteParentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.delete_student` | `ChangeSchoolContactDeleteStudentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.subscribe` | `ChangeSchoolContactSubscribeEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.unsubscribe` | `ChangeSchoolContactUnsubscribeEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.update_deparmtment` | `ChangeSchoolContactUpdateDeparmtmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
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
| `message.image` | `ImageMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.link` | `LinkMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.location` | `LocationMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.text` | `TextMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.video` | `VideoMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.voice` | `VoiceMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `suite.approve_special_auth` | `SuiteApproveSpecialAuthEvent` | 代开发、第三方 | — | [98959](https://developer.work.weixin.qq.com/document/path/98959)、[98962](https://developer.work.weixin.qq.com/document/path/98962) |
| `suite.batch_job_result` | `SuiteBatchJobResultEvent` | 第三方 | — | [94956](https://developer.work.weixin.qq.com/document/path/94956) |
| `suite.cancel_auth` | `SuiteCancelAuthEvent` | 代开发、第三方 | — | [100964](https://developer.work.weixin.qq.com/document/path/100964)、[100965](https://developer.work.weixin.qq.com/document/path/100965)、[97086](https://developer.work.weixin.qq.com/document/path/97086)、[99680](https://developer.work.weixin.qq.com/document/path/99680) |
| `suite.cancel_order` | `SuiteCancelOrderEvent` | 代开发、第三方 | — | [99353](https://developer.work.weixin.qq.com/document/path/99353)、[99392](https://developer.work.weixin.qq.com/document/path/99392) |
| `suite.cancel_special_auth` | `SuiteCancelSpecialAuthEvent` | 代开发、第三方 | — | [98959](https://developer.work.weixin.qq.com/document/path/98959)、[98962](https://developer.work.weixin.qq.com/document/path/98962) |
| `suite.change_auth` | `SuiteChangeAuthEvent` | 代开发、第三方 | — | [100964](https://developer.work.weixin.qq.com/document/path/100964)、[100965](https://developer.work.weixin.qq.com/document/path/100965)、[97086](https://developer.work.weixin.qq.com/document/path/97086)、[99680](https://developer.work.weixin.qq.com/document/path/99680)、[99487](https://developer.work.weixin.qq.com/document/path/99487)、[99401](https://developer.work.weixin.qq.com/document/path/99401) |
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
| `suite.chat_archive_audit_approved_single` | `SuiteChatArchiveAuditApprovedSingleEvent` | 代开发、第三方 | — | [99532](https://developer.work.weixin.qq.com/document/path/99532)、[99681](https://developer.work.weixin.qq.com/document/path/99681) |
| `suite.chat_archive_export_finished` | `SuiteChatArchiveExportFinishedEvent` | 代开发、第三方 | — | [99620](https://developer.work.weixin.qq.com/document/path/99620)、[99679](https://developer.work.weixin.qq.com/document/path/99679) |
| `suite.conversation_new_message` | `SuiteConversationNewMessageEvent` | 代开发、第三方 | — | [97085](https://developer.work.weixin.qq.com/document/path/97085)、[99682](https://developer.work.weixin.qq.com/document/path/99682) |
| `suite.corp_arch_auth` | `SuiteCorpArchAuthEvent` | 第三方 | — | [97378](https://developer.work.weixin.qq.com/document/path/97378) |
| `suite.create_auth` | `SuiteCreateAuthEvent` | 代开发、第三方 | — | [100964](https://developer.work.weixin.qq.com/document/path/100964)、[100965](https://developer.work.weixin.qq.com/document/path/100965)、[97086](https://developer.work.weixin.qq.com/document/path/97086)、[99680](https://developer.work.weixin.qq.com/document/path/99680)、[99401](https://developer.work.weixin.qq.com/document/path/99401) |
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
| `suite.hit_keyword` | `SuiteHitKeywordEvent` | 代开发、第三方 | — | [97244](https://developer.work.weixin.qq.com/document/path/97244)、[99683](https://developer.work.weixin.qq.com/document/path/99683) |
| `suite.open_order` | `SuiteOpenOrderEvent` | 代开发、第三方 | — | [91929](https://developer.work.weixin.qq.com/document/path/91929)、[99387](https://developer.work.weixin.qq.com/document/path/99387) |
| `suite.pay_for_app_success` | `SuitePayForAppSuccessEvent` | 代开发、第三方 | — | [91931](https://developer.work.weixin.qq.com/document/path/91931)、[99389](https://developer.work.weixin.qq.com/document/path/99389) |
| `suite.refund` | `SuiteRefundEvent` | 代开发、第三方 | — | [91932](https://developer.work.weixin.qq.com/document/path/91932)、[99390](https://developer.work.weixin.qq.com/document/path/99390) |
| `suite.reset_permanent_code` | `SuiteResetPermanentCodeEvent` | 代开发、第三方 | — | [94758](https://developer.work.weixin.qq.com/document/path/94758)、[97175](https://developer.work.weixin.qq.com/document/path/97175) |
| `suite.share_agent_change` | `SuiteShareAgentChangeEvent` | 第三方 | — | [93373](https://developer.work.weixin.qq.com/document/path/93373) |
| `suite.share_chain_change` | `SuiteShareChainChangeEvent` | 第三方 | — | [93373](https://developer.work.weixin.qq.com/document/path/93373) |
| `suite.suite_ticket` | `SuiteTicket` | 代开发、第三方 | — | [90628](https://developer.work.weixin.qq.com/document/path/90628)、[97173](https://developer.work.weixin.qq.com/document/path/97173) |
| `model.model_ticket` | `ModelTicket` | 型号 | — | [96053](https://developer.work.weixin.qq.com/document/path/96053)、[96062](https://developer.work.weixin.qq.com/document/path/96062) |

#### 被动回复

从 `wecom_py.callback.replies` 导入回复类。整卡更新使用 `UpdateTemplateCardReply(template_card=卡片对象)`，按钮更新仅限按钮交互、投票选择和多项选择型卡片。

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
