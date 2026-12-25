"""企业微信 security.trust_device 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.security.trust_device import (
    ApproveBody,
    ApproveResponse,
    DeleteBody,
    GetByUserBody,
    GetByUserResponse,
    ImportBody,
    ImportResponse,
    ListBody,
    ListResponse,
    RejectBody,
    RejectResponse,
)
from .. import WorkAPI


class TrustDeviceAPI(WorkAPI):
    """企业微信 security.trust_device 资源."""

    def approve(self, **fields: Unpack[ApproveBody]) -> ApproveResponse:
        """接口英文名：approve.

        该接口用于确认为可信设备。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: ApproveBody 定义的关键字参数。
                device_code_list: 必填。设备编码列表。

        Returns:
            ApproveResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/approve",
            identities=("self-built",),
            json=self._checked_body(ApproveBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ApproveResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除设备信息。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: DeleteBody 定义的关键字参数。
                type: 必填。查询设备类型，1-可信企业设备 2-未知设备 3-可信个人设备。
                device_code_list: 必填。设备编码列表。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/delete",
            identities=("self-built",),
            json=self._checked_body(DeleteBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def get_by_user(self, **fields: Unpack[GetByUserBody]) -> GetByUserResponse:
        """接口英文名：get_by_user.

        该接口用于获取成员使用设备。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: GetByUserBody 定义的关键字参数。
                last_login_user_id: 必填。最后登录的成员userid，协议字段 last_login_userid。
                type: 必填。查询设备类型，1-可信企业设备 2-未知设备 3-可信个人设备。

        Returns:
            GetByUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/get_by_user",
            identities=("self-built",),
            json=self._checked_body(GetByUserBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetByUserResponse),
        )

    def import_(self, **fields: Unpack[ImportBody]) -> ImportResponse:
        """接口英文名：import.

        该接口用于导入可信企业设备。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: ImportBody 定义的关键字参数。
                device_list: 必填。可信设备列表。每项须含 system。

        Returns:
            ImportResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/import",
            identities=("self-built",),
            json=self._checked_body(ImportBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ImportResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取设备信息。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                type: 必填。查询设备类型，1-可信企业设备 2-未知设备 3-可信个人设备。
                cursor: 分页cursor,用于获取分页数据。
                limit: 查询返回的最大记录数，最高不超过100，默认为100。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/list",
            identities=("self-built",),
            json=self._checked_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    def reject(self, **fields: Unpack[RejectBody]) -> RejectResponse:
        """接口英文名：reject.

        该接口用于驳回可信设备申请。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: RejectBody 定义的关键字参数。
                device_code_list: 必填。设备编码列表。

        Returns:
            RejectResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/reject",
            identities=("self-built",),
            json=self._checked_body(RejectBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(RejectResponse),
        )
