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
    _check_edits,
)
from .. import WorkAPI


class SpreadsheetAPI(WorkAPI):
    """企业微信 we_doc.spreadsheet 资源."""

    def batch_update(self, **fields: Unpack[BatchUpdateBody]) -> BatchUpdateResponse:
        """接口英文名：batch_update.

        该接口用于编辑表格内容。

        每个请求只能指定一种操作，新增或更新区域最多 200 列和 10000 个单元格。

        https://developer.work.weixin.qq.com/document/path/101168

        Args:
            **fields: BatchUpdateBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                requests: 必填。更新操作列表。
                    每项可传 add_sheet_request、delete_sheet_request、update_range_request 等。

        Returns:
            BatchUpdateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/spreadsheet/batch_update",
            json=self._checked_body(
                BatchUpdateBody,
                fields,
                check=_check_edits,
            ),
            result_processor=response_parser(BatchUpdateResponse),
        )

    def get_sheet_properties(
        self, **fields: Unpack[GetSheetPropertiesBody]
    ) -> GetSheetPropertiesResponse:
        """接口英文名：get_sheet_properties.

        该接口用于获取表格行列信息。

        https://developer.work.weixin.qq.com/document/path/97711

        Args:
            **fields: GetSheetPropertiesBody 定义的关键字参数。
                doc_id: 必填。在线表格的docid，协议字段 docid。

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
            **fields: GetSheetRangeDataBody 定义的关键字参数。
                doc_id: 必填。在线表格唯一标识，协议字段 docid。
                sheet_id: 必填。工作表ID，工作表的唯一标识。
                range: 必填。查询的范围，格式遵循。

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
