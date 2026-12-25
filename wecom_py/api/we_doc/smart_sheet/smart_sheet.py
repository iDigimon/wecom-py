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
    _check_record_filter,
    _check_view_properties,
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
            **fields: AddFieldGroupBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                name: 必填。编组名称，不能和已有名称重复。
                children: 编组内容。每项可传 field_id。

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
            **fields: AddFieldsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                fields: 必填。字段详情。每项可传 field_id、field_title、field_type。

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
            **fields: AddRecordsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                records: 必填。待添加的行，例如 [{"values": {"数量": 1}}]。
                key_type: 单元格键的类型，使用字段标题传 CELL_VALUE_KEY_TYPE_FIELD_TITLE，
                    使用字段 ID 传 CELL_VALUE_KEY_TYPE_FIELD_ID。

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
            **fields: AddSheetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                properties: 智能表属性。可传 sheet_id、title、index。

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

        创建甘特图或日历视图时须提供对应的 property_gantt 或 property_calendar。

        https://developer.work.weixin.qq.com/document/path/99900

        Args:
            **fields: AddViewBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                view_title: 必填。视图标题。
                view_type: 必填。视图类型，可选表格、看板、画册、甘特图或日历。甘特图和日历需提供对应属性。
                property_gantt: 甘特视图属性,添加甘特图时必填。
                    须含 start_date_field_id、end_date_field_id。
                property_calendar: 日历视图属性，添加日历视图时必填。
                    须含 start_date_field_id、end_date_field_id。

        Returns:
            AddViewResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_view",
            json=self._checked_body(
                AddViewBody,
                fields,
                check=_check_view_properties,
            ),
            result_processor=response_parser(AddViewResponse),
        )

    def delete_field_groups(
        self, **fields: Unpack[DeleteFieldGroupsBody]
    ) -> StatusResponse:
        """接口英文名：delete_field_groups.

        该接口用于删除编组。

        https://developer.work.weixin.qq.com/document/path/101102

        Args:
            **fields: DeleteFieldGroupsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。子表ID。
                field_group_ids: 必填。要删除的编组 ID。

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
            **fields: DeleteFieldsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                field_ids: 必填。需要删除的字段id列表。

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
            **fields: DeleteRecordsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                record_ids: 必填。要删除的记录 ID。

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
            **fields: DeleteSheetBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。删除的Smartsheet 子表 ID。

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
            **fields: DeleteViewsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                view_ids: 必填。要删除的视图ID列表。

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
            **fields: GetFieldGroupsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                offset: 偏移量，初始值为 0。
                limit: 分页大小 , 每页返回多少条数据。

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
            **fields: GetFieldsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                offset: 偏移量，初始值为 0。
                limit: 分页大小 , 每页返回多少条数据；当不填写该参数或将该参数设置为 0 时，如果总数大于 1000，一次性返回 1000 个字段，
                    当总数小于 1000 时，返回全部字段；limit 最大值为 1000。
                view_id: 视图 ID。
                field_ids: 由字段 ID 组成的 JSON 数组。
                field_titles: 由字段标题组成的 JSON 数组。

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

        sort 与 filter_spec 不可同时提供。

        https://developer.work.weixin.qq.com/document/path/101158

        Args:
            **fields: GetRecordsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                view_id: 视图 ID。
                record_ids: 由记录 ID 组成的 JSON 数组。
                key_type: 单元格键的类型，使用字段标题传 CELL_VALUE_KEY_TYPE_FIELD_TITLE，
                    使用字段 ID 传 CELL_VALUE_KEY_TYPE_FIELD_ID。
                field_titles: 返回指定列，由字段标题组成的 JSON 数组 ，
                    key_type 为 `CELL_VALUE_KEY_TYPE_FIELD_TITLE` 时有效。
                field_ids: 返回指定列，由字段 ID 组成的 JSON 数组 ，
                    key_type 为 `CELL_VALUE_KEY_TYPE_FIELD_ID` 时有效。
                sort: 对返回记录进行排序。每项须含 field_title。
                offset: 偏移量，初始值为 0。
                limit: 分页大小 , 每页返回多少条数据；当不填写该参数或将该参数设置为 0 时，如果总数大于 1000，一次性返回 1000 行记录，
                    当总数小于 1000 时，返回全部记录；limit 最大值为 1000。
                ver: 版本号。
                filter_spec: 过滤设置，不支持和sort一起使用。可传 conjunction、conditions。
                need_formula_result: 是否返回公式、引用的结果。

        Returns:
            GetRecordsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_records",
            json=self._checked_body(
                GetRecordsBody,
                fields,
                check=_check_record_filter,
            ),
            result_processor=response_parser(GetRecordsResponse),
        )

    def get_sheet(self, **fields: Unpack[GetSheetBody]) -> GetSheetResponse:
        """接口英文名：get_sheet.

        该接口用于查询子表。

        https://developer.work.weixin.qq.com/document/path/101154

        Args:
            **fields: GetSheetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 指定子表ID查询。
                need_all_type_sheet: 获取所有类型子表。为true时可获取包含仪表盘和说明页在内的所有类型的子表。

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
            **fields: GetViewsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                view_ids: 需要查询的视图 ID 数组。
                offset: 偏移量，初始值为 0。
                limit: 分页大小 , 每页返回多少条数据；当不填写该参数或将该参数设置为 0 时，如果总数大于 1000，一次性返回 1000 个视图，
                    当总数小于 1000 时，返回全部视图；limit 最大值为 1000。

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
            **fields: UpdateFieldGroupBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                field_group_id: 必填。编组id。
                name: 编组名称，不能和已有名称重复。
                children: 编组内容。每项可传 field_id。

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
            **fields: UpdateFieldsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                fields: 必填。字段详情。每项可传 field_id、field_title、field_type。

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
            **fields: UpdateRecordsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                records: 必填。要修改的行，例如 [{"record_id": "row", "values": {"数量": 2}}]。
                key_type: 单元格键的类型，使用字段标题传 CELL_VALUE_KEY_TYPE_FIELD_TITLE，
                    使用字段 ID 传 CELL_VALUE_KEY_TYPE_FIELD_ID。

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
            **fields: UpdateSheetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                properties: 要更新的工作表属性。可传 sheet_id、title、index。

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
            **fields: UpdateViewBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                view_id: 必填。视图ID。
                view_title: 视图标题。
                property: 视图的排序/过滤/分组/填色配置。可传 auto_sort、sort_spec、group_spec 等。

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

    def upsert_by_webhook(
        self, *, key: str, **fields: Unpack[WebhookBody]
    ) -> WebhookResponse:
        """接口英文名：webhook.

        该接口用于通过 Webhook 添加或更新智能表格记录。

        add_records 和 update_records 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/101240
        https://developer.work.weixin.qq.com/document/path/101241

        Args:
            key: 目标智能表格 Webhook 地址中的 key。
            **fields: WebhookBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                add_records: 新增记录，与 update_records 至少提供一项。每项须含 values。
                update_records: 更新记录，与 add_records 至少提供一项。每项须含 values、record_id。

        Returns:
            WebhookResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartsheet/webhook",
            token_param="key",
            identities=("self-built",),
            params=WebhookKeyParams(key=key).to_payload(),
            json=self._checked_body(
                WebhookBody, fields, any_of=("add_records", "update_records")
            ),
            credential=None,
            result_processor=response_parser(WebhookResponse),
        )
