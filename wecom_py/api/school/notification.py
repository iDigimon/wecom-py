"""学校通知、关注模式与家长名单接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.school.notification import (
    AddPendingSubsciberBody,
    AddPendingSubsciberResponse,
    DelPendingSubsciberBody,
    EditSubscriberBody,
    GetPendingSubsciberBody,
    GetPendingSubsciberResponse,
    GetSubscribeModeResponse,
    GetSubscribeQrCodeResponse,
    ListPendingSubsciberBody,
    ListPendingSubsciberResponse,
    ListSubscriberBody,
    ListSubscriberResponse,
    RemoveSubscriberBody,
    SendBody,
    SendResponse,
    SetSubscribeModeBody,
    UpdatePendingSubsciberBody,
)
from .. import WorkAPI


class NotificationAPI(WorkAPI):
    """管理学校通知、关注模式与家长名单."""

    def add_pending_subsciber(
        self, **fields: Unpack[AddPendingSubsciberBody]
    ) -> AddPendingSubsciberResponse:
        """接口英文名：add_pending_subsciber.

        该接口用于批量导入学校通知的家长名单。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: AddPendingSubsciberBody 定义的关键字参数。
                pending_info: 必填。每项为一名待导入家长的资料对象，按协议原名填写，每次最多 1000 项。

        Returns:
            AddPendingSubsciberResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_pending_subsciber",
            json=self._checked_body(AddPendingSubsciberBody, fields),
            result_processor=response_parser(AddPendingSubsciberResponse),
        )

    def del_pending_subsciber(
        self, **fields: Unpack[DelPendingSubsciberBody]
    ) -> StatusResponse:
        """接口英文名：del_pending_subsciber.

        该接口用于批量删除学校通知的家长导入记录。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: DelPendingSubsciberBody 定义的关键字参数。
                pending_info: 必填。需要导入的信息，最多支持一次导入1000条。每项须含 student_name、mobile。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_pending_subsciber",
            json=self._checked_body(DelPendingSubsciberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def edit_subscriber(self, **fields: Unpack[EditSubscriberBody]) -> StatusResponse:
        """接口英文名：edit_subscriber.

        该接口用于编辑已关注「学校通知」的家长。

        https://developer.work.weixin.qq.com/document/path/92308

        Args:
            **fields: EditSubscriberBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                external_user_id: 必填。外部联系人userid，协议字段 external_userid。
                tag_id: 默认标签id。
                remark: 外部联系人的默认备注信息，最长为20个字符。
                remark_mobiles: 外部联系人的默认备注手机号。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/edit_subscriber",
            json=self._checked_body(EditSubscriberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_pending_subsciber(
        self, **fields: Unpack[GetPendingSubsciberBody]
    ) -> GetPendingSubsciberResponse:
        """接口英文名：get_pending_subsciber.

        该接口用于查询学校通知的家长导入记录。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: GetPendingSubsciberBody 定义的关键字参数。
                foreign_key: 必填。唯一关联家长手机号的自定义标识。同一手机号须使用同一标识，不同号码不能复用。

        Returns:
            GetPendingSubsciberResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_pending_subsciber",
            json=self._checked_body(GetPendingSubsciberBody, fields),
            result_processor=response_parser(GetPendingSubsciberResponse),
        )

    def get_subscribe_mode(self) -> GetSubscribeModeResponse:
        """接口英文名：get_subscribe_mode.

        该接口用于获取关注「学校通知」的模式。

        https://developer.work.weixin.qq.com/document/path/92318

        Returns:
            GetSubscribeModeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/get_subscribe_mode",
            allow_retry=True,
            result_processor=response_parser(GetSubscribeModeResponse),
        )

    def get_subscribe_qr_code(self) -> GetSubscribeQrCodeResponse:
        """接口英文名：get_subscribe_qr_code.

        该接口用于获取「学校通知」二维码。

        https://developer.work.weixin.qq.com/document/path/92320

        Returns:
            GetSubscribeQrCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/get_subscribe_qr_code",
            allow_retry=True,
            result_processor=response_parser(GetSubscribeQrCodeResponse),
        )

    def list_pending_subsciber(
        self, **fields: Unpack[ListPendingSubsciberBody]
    ) -> ListPendingSubsciberResponse:
        """接口英文名：list_pending_subsciber.

        该接口用于获取学校通知的已导入家长列表。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: ListPendingSubsciberBody 定义的关键字参数。
                offset: 必填。分页，偏移量。
                limit: 必填。分页，预期请求的数据量。

        Returns:
            ListPendingSubsciberResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/list_pending_subsciber",
            json=self._checked_body(ListPendingSubsciberBody, fields),
            result_processor=response_parser(ListPendingSubsciberResponse),
        )

    def list_subscriber(
        self, **fields: Unpack[ListSubscriberBody]
    ) -> ListSubscriberResponse:
        """接口英文名：list_subscriber.

        该接口用于获取已关注「学校通知」的家长列表。

        https://developer.work.weixin.qq.com/document/path/92288

        Args:
            **fields: ListSubscriberBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 用于筛选的标签 ID。标签组须先展开为具体标签。
                offset: 分页查询的偏移量，默认为0。
                limit: 分页查询的每页大小，默认为1000条， 最大为10000条，大于10000条则按10000处理。

        Returns:
            ListSubscriberResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/list_subscriber",
            json=wire_body(ListSubscriberBody, fields),
            result_processor=response_parser(ListSubscriberResponse),
        )

    def remove_subscriber(
        self, **fields: Unpack[RemoveSubscriberBody]
    ) -> StatusResponse:
        """接口英文名：remove_subscriber.

        该接口用于移除已关注「学校通知」的家长。

        https://developer.work.weixin.qq.com/document/path/92309

        Args:
            **fields: RemoveSubscriberBody 定义的关键字参数。
                external_user_id: 必填。需要剔除的外部关注者id列表，最多200个，协议字段 external_userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/remove_subscriber",
            json=self._checked_body(RemoveSubscriberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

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

    def set_subscribe_mode(
        self, **fields: Unpack[SetSubscribeModeBody]
    ) -> StatusResponse:
        """接口英文名：set_subscribe_mode.

        该接口用于设置关注「学校通知」的模式。

        https://developer.work.weixin.qq.com/document/path/92318

        Args:
            **fields: SetSubscribeModeBody 定义的关键字参数。
                subscribe_mode: 必填。关注模式, 1:可扫码填写资料加入, 2:禁止扫码填写资料加入。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/set_subscribe_mode",
            json=self._checked_body(SetSubscribeModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update_pending_subsciber(
        self, **fields: Unpack[UpdatePendingSubsciberBody]
    ) -> StatusResponse:
        """接口英文名：update_pending_subsciber.

        该接口用于修改学校通知的家长导入记录。

        https://developer.work.weixin.qq.com/document/path/92310

        Args:
            **fields: UpdatePendingSubsciberBody 定义的关键字参数。
                student_name: 必填。学生名字。
                tag_id: 必填。标签id。
                mobile: 必填。手机号。
                relation: 必填。与学生的关系。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/update_pending_subsciber",
            json=self._checked_body(UpdatePendingSubsciberBody, fields),
            result_processor=response_parser(StatusResponse),
        )
