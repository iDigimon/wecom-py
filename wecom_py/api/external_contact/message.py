"""企业微信 external_contact.message 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.external_contact.message import (
    SendBody,
    SendResponse,
)
from .. import WorkAPI


class MessageAPI(WorkAPI):
    """企业微信 external_contact.message 资源."""

    def send(self, **fields: Unpack[SendBody]) -> SendResponse:
        """接口英文名：send.

        该接口用于发送「学校通知」。

        须提供应用 ID、消息类型和对应内容。

        https://developer.work.weixin.qq.com/document/path/91609

        Args:
            **fields: SendBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                msg_type: 必填。消息类型，须与消息内容字段相匹配，协议字段 msgtype。
                recv_scope: 指定发送对象，0表示发送给家长，1表示发送给学生，2表示发送给家长和学生，默认为0。
                to_parent_user_id: 家长 ID 列表，最多 1000 个。
                    recv_scope 为 1 时忽略，协议字段 to_parent_userid。
                to_student_user_id: 学生 ID 列表，最多 1000 个。
                    按 recv_scope 通知学生、家长或双方，协议字段 to_student_userid。
                to_party: 班级 ID 列表，最多 100 个。按 recv_scope 通知班内学生、家长或双方。
                to_all: 1表示字段生效，0表示字段无效。
                    recv_scope为0表示发送给学校的所有家长，recv_scope为1表示发送给学校的所有学生，
                    recv_scope为2表示发送给学校的所有学生和家长，默认为0，协议字段 toall。
                text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
                image: msg_type 为 "image" 时必填。图片素材。须含 media_id。
                voice: msg_type 为 "voice" 时必填。语音素材。须含 media_id。
                video: msg_type 为 "video" 时必填。视频素材及说明。须含 media_id。
                file: msg_type 为 "file" 时必填。文件素材。须含 media_id。
                news: msg_type 为 "news" 时必填。图文列表。须含 articles。
                mp_news: msg_type 为 "mpnews" 时必填。图文素材，协议字段 mpnews。须含 articles。
                mini_program: msg_type 为 "miniprogram" 时必填。小程序卡片，协议字段 miniprogram。
                    可传 appid、title、thumb_media_id 等。
                enable_id_trans: 表示是否开启id转译，0表示否，1表示是，默认0。
                enable_duplicate_check: 表示是否开启重复消息检查，0表示否，1表示是，默认0。
                duplicate_check_interval: 表示是否重复消息检查的时间间隔，默认1800s，最大不超过4小时。

        Returns:
            SendResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/message/send",
            json=self._checked_body(SendBody, fields, content_key="msg_type"),
            result_processor=response_parser(SendResponse),
        )
