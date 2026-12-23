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
            **fields: ApproveBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_code_list。

        Returns:
            ApproveResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/approve",
            json=self._checked_body(ApproveBody, fields),
            result_processor=response_parser(ApproveResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除设备信息。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: DeleteBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 type、device_code_list。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_by_user(self, **fields: Unpack[GetByUserBody]) -> GetByUserResponse:
        """接口英文名：get_by_user.

        该接口用于获取成员使用设备。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: GetByUserBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 last_login_user_id、type。

        Returns:
            GetByUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/get_by_user",
            json=self._checked_body(GetByUserBody, fields),
            result_processor=response_parser(GetByUserResponse),
        )

    def import_(self, **fields: Unpack[ImportBody]) -> ImportResponse:
        """接口英文名：import.

        该接口用于导入可信企业设备。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: ImportBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_list。

        Returns:
            ImportResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/import",
            json=self._checked_body(ImportBody, fields),
            result_processor=response_parser(ImportResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取设备信息。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: ListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 type。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    def reject(self, **fields: Unpack[RejectBody]) -> RejectResponse:
        """接口英文名：reject.

        该接口用于驳回可信设备申请。

        https://developer.work.weixin.qq.com/document/path/98920

        Args:
            **fields: RejectBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 device_code_list。

        Returns:
            RejectResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/security/trustdevice/reject",
            json=self._checked_body(RejectBody, fields),
            result_processor=response_parser(RejectResponse),
        )
