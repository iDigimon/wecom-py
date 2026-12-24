"""企业群发任务与发送记录接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.external_contact.group_message import (
    AddMsgTemplateBody,
    AddMsgTemplateResponse,
    CancelGroupMsgSendBody,
    GetGroupMsgListV2Body,
    GetGroupMsgListV2Response,
    GetGroupMsgSendResultBody,
    GetGroupMsgSendResultResponse,
    GetGroupMsgTaskBody,
    GetGroupMsgTaskResponse,
    RemindGroupMsgSendBody,
)
from .. import WorkAPI


class GroupMessageAPI(WorkAPI):
    """管理企业群发任务与发送记录."""

    def add_msg_template(
        self, **fields: Unpack[AddMsgTemplateBody]
    ) -> AddMsgTemplateResponse:
        """接口英文名：add_msg_template.

        该接口用于创建企业群发。

        text 和 attachments 至少提供一项。chat_type 为 group 时须提供 sender。

        https://developer.work.weixin.qq.com/document/path/92135

        Args:
            **fields: AddMsgTemplateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chat_type: 群发任务的类型，默认为single，表示发送给客户，group表示发送给客户群。
                external_user_id: 客户的externaluserid列表，仅在chat_type为single时有效，
                    最多可一次指定1万个客户，协议字段 external_userid。
                chat_id_list: 客户群id列表，仅在chat_type为group时有效，最多可一次指定2000个客户群。
                    指定群id之后，收到任务的群主无须再选择客户群，仅对4.1.10及以上版本的企业微信终端生效。
                tag_filter: 接收客户的标签筛选条件。可传 group_list。
                sender: 发送企业群发消息的成员userid，当类型为发送给客户群时必填。
                allow_select: 是否允许成员在待发送客户列表中重新进行选择，默认为false，仅支持客户群发场景。
                text: 群发正文，与 attachments 至少提供一项。须含 content。
                attachments: 群发附件，最多 9 个，与 text 至少提供一项。每项可传 msgtype、image、link 等。

        Returns:
            AddMsgTemplateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_msg_template",
            json=self._checked_body(
                AddMsgTemplateBody,
                fields,
                any_of=("text", "attachments"),
                required=("sender",) if fields.get("chat_type") == "group" else (),
            ),
            result_processor=response_parser(AddMsgTemplateResponse),
        )

    def cancel_group_msg_send(
        self, **fields: Unpack[CancelGroupMsgSendBody]
    ) -> StatusResponse:
        """接口英文名：cancel_groupmsg_send.

        该接口用于停止企业群发。

        https://developer.work.weixin.qq.com/document/path/97611

        Args:
            **fields: CancelGroupMsgSendBody 定义的关键字参数。
                msg_id: 必填。群发消息的id，通过接口返回，协议字段 msgid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/cancel_groupmsg_send",
            json=self._checked_body(CancelGroupMsgSendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_group_msg_list_v2(
        self, **fields: Unpack[GetGroupMsgListV2Body]
    ) -> GetGroupMsgListV2Response:
        """接口英文名：get_groupmsg_list_v2.

        该接口用于获取群发记录列表。

        查询跨度不能超过一个月（按 31 天上限校验）。

        https://developer.work.weixin.qq.com/document/path/93338

        Args:
            **fields: GetGroupMsgListV2Body 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                chat_type: 必填。群发任务的类型，默认为single，表示发送给客户，group表示发送给客户群。
                start_time: 必填。群发任务记录开始时间。
                end_time: 必填。群发任务记录结束时间。
                creator: 群发任务创建人企业账号id。
                filter_type: 创建人类型。0：企业发表 1：个人发表 2：所有，包括个人创建以及企业创建，默认情况下为所有类型。
                limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

        Returns:
            GetGroupMsgListV2Response 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_groupmsg_list_v2",
            json=self._checked_body(
                GetGroupMsgListV2Body,
                fields,
                max_days=31,
            ),
            result_processor=response_parser(GetGroupMsgListV2Response),
        )

    def get_group_msg_send_result(
        self, **fields: Unpack[GetGroupMsgSendResultBody]
    ) -> GetGroupMsgSendResultResponse:
        """接口英文名：get_groupmsg_send_result.

        该接口用于获取企业群发成员执行结果。

        https://developer.work.weixin.qq.com/document/path/93338

        Args:
            **fields: GetGroupMsgSendResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                msg_id: 必填。群发消息的id，通过接口返回，协议字段 msgid。
                user_id: 必填。成员标识，协议字段 userid。
                limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

        Returns:
            GetGroupMsgSendResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_groupmsg_send_result",
            json=self._checked_body(GetGroupMsgSendResultBody, fields),
            result_processor=response_parser(GetGroupMsgSendResultResponse),
        )

    def get_group_msg_task(
        self, **fields: Unpack[GetGroupMsgTaskBody]
    ) -> GetGroupMsgTaskResponse:
        """接口英文名：get_groupmsg_task.

        该接口用于获取群发成员发送任务列表。

        https://developer.work.weixin.qq.com/document/path/93338

        Args:
            **fields: GetGroupMsgTaskBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                msg_id: 必填。群发消息的id，通过接口返回，协议字段 msgid。
                limit: 返回的最大记录数，整型，最大值100，默认值50，超过最大值时取默认值。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

        Returns:
            GetGroupMsgTaskResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_groupmsg_task",
            json=self._checked_body(GetGroupMsgTaskBody, fields),
            result_processor=response_parser(GetGroupMsgTaskResponse),
        )

    def remind_group_msg_send(
        self, **fields: Unpack[RemindGroupMsgSendBody]
    ) -> StatusResponse:
        """接口英文名：remind_groupmsg_send.

        该接口用于提醒成员群发。

        https://developer.work.weixin.qq.com/document/path/97610

        Args:
            **fields: RemindGroupMsgSendBody 定义的关键字参数。
                msg_id: 必填。群发消息的id，通过接口返回，协议字段 msgid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/remind_groupmsg_send",
            json=self._checked_body(RemindGroupMsgSendBody, fields),
            result_processor=response_parser(StatusResponse),
        )
