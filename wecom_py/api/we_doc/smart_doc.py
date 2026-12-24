"""企业微信 we_doc.smart_doc 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.we_doc.smart_doc import (
    AddBlocksBody,
    AddBlocksResponse,
    AddPageBody,
    AddPageResponse,
    AddSmartSheetBody,
    AddSmartSheetResponse,
    CancelPublishBody,
    DeleteBlocksBody,
    DeletePageBody,
    DeleteSmartSheetBody,
    ExportTaskBody,
    ExportTaskResponse,
    GetBlockListBody,
    GetBlockListResponse,
    GetExportResultBody,
    GetExportResultResponse,
    GetPageHierarchyBody,
    GetPageHierarchyResponse,
    GetSmartSheetInfoBody,
    GetSmartSheetInfoResponse,
    PublishBody,
    PublishResponse,
    PublishSettingBody,
    UpdateBlocksBody,
    UpdateBlocksResponse,
    UpdatePageBody,
    UpdatePageResponse,
    UpdateSmartSheetBody,
    UpdateSmartSheetResponse,
)
from .. import WorkAPI


class SmartDocAPI(WorkAPI):
    """企业微信 we_doc.smart_doc 资源."""

    def add_blocks(self, **fields: Unpack[AddBlocksBody]) -> AddBlocksResponse:
        """接口英文名：add_blocks.

        该接口用于添加内容块。

        https://developer.work.weixin.qq.com/document/path/101623

        Args:
            **fields: AddBlocksBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，可通过 接口创建，协议字段 docid。
                page_id: 必填。页面的id。
                blocks: 必填。需要添加的 Block 列表。每项可传 id、type、title 等。

        Returns:
            AddBlocksResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/add_blocks",
            json=self._checked_body(AddBlocksBody, fields),
            result_processor=response_parser(AddBlocksResponse),
        )

    def add_page(self, **fields: Unpack[AddPageBody]) -> AddPageResponse:
        """接口英文名：add_page.

        该接口用于添加页面。

        https://developer.work.weixin.qq.com/document/path/101620

        Args:
            **fields: AddPageBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，可通过 接口创建，协议字段 docid。
                info: 必填。需要添加的页面信息。可传 page_id、title、parent_id 等。

        Returns:
            AddPageResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/add_page",
            json=self._checked_body(AddPageBody, fields),
            result_processor=response_parser(AddPageResponse),
        )

    def add_smart_sheet(
        self, **fields: Unpack[AddSmartSheetBody]
    ) -> AddSmartSheetResponse:
        """接口英文名：add_smartsheet.

        该接口用于添加数据表。

        https://developer.work.weixin.qq.com/document/path/101629

        Args:
            **fields: AddSmartSheetBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。
                info: 必填。数据表信息。可传 block_id、title、after_id。

        Returns:
            AddSmartSheetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/add_smartsheet",
            json=self._checked_body(AddSmartSheetBody, fields),
            result_processor=response_parser(AddSmartSheetResponse),
        )

    def cancel_publish(self, **fields: Unpack[CancelPublishBody]) -> StatusResponse:
        """接口英文名：cancel_publish.

        该接口用于取消发布智能文档。

        https://developer.work.weixin.qq.com/document/path/101617

        Args:
            **fields: CancelPublishBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/cancel_publish",
            json=self._checked_body(CancelPublishBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete_blocks(self, **fields: Unpack[DeleteBlocksBody]) -> StatusResponse:
        """接口英文名：delete_blocks.

        该接口用于删除内容块。

        https://developer.work.weixin.qq.com/document/path/101625

        Args:
            **fields: DeleteBlocksBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。
                page_id: 必填。页面的id。
                ids: 必填。需要删除的 Block ID 列表。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/delete_blocks",
            json=self._checked_body(DeleteBlocksBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete_page(self, **fields: Unpack[DeletePageBody]) -> StatusResponse:
        """接口英文名：delete_page.

        该接口用于删除页面。

        https://developer.work.weixin.qq.com/document/path/101622

        Args:
            **fields: DeletePageBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。
                page_id: 必填。要删除的页面 ID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/delete_page",
            json=self._checked_body(DeletePageBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete_smart_sheet(
        self, **fields: Unpack[DeleteSmartSheetBody]
    ) -> StatusResponse:
        """接口英文名：delete_smartsheet.

        该接口用于删除数据表。

        https://developer.work.weixin.qq.com/document/path/101630

        Args:
            **fields: DeleteSmartSheetBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。
                block_id: 必填。要删除的数据表 Block ID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/delete_smartsheet",
            json=self._checked_body(DeleteSmartSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def export_task(self, **fields: Unpack[ExportTaskBody]) -> ExportTaskResponse:
        """接口英文名：export_task.

        该接口用于提交导出任务。

        https://developer.work.weixin.qq.com/document/path/101627

        Args:
            **fields: ExportTaskBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。
                content_type: 必填。期望返回的内容格式类型：`1`-Markdown 格式（目前仅支持此格式）。
                url: 目标资源地址。
                page_id: 指定要导出的 Page ID。若提供，则仅导出该 Page 及其所有子 Block 的内容；若不提供，则导出整个文档。

        Returns:
            ExportTaskResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/export_task",
            json=self._checked_body(ExportTaskBody, fields),
            result_processor=response_parser(ExportTaskResponse),
        )

    def get_block_list(
        self, **fields: Unpack[GetBlockListBody]
    ) -> GetBlockListResponse:
        """接口英文名：get_block_list.

        该接口用于获取内容块列表。

        https://developer.work.weixin.qq.com/document/path/101626

        Args:
            **fields: GetBlockListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。
                page_id: 必填。页面的 id。
                ids: 需要获取的 Block ID 列表。
                start: 分批起始点，最小为0。
                limit: 分批大小，最大为200，默认为200。

        Returns:
            GetBlockListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/get_block_list",
            json=self._checked_body(GetBlockListBody, fields),
            result_processor=response_parser(GetBlockListResponse),
        )

    def get_export_result(
        self, **fields: Unpack[GetExportResultBody]
    ) -> GetExportResultResponse:
        """接口英文名：get_export_result.

        该接口用于查询任务结果。

        https://developer.work.weixin.qq.com/document/path/101627

        Args:
            **fields: GetExportResultBody 定义的关键字参数。
                task_id: 必填。异步任务 ID，用于调用 接口轮询任务状态与结果。

        Returns:
            GetExportResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/get_export_result",
            json=self._checked_body(GetExportResultBody, fields),
            result_processor=response_parser(GetExportResultResponse),
        )

    def get_page_hierarchy(
        self, **fields: Unpack[GetPageHierarchyBody]
    ) -> GetPageHierarchyResponse:
        """接口英文名：get_page_hierarchy.

        该接口用于获取页面结构。

        https://developer.work.weixin.qq.com/document/path/101619

        Args:
            **fields: GetPageHierarchyBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，可通过 接口创建，协议字段 docid。

        Returns:
            GetPageHierarchyResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/get_page_hierarchy",
            json=self._checked_body(GetPageHierarchyBody, fields),
            result_processor=response_parser(GetPageHierarchyResponse),
        )

    def get_smart_sheet_info(
        self, **fields: Unpack[GetSmartSheetInfoBody]
    ) -> GetSmartSheetInfoResponse:
        """接口英文名：get_smartsheet_info.

        该接口用于获取数据源。

        https://developer.work.weixin.qq.com/document/path/101628

        Args:
            **fields: GetSmartSheetInfoBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，可通过 接口创建，协议字段 docid。

        Returns:
            GetSmartSheetInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/get_smartsheet_info",
            json=self._checked_body(GetSmartSheetInfoBody, fields),
            result_processor=response_parser(GetSmartSheetInfoResponse),
        )

    def publish(self, **fields: Unpack[PublishBody]) -> PublishResponse:
        """接口英文名：publish.

        该接口用于发布智能文档。

        publish_range 为 4 时须提供 auth_list。

        https://developer.work.weixin.qq.com/document/path/101616

        Args:
            **fields: PublishBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。智能文档的文档 id，可通过 接口创建，协议字段 docid。
                publish_range: 发布可见范围。1：企业内可见；3：企业内外可见；4：指定成员可见。不传时默认为1（企业内可见）。
                auth_list: 指定可见成员列表，`publish_range`为4时必填。每项须含 type。

        Returns:
            PublishResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/publish",
            json=self._checked_body(
                PublishBody,
                fields,
                any_of=("auth_list",) if fields.get("publish_range") == 4 else (),
            ),
            result_processor=response_parser(PublishResponse),
        )

    def set_publish_setting(
        self, **fields: Unpack[PublishSettingBody]
    ) -> StatusResponse:
        """接口英文名：publish_setting.

        该接口用于修改发布页可查看范围。

        publish_range 为 4 时须提供 auth_list。

        https://developer.work.weixin.qq.com/document/path/101618

        Args:
            **fields: PublishSettingBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。
                publish_range: 发布可见范围。1：企业内可见；3：企业内外可见；4：指定成员可见。
                auth_list: 指定可见成员列表，`publish_range`为4时必填。每项须含 type。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/publish_setting",
            json=self._checked_body(
                PublishSettingBody,
                fields,
                any_of=("auth_list",) if fields.get("publish_range") == 4 else (),
            ),
            result_processor=response_parser(StatusResponse),
        )

    def update_blocks(self, **fields: Unpack[UpdateBlocksBody]) -> UpdateBlocksResponse:
        """接口英文名：update_blocks.

        该接口用于更新内容块。

        https://developer.work.weixin.qq.com/document/path/101624

        Args:
            **fields: UpdateBlocksBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。
                page_id: 必填。页面的id。
                blocks: 必填。需要更新的 Block 列表。每项可传 id、type、title 等。

        Returns:
            UpdateBlocksResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/update_blocks",
            json=self._checked_body(UpdateBlocksBody, fields),
            result_processor=response_parser(UpdateBlocksResponse),
        )

    def update_page(self, **fields: Unpack[UpdatePageBody]) -> UpdatePageResponse:
        """接口英文名：update_page.

        该接口用于更新页面。

        https://developer.work.weixin.qq.com/document/path/101621

        Args:
            **fields: UpdatePageBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。
                info: 必填。需要更新的页面信息。可传 page_id、title、parent_id 等。

        Returns:
            UpdatePageResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/update_page",
            json=self._checked_body(UpdatePageBody, fields),
            result_processor=response_parser(UpdatePageResponse),
        )

    def update_smart_sheet(
        self, **fields: Unpack[UpdateSmartSheetBody]
    ) -> UpdateSmartSheetResponse:
        """接口英文名：update_smartsheet.

        该接口用于更新数据表。

        https://developer.work.weixin.qq.com/document/path/101631

        Args:
            **fields: UpdateSmartSheetBody 定义的关键字参数。
                doc_id: 必填。智能文档的文档 id，协议字段 docid。
                info: 必填。数据表信息。可传 block_id、title、after_id。

        Returns:
            UpdateSmartSheetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/smartdoc/update_smartsheet",
            json=self._checked_body(UpdateSmartSheetBody, fields),
            result_processor=response_parser(UpdateSmartSheetResponse),
        )
