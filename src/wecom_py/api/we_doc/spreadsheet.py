"""企业微信 we_doc.spreadsheet 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.we_doc.spreadsheet import (
    BatchUpdateBody,
    BatchUpdateResponse,
    GetSheetPropertiesBody,
    GetSheetPropertiesResponse,
    GetSheetRangeDataBody,
    GetSheetRangeDataResponse,
)
from .. import WorkAPI


class SpreadsheetAPI(WorkAPI):
    """企业微信 we_doc.spreadsheet 资源."""

    def batch_update(self, **fields: Unpack[BatchUpdateBody]) -> BatchUpdateResponse:
        """接口英文名：batch_update.

        该接口用于编辑表格内容。

        https://developer.work.weixin.qq.com/document/path/101168

        Args:
            **fields: BatchUpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、requests。

        Returns:
            BatchUpdateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/spreadsheet/batch_update",
            json=self._checked_body(BatchUpdateBody, fields),
            result_processor=response_parser(BatchUpdateResponse),
        )

    def get_sheet_properties(
        self, **fields: Unpack[GetSheetPropertiesBody]
    ) -> GetSheetPropertiesResponse:
        """接口英文名：get_sheet_properties.

        该接口用于获取表格行列信息。

        https://developer.work.weixin.qq.com/document/path/97711

        Args:
            **fields: GetSheetPropertiesBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

        Returns:
            GetSheetPropertiesResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/spreadsheet/get_sheet_properties",
            json=self._checked_body(GetSheetPropertiesBody, fields),
            result_processor=response_parser(GetSheetPropertiesResponse),
        )

    def get_sheet_range_data(
        self, **fields: Unpack[GetSheetRangeDataBody]
    ) -> GetSheetRangeDataResponse:
        """接口英文名：get_sheet_range_data.

        该接口用于获取表格数据。

        https://developer.work.weixin.qq.com/document/path/97661

        Args:
            **fields: GetSheetRangeDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、range。

        Returns:
            GetSheetRangeDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/spreadsheet/get_sheet_range_data",
            json=self._checked_body(GetSheetRangeDataBody, fields),
            result_processor=response_parser(GetSheetRangeDataResponse),
        )
