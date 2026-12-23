"""企业微信 card.invoice.reimburse 接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ....models.card.invoice.reimburse import (
    GetInvoiceInfoBatchBody,
    GetInvoiceInfoBatchResponse,
    GetInvoiceInfoBody,
    GetInvoiceInfoResponse,
    UpdateInvoiceStatusBody,
    UpdateStatusBatchBody,
)
from ... import WorkAPI


class ReimburseAPI(WorkAPI):
    """企业微信 card.invoice.reimburse 资源."""

    def get_invoice_info(
        self, **fields: Unpack[GetInvoiceInfoBody]
    ) -> GetInvoiceInfoResponse:
        """接口英文名：getinvoiceinfo.

        该接口用于查询电子发票。

        https://developer.work.weixin.qq.com/document/path/90284

        Args:
            **fields: GetInvoiceInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 card_id、encrypt_code。

        Returns:
            GetInvoiceInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/card/invoice/reimburse/getinvoiceinfo",
            json=self._checked_body(GetInvoiceInfoBody, fields),
            result_processor=response_parser(GetInvoiceInfoResponse),
        )

    def get_invoice_info_batch(
        self, **fields: Unpack[GetInvoiceInfoBatchBody]
    ) -> GetInvoiceInfoBatchResponse:
        """接口英文名：getinvoiceinfobatch.

        该接口用于批量查询电子发票。

        https://developer.work.weixin.qq.com/document/path/90287

        Args:
            **fields: GetInvoiceInfoBatchBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 item_list。

        Returns:
            GetInvoiceInfoBatchResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/card/invoice/reimburse/getinvoiceinfobatch",
            json=self._checked_body(GetInvoiceInfoBatchBody, fields),
            result_processor=response_parser(GetInvoiceInfoBatchResponse),
        )

    def update_invoice_status(
        self, **fields: Unpack[UpdateInvoiceStatusBody]
    ) -> StatusResponse:
        """接口英文名：updateinvoicestatus.

        该接口用于更新发票状态。

        https://developer.work.weixin.qq.com/document/path/90285

        Args:
            **fields: UpdateInvoiceStatusBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 card_id、encrypt_code、reimburse_status。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/card/invoice/reimburse/updateinvoicestatus",
            json=self._checked_body(UpdateInvoiceStatusBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update_status_batch(
        self, **fields: Unpack[UpdateStatusBatchBody]
    ) -> StatusResponse:
        """接口英文名：updatestatusbatch.

        该接口用于批量更新发票状态。

        https://developer.work.weixin.qq.com/document/path/90286

        Args:
            **fields: UpdateStatusBatchBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_id、reimburse_status、invoice_list。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/card/invoice/reimburse/updatestatusbatch",
            json=self._checked_body(UpdateStatusBatchBody, fields),
            result_processor=response_parser(StatusResponse),
        )
