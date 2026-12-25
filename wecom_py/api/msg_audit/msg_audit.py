"""企业微信 msg_audit.msg_audit 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.responses import response_parser
from ...models.msg_audit.msg_audit import (
    CheckRoomAgreeBody,
    CheckRoomAgreeResponse,
    CheckSingleAgreeBody,
    CheckSingleAgreeResponse,
    GetPermitUserListBody,
    GetPermitUserListResponse,
    GetRobotInfoResponse,
)
from ...models.query import RobotIdParams
from .. import WorkAPI


class MsgAuditAPI(WorkAPI):
    """企业微信 msg_audit.msg_audit 资源."""

    def check_room_agree(
        self, **fields: Unpack[CheckRoomAgreeBody]
    ) -> CheckRoomAgreeResponse:
        """接口英文名：check_room_agree.

        该接口用于查询群聊中外部成员的会话存档同意情况。

        https://developer.work.weixin.qq.com/document/path/91782

        Args:
            **fields: CheckRoomAgreeBody 定义的关键字参数。
                room_id: 必填。待查询的roomid，协议字段 roomid。

        Returns:
            CheckRoomAgreeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/msgaudit/check_room_agree",
            json=self._checked_body(CheckRoomAgreeBody, fields),
            result_processor=response_parser(CheckRoomAgreeResponse),
        )

    def check_single_agree(
        self, **fields: Unpack[CheckSingleAgreeBody]
    ) -> CheckSingleAgreeResponse:
        """接口英文名：check_single_agree.

        该接口用于查询单聊中外部成员的会话存档同意情况。

        https://developer.work.weixin.qq.com/document/path/91782

        Args:
            **fields: CheckSingleAgreeBody 定义的关键字参数。
                info: 必填。待查询的会话信息，数组。每项须含 userid、exteranalopenid。

        Returns:
            CheckSingleAgreeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/msgaudit/check_single_agree",
            json=self._checked_body(CheckSingleAgreeBody, fields),
            result_processor=response_parser(CheckSingleAgreeResponse),
        )

    def get_permit_user_list(
        self, **fields: Unpack[GetPermitUserListBody]
    ) -> GetPermitUserListResponse:
        """接口英文名：get_permit_user_list.

        该接口用于获取会话内容存档开启成员列表。

        https://developer.work.weixin.qq.com/document/path/91614

        Args:
            **fields: GetPermitUserListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                type: 拉取对应版本的开启成员列表。1表示办公版；2表示服务版；3表示企业版。非必填，不填写的时候返回全量成员列表。

        Returns:
            GetPermitUserListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/msgaudit/get_permit_user_list",
            json=wire_body(GetPermitUserListBody, fields),
            result_processor=response_parser(GetPermitUserListResponse),
        )

    def get_robot_info(self, *, robot_id: str) -> GetRobotInfoResponse:
        """接口英文名：get_robot_info.

        该接口用于获取会话内容。

        https://developer.work.weixin.qq.com/document/path/91774

        Args:
            robot_id: 会话存档记录中要查询的机器人 ID。

        Returns:
            GetRobotInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/msgaudit/get_robot_info",
            allow_retry=True,
            params=RobotIdParams(robot_id=robot_id).to_payload(),
            result_processor=response_parser(GetRobotInfoResponse),
        )
