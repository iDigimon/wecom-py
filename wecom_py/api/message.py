"""企业微信 message 接口."""

from typing import Literal, Optional, overload

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.responses import response_parser
from ..models.message import (
    DeliveryOptions,
    RecallBody,
    SendBody,
    SendFields,
    SendResponse,
    UpdateTemplateCardBody,
    UpdateTemplateCardResponse,
    _check_message,
)
from ..models.message_content import MiniProgramNotice
from ..models.query import MessageDebugParams
from . import WorkAPI


class MessageAPI(WorkAPI):
    """企业微信 message 资源."""

    def recall(self, **fields: Unpack[RecallBody]) -> StatusResponse:
        """接口英文名：recall.

        该接口用于撤回应用消息。

        https://developer.work.weixin.qq.com/document/path/94867

        Args:
            **fields: RecallBody 定义的关键字参数。
                msg_id: 必填。消息ID。从应用发送消息接口处获得，协议字段 msgid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            ValidationError: 缺少必填参数或字段值不符合请求模型。
            ValueError: 协议别名冲突或凭据不符合接口要求。
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "POST",
            "/cgi-bin/message/recall",
            json=self._checked_body(RecallBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @overload
    def send(
        self, *, debug: Optional[Literal[0, 1]] = None, **fields: Unpack[SendBody]
    ) -> SendResponse: ...

    @overload
    def send(
        self,
        *,
        debug: Optional[Literal[0, 1]] = None,
        msg_type: Literal["miniprogram_notice"],
        mini_program_notice: MiniProgramNotice,
        **fields: Unpack[DeliveryOptions],
    ) -> SendResponse: ...

    def send(
        self, *, debug: Optional[Literal[0, 1]] = None, **fields: Unpack[SendFields]
    ) -> SendResponse:
        """接口英文名：send.

        该接口用于向指定成员、部门或标签发送应用消息。

        须提供消息类型、对应内容，并至少提供 to_user、to_party、to_tag 中的一项。仅小程序通知可省略应用 ID，且不支持全员发送。

        https://developer.work.weixin.qq.com/document/path/90236

        Args:
            debug: 传 1 开启调试以获取额外错误信息，传 0 关闭，默认省略。
            **fields: SendFields 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                msg_type: 必填。消息类型，例如 "text"、"image"，须同时提供对应内容，协议字段 msgtype。
                to_user: 未指定部门和标签时必填。用 | 分隔最多 1000 个 UserID，"@all" 发给全员，协议字段 touser。
                to_party: 未指定成员和标签时必填。用 | 分隔最多 100 个部门 ID。全员消息忽略此项，协议字段 toparty。
                to_tag: 未指定成员和部门时必填。用 | 分隔最多 100 个标签 ID。全员消息忽略此项，协议字段 totag。
                safe: 0 允许分享，1 限制分享并显示水印，默认 0。
                enable_id_trans: 是否转译 ID，0 关闭，1 开启，默认 0。
                enable_duplicate_check: 是否检查重复消息，0 关闭，1 开启，默认 0。
                duplicate_check_interval: 开启重复检查后的时间间隔，单位为秒，默认 1800，最大 14400。
                text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
                image: msg_type 为 "image" 时必填。图片素材，例如 {"media_id": "IMAGE_ID"}。
                voice: msg_type 为 "voice" 时必填。语音素材。须含 media_id。
                video: msg_type 为 "video" 时必填。视频素材及说明。须含 media_id。
                file: msg_type 为 "file" 时必填。文件素材。须含 media_id。
                text_card: msg_type 为 "textcard" 时必填。文本卡片。须含 title、description、url。
                news: msg_type 为 "news" 时必填。图文列表。须含 articles。
                mp_news: msg_type 为 "mpnews" 时必填。含正文和缩略图的图文列表。须含 articles。
                markdown: msg_type 为 "markdown" 时必填。例如 {"content": "**通知**"}。
                mini_program_notice: msg_type 为 "miniprogram_notice" 时必填。须含 appid、title。
                interactive_task_card: msg_type 为 "interactive_taskcard" 时必填。任务卡片。
                    须含 title、description、task_id、btn。
                template_card: msg_type 为 "template_card" 时必填。
                    交互型须提供 main_title.title 和 task_id。按钮交互型须有 1 至 6 个按钮。
                    投票型和多项选择型须有 submit_button，并分别提供 checkbox 或 select_list。须含 card_type。
                agent_id: 发送消息的应用 ID，协议字段 agentid。仅小程序通知可省略。

        Returns:
            发送结果，包含可用于撤回的 msg_id 和无效接收对象等信息。

        Raises:
            ValidationError: 缺少应用 ID、接收对象、消息类型或对应内容，或字段类型不符。
            ValueError: 协议别名冲突或凭据不符合接口要求。
            WorkAPIError: 企业微信拒绝本次操作。
        """
        kind = fields.get("msg_type", fields.get("msgtype"))
        payload = self._checked_body(
            SendFields if kind == "miniprogram_notice" else SendBody,
            fields,
            content_key="msg_type",
            any_of=("to_user", "to_party", "to_tag"),
            check=_check_message,
        )
        return self._request(
            "POST",
            "/cgi-bin/message/send",
            params=MessageDebugParams(debug=debug).to_payload(),
            json=payload,
            result_processor=response_parser(SendResponse),
        )

    def update_template_card(
        self, **fields: Unpack[UpdateTemplateCardBody]
    ) -> UpdateTemplateCardResponse:
        """接口英文名：update_template_card.

        该接口用于更新模版卡片消息。

        button 和 template_card 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/94888

        Args:
            **fields: UpdateTemplateCardBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                response_code: 必填。用于更新卡片的响应码，从发送结果或回调中获取，72 小时内有效且只能使用一次。
                user_ids: 企业的成员ID列表（最多支持1000个），协议字段 userids。
                party_ids: 企业的部门ID列表（最多支持100个），协议字段 partyids。
                tag_ids: 企业的标签ID列表（最多支持100个），协议字段 tagids。
                at_all: 更新整个任务接收人员，协议字段 atall。
                button: 只更新按钮时提供，例如 {"replace_name": "已处理"}。
                template_card: 更新卡片时提供，和 button 至少传一项。须含 card_type。
                enable_id_trans: 表示是否开启id转译，0表示否，1表示是，默认0。

        Returns:
            UpdateTemplateCardResponse 对象，保留微信返回的业务字段。

        Raises:
            ValidationError: 缺少必填参数或字段值不符合请求模型。
            ValueError: 协议别名冲突或凭据不符合接口要求。
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "POST",
            "/cgi-bin/message/update_template_card",
            json=self._checked_body(
                UpdateTemplateCardBody, fields, any_of=("button", "template_card")
            ),
            result_processor=response_parser(UpdateTemplateCardResponse),
        )
