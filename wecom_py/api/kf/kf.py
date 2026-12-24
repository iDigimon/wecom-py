"""企业微信 kf.kf 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.kf.kf import (
    AddContactWayBody,
    AddContactWayResponse,
    GetCorpStatisticBody,
    GetCorpStatisticResponse,
    GetServicerStatisticBody,
    GetServicerStatisticResponse,
    GetStatisticBody,
    GetStatisticResponse,
    RecallMsgBody,
    SendMsgBody,
    SendMsgOnEventBody,
    SendMsgOnEventResponse,
    SendMsgResponse,
    SyncMsgBody,
    SyncMsgResponse,
)
from .. import WorkAPI


class KfAPI(WorkAPI):
    """企业微信 kf.kf 资源."""

    def add_contact_way(
        self, **fields: Unpack[AddContactWayBody]
    ) -> AddContactWayResponse:
        """接口英文名：add_contact_way.

        该接口用于获取客服账号链接。

        https://developer.work.weixin.qq.com/document/path/94751

        Args:
            **fields: AddContactWayBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                scene: 场景值，字符串类型，由开发者自定义。不多于32字节字符串取值范围(正则表达式)：[0-9a-zA-Z_-]*。

        Returns:
            AddContactWayResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/add_contact_way",
            json=self._checked_body(AddContactWayBody, fields),
            result_processor=response_parser(AddContactWayResponse),
        )

    def get_corp_statistic(
        self, **fields: Unpack[GetCorpStatisticBody]
    ) -> GetCorpStatisticResponse:
        """接口英文名：get_corp_statistic.

        该接口用于获取「客户数据统计」企业汇总数据。

        https://developer.work.weixin.qq.com/document/path/95489

        Args:
            **fields: GetCorpStatisticBody 定义的关键字参数。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                start_time: 必填。起始日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                end_time: 必填。结束日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。

        Returns:
            GetCorpStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/get_corp_statistic",
            json=self._checked_body(GetCorpStatisticBody, fields),
            result_processor=response_parser(GetCorpStatisticResponse),
        )

    def get_servicer_statistic(
        self, **fields: Unpack[GetServicerStatisticBody]
    ) -> GetServicerStatisticResponse:
        """接口英文名：get_servicer_statistic.

        该接口用于获取「客户数据统计」接待人员明细数据。

        https://developer.work.weixin.qq.com/document/path/95490

        Args:
            **fields: GetServicerStatisticBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                start_time: 必填。起始日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                end_time: 必填。结束日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                servicer_user_id: 接待人员的userid。
                    第三方应用为密文userid，即open_userid，协议字段 servicer_userid。

        Returns:
            GetServicerStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/get_servicer_statistic",
            json=self._checked_body(GetServicerStatisticBody, fields),
            result_processor=response_parser(GetServicerStatisticResponse),
        )

    def get_statistic(self, **fields: Unpack[GetStatisticBody]) -> GetStatisticResponse:
        """接口英文名：get_statistic.

        该接口用于获取客服数据统计。

        https://developer.work.weixin.qq.com/document/path/99367

        Args:
            **fields: GetStatisticBody 定义的关键字参数。
                start_time: 必填。起始日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。
                end_time: 必填。结束日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天。

        Returns:
            GetStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/get_statistic",
            json=self._checked_body(GetStatisticBody, fields),
            result_processor=response_parser(GetStatisticResponse),
        )

    def recall_msg(self, **fields: Unpack[RecallMsgBody]) -> StatusResponse:
        """接口英文名：recall_msg.

        该接口用于撤回消息。

        https://developer.work.weixin.qq.com/document/path/96020

        Args:
            **fields: RecallMsgBody 定义的关键字参数。
                msg_id: 必填。需要撤回的消息msgid，协议字段 msgid。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/recall_msg",
            json=self._checked_body(RecallMsgBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def send_msg(self, **fields: Unpack[SendMsgBody]) -> SendMsgResponse:
        """接口英文名：send_msg.

        该接口用于发送消息。

        须提供接收客户、客服账号、消息类型和对应内容。

        https://developer.work.weixin.qq.com/document/path/94744

        Args:
            **fields: SendMsgBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                to_user: 必填。指定接收消息的客户UserID，协议字段 touser。
                open_kf_id: 必填。指定发送消息的客服账号ID，协议字段 open_kfid。
                msg_type: 必填。消息类型，须与消息内容字段相匹配，协议字段 msgtype。
                msg_id: 指定消息ID，协议字段 msgid。
                text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
                image: msg_type 为 "image" 时必填。图片素材。须含 media_id。
                voice: msg_type 为 "voice" 时必填。语音素材。须含 media_id。
                video: msg_type 为 "video" 时必填。视频素材及说明。须含 media_id。
                file: msg_type 为 "file" 时必填。文件素材。须含 media_id。
                link: msg_type 为 "link" 时必填。链接。可传 title、desc、url 等。
                mini_program: msg_type 为 "miniprogram" 时必填。小程序卡片，协议字段 miniprogram。
                    可传 appid、title、thumb_media_id 等。
                msg_menu: msg_type 为 "msgmenu" 时必填。客服菜单，协议字段 msgmenu。
                    可传 head_content、list、tail_content。
                location: msg_type 为 "location" 时必填。地理位置。可传 name、address、latitude 等。
                business_card: msg_type 为 "business_card" 时必填。成员名片。可传 userid。
                ca_link: msg_type 为 "ca_link" 时必填。获客链接。可传 link_url。

        Returns:
            SendMsgResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/send_msg",
            json=self._checked_body(SendMsgBody, fields, content_key="msg_type"),
            result_processor=response_parser(SendMsgResponse),
        )

    def send_msg_on_event(
        self, **fields: Unpack[SendMsgOnEventBody]
    ) -> SendMsgOnEventResponse:
        """接口英文名：send_msg_on_event.

        该接口用于发送欢迎语等事件响应消息。

        文字消息提供 text，菜单消息提供 msg_menu。

        https://developer.work.weixin.qq.com/document/path/95122

        Args:
            **fields: SendMsgOnEventBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                code: 必填。事件响应消息对应的code。通过事件回调下发，仅可使用一次。
                msg_type: 必填。消息类型，须与消息内容字段相匹配，协议字段 msgtype。
                msg_id: 消息ID。如果请求参数指定了msgid，则原样返回，否则系统自动生成并返回。
                    不多于32字节字符串取值范围(正则表达式)：[0-9a-zA-Z_-]*，协议字段 msgid。
                text: msg_type 为 "text" 时必填。文本正文，例如 {"content": "你好"}。
                msg_menu: msg_type 为 "msgmenu" 时必填。客服菜单，协议字段 msgmenu。
                    可传 head_content、list、tail_content。

        Returns:
            SendMsgOnEventResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/send_msg_on_event",
            json=self._checked_body(SendMsgOnEventBody, fields, content_key="msg_type"),
            result_processor=response_parser(SendMsgOnEventResponse),
        )

    def sync_msg(self, **fields: Unpack[SyncMsgBody]) -> SyncMsgResponse:
        """接口英文名：sync_msg.

        该接口用于接收消息和事件。

        按客服账号同步消息时须指定 open_kf_id。

        https://developer.work.weixin.qq.com/document/path/94745

        Args:
            **fields: SyncMsgBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                cursor: 上一次调用时返回的next_cursor，第一次拉取可以不填。不多于64字节。
                token: 回调事件返回的`token`字段，10分钟内有效；可不填，如果不填接口有严格的频率限制。不多于128字节。
                limit: 期望请求的数据量，默认值和最大值都为1000。
                    注意：可能会出现返回条数少于limit的情况，需结合返回的`has_more`字段判断是否继续请求。
                voice_format: 语音消息类型，0-Amr 1-Silk，默认0。可通过该参数控制返回的语音格式。
                open_kf_id: 指定拉取某个客服账号的消息，否则默认返回所有客服账号的消息，协议字段 open_kfid。

        Returns:
            SyncMsgResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/sync_msg",
            json=wire_body(SyncMsgBody, fields),
            result_processor=response_parser(SyncMsgResponse),
        )
