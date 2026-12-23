"""企业微信 external_contact.resigned 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.external_contact.resigned import (
    TransferCustomerBody,
    TransferCustomerResponse,
    TransferResultBody,
    TransferResultResponse,
)
from .. import WorkAPI


class ResignedAPI(WorkAPI):
    """企业微信 external_contact.resigned 资源."""

    def transfer_customer(
        self, **fields: Unpack[TransferCustomerBody]
    ) -> TransferCustomerResponse:
        """接口英文名：transfer_customer.

        该接口用于分配离职成员的客户。

        https://developer.work.weixin.qq.com/document/path/94081

        Args:
            **fields: TransferCustomerBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 handover_user_id、takeover_user_id、external_user_id。

        Returns:
            TransferCustomerResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/resigned/transfer_customer",
            json=self._checked_body(TransferCustomerBody, fields),
            result_processor=response_parser(TransferCustomerResponse),
        )

    def transfer_result(
        self, **fields: Unpack[TransferResultBody]
    ) -> TransferResultResponse:
        """接口英文名：transfer_result.

        该接口用于查询客户接替状态。

        https://developer.work.weixin.qq.com/document/path/94082

        Args:
            **fields: TransferResultBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 handover_user_id、takeover_user_id。

        Returns:
            TransferResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/resigned/transfer_result",
            json=self._checked_body(TransferResultBody, fields),
            result_processor=response_parser(TransferResultResponse),
        )
