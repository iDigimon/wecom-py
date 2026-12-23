"""企业微信 we_doc.smart_sheet.smart_sheet 接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ....models.query import WebhookKeyParams
from ....models.we_doc.smart_sheet.smart_sheet import (
    AddFieldGroupBody,
    AddFieldGroupResponse,
    AddFieldsBody,
    AddFieldsResponse,
    AddRecordsBody,
    AddRecordsResponse,
    AddSheetBody,
    AddSheetResponse,
    AddViewBody,
    AddViewResponse,
    DeleteFieldGroupsBody,
    DeleteFieldsBody,
    DeleteRecordsBody,
    DeleteSheetBody,
    DeleteViewsBody,
    GetFieldGroupsBody,
    GetFieldGroupsResponse,
    GetFieldsBody,
    GetFieldsResponse,
    GetRecordsBody,
    GetRecordsResponse,
    GetSheetBody,
    GetSheetResponse,
    GetViewsBody,
    GetViewsResponse,
    UpdateFieldGroupBody,
    UpdateFieldGroupResponse,
    UpdateFieldsBody,
    UpdateFieldsResponse,
    UpdateRecordsBody,
    UpdateRecordsResponse,
    UpdateSheetBody,
    UpdateViewBody,
    UpdateViewResponse,
    WebhookBody,
    WebhookResponse,
)
from ... import WorkAPI


class SmartSheetAPI(WorkAPI):
    """企业微信 we_doc.smart_sheet.smart_sheet 资源."""

    def add_field_group(
        self, **fields: Unpack[AddFieldGroupBody]
    ) -> AddFieldGroupResponse:
        """接口英文名：add_field_group.

        该接口用于添加编组。

        https://developer.work.weixin.qq.com/document/path/101100

        Args:
            **fields: AddFieldGroupBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、name。

        Returns:
            AddFieldGroupResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_field_group",
            json=self._checked_body(AddFieldGroupBody, fields),
            result_processor=response_parser(AddFieldGroupResponse),
        )

    def add_fields(self, **fields: Unpack[AddFieldsBody]) -> AddFieldsResponse:
        """接口英文名：add_fields.

        该接口用于添加字段。

        https://developer.work.weixin.qq.com/document/path/99904

        Args:
            **fields: AddFieldsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、fields。

        Returns:
            AddFieldsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_fields",
            json=self._checked_body(AddFieldsBody, fields),
            result_processor=response_parser(AddFieldsResponse),
        )

    def add_records(self, **fields: Unpack[AddRecordsBody]) -> AddRecordsResponse:
        """接口英文名：add_records.

        该接口用于添加记录。

        https://developer.work.weixin.qq.com/document/path/99907

        Args:
            **fields: AddRecordsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、records。

        Returns:
            AddRecordsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_records",
            json=self._checked_body(AddRecordsBody, fields),
            result_processor=response_parser(AddRecordsResponse),
        )

    def add_sheet(self, **fields: Unpack[AddSheetBody]) -> AddSheetResponse:
        """接口英文名：add_sheet.

        该接口用于添加子表。

        https://developer.work.weixin.qq.com/document/path/99896

        Args:
            **fields: AddSheetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

        Returns:
            AddSheetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_sheet",
            json=self._checked_body(AddSheetBody, fields),
            result_processor=response_parser(AddSheetResponse),
        )

    def add_view(self, **fields: Unpack[AddViewBody]) -> AddViewResponse:
        """接口英文名：add_view.

        该接口用于添加视图。

        https://developer.work.weixin.qq.com/document/path/99900

        Args:
            **fields: AddViewBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、view_title、view_type。

        Returns:
            AddViewResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_view",
            json=self._checked_body(AddViewBody, fields),
            result_processor=response_parser(AddViewResponse),
        )

    def delete_field_groups(
        self, **fields: Unpack[DeleteFieldGroupsBody]
    ) -> StatusResponse:
        """接口英文名：delete_field_groups.

        该接口用于删除编组。

        https://developer.work.weixin.qq.com/document/path/101102

        Args:
            **fields: DeleteFieldGroupsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、field_group_ids。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_field_groups",
            json=self._checked_body(DeleteFieldGroupsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete_fields(self, **fields: Unpack[DeleteFieldsBody]) -> StatusResponse:
        """接口英文名：delete_fields.

        该接口用于删除字段。

        https://developer.work.weixin.qq.com/document/path/99905

        Args:
            **fields: DeleteFieldsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、field_ids。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_fields",
            json=self._checked_body(DeleteFieldsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete_records(self, **fields: Unpack[DeleteRecordsBody]) -> StatusResponse:
        """接口英文名：delete_records.

        该接口用于删除记录。

        https://developer.work.weixin.qq.com/document/path/99908

        Args:
            **fields: DeleteRecordsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、record_ids。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_records",
            json=self._checked_body(DeleteRecordsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete_sheet(self, **fields: Unpack[DeleteSheetBody]) -> StatusResponse:
        """接口英文名：delete_sheet.

        该接口用于删除子表。

        https://developer.work.weixin.qq.com/document/path/99899

        Args:
            **fields: DeleteSheetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_sheet",
            json=self._checked_body(DeleteSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete_views(self, **fields: Unpack[DeleteViewsBody]) -> StatusResponse:
        """接口英文名：delete_views.

        该接口用于删除视图。

        https://developer.work.weixin.qq.com/document/path/99901

        Args:
            **fields: DeleteViewsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、view_ids。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_views",
            json=self._checked_body(DeleteViewsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_field_groups(
        self, **fields: Unpack[GetFieldGroupsBody]
    ) -> GetFieldGroupsResponse:
        """接口英文名：get_field_groups.

        该接口用于获取编组。

        https://developer.work.weixin.qq.com/document/path/101103

        Args:
            **fields: GetFieldGroupsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id。

        Returns:
            GetFieldGroupsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_field_groups",
            json=self._checked_body(GetFieldGroupsBody, fields),
            result_processor=response_parser(GetFieldGroupsResponse),
        )

    def get_fields(self, **fields: Unpack[GetFieldsBody]) -> GetFieldsResponse:
        """接口英文名：get_fields.

        该接口用于查询字段。

        https://developer.work.weixin.qq.com/document/path/101157

        Args:
            **fields: GetFieldsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id。

        Returns:
            GetFieldsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_fields",
            json=self._checked_body(GetFieldsBody, fields),
            result_processor=response_parser(GetFieldsResponse),
        )

    def get_records(self, **fields: Unpack[GetRecordsBody]) -> GetRecordsResponse:
        """接口英文名：get_records.

        该接口用于查询记录。

        https://developer.work.weixin.qq.com/document/path/101158

        Args:
            **fields: GetRecordsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id。

        Returns:
            GetRecordsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_records",
            json=self._checked_body(GetRecordsBody, fields),
            result_processor=response_parser(GetRecordsResponse),
        )

    def get_sheet(self, **fields: Unpack[GetSheetBody]) -> GetSheetResponse:
        """接口英文名：get_sheet.

        该接口用于查询子表。

        https://developer.work.weixin.qq.com/document/path/101154

        Args:
            **fields: GetSheetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

        Returns:
            GetSheetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_sheet",
            json=self._checked_body(GetSheetBody, fields),
            result_processor=response_parser(GetSheetResponse),
        )

    def get_views(self, **fields: Unpack[GetViewsBody]) -> GetViewsResponse:
        """接口英文名：get_views.

        该接口用于查询视图。

        https://developer.work.weixin.qq.com/document/path/101155

        Args:
            **fields: GetViewsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id。

        Returns:
            GetViewsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_views",
            json=self._checked_body(GetViewsBody, fields),
            result_processor=response_parser(GetViewsResponse),
        )

    def update_field_group(
        self, **fields: Unpack[UpdateFieldGroupBody]
    ) -> UpdateFieldGroupResponse:
        """接口英文名：update_field_group.

        该接口用于更新编组。

        https://developer.work.weixin.qq.com/document/path/101101

        Args:
            **fields: UpdateFieldGroupBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、field_group_id。

        Returns:
            UpdateFieldGroupResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_field_group",
            json=self._checked_body(UpdateFieldGroupBody, fields),
            result_processor=response_parser(UpdateFieldGroupResponse),
        )

    def update_fields(self, **fields: Unpack[UpdateFieldsBody]) -> UpdateFieldsResponse:
        """接口英文名：update_fields.

        该接口用于更新字段。

        https://developer.work.weixin.qq.com/document/path/99906

        Args:
            **fields: UpdateFieldsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、fields。

        Returns:
            UpdateFieldsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_fields",
            json=self._checked_body(UpdateFieldsBody, fields),
            result_processor=response_parser(UpdateFieldsResponse),
        )

    def update_records(
        self, **fields: Unpack[UpdateRecordsBody]
    ) -> UpdateRecordsResponse:
        """接口英文名：update_records.

        该接口用于更新记录。

        https://developer.work.weixin.qq.com/document/path/99909

        Args:
            **fields: UpdateRecordsBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、records。

        Returns:
            UpdateRecordsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_records",
            json=self._checked_body(UpdateRecordsBody, fields),
            result_processor=response_parser(UpdateRecordsResponse),
        )

    def update_sheet(self, **fields: Unpack[UpdateSheetBody]) -> StatusResponse:
        """接口英文名：update_sheet.

        该接口用于更新子表。

        https://developer.work.weixin.qq.com/document/path/99898

        Args:
            **fields: UpdateSheetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_sheet",
            json=self._checked_body(UpdateSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update_view(self, **fields: Unpack[UpdateViewBody]) -> UpdateViewResponse:
        """接口英文名：update_view.

        该接口用于更新视图。

        https://developer.work.weixin.qq.com/document/path/99902

        Args:
            **fields: UpdateViewBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、sheet_id、view_id。

        Returns:
            UpdateViewResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_view",
            json=self._checked_body(UpdateViewBody, fields),
            result_processor=response_parser(UpdateViewResponse),
        )

    def webhook(self, *, key: str, **fields: Unpack[WebhookBody]) -> WebhookResponse:
        """接口英文名：webhook.

        该接口用于通过 Webhook 添加或更新智能表格记录。

        add_records 和 update_records 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/101240

        Args:
            key: 目标智能表格 Webhook 地址中的 key。
            **fields: WebhookBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            WebhookResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/webhook",
            params=WebhookKeyParams(key=key).to_payload(),
            json=self._checked_body(
                WebhookBody, fields, any_of=("add_records", "update_records")
            ),
            credential=None,
            result_processor=response_parser(WebhookResponse),
        )
