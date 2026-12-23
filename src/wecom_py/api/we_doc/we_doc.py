"""企业微信 we_doc.we_doc 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.we_doc.we_doc import (
    CreateDocBody,
    CreateDocResponse,
    CreateFormBody,
    CreateFormResponse,
    DelDocBody,
    DocGetAuthBody,
    DocGetAuthResponse,
    DocShareBody,
    DocShareResponse,
    FileUploadBody,
    FileUploadFinishBody,
    FileUploadFinishResponse,
    FileUploadInitBody,
    FileUploadInitResponse,
    FileUploadPartBody,
    FileUploadResponse,
    GetDocBaseInfoBody,
    GetDocBaseInfoResponse,
    GetFormAnswerBody,
    GetFormAnswerResponse,
    GetFormInfoBody,
    GetFormInfoResponse,
    GetFormStatisticBody,
    GetFormStatisticResponse,
    ImageUploadBody,
    ImageUploadResponse,
    ModDocJoinRuleBody,
    ModDocMemberBody,
    ModDocSaftySettingBody,
    ModifyFormBody,
    RenameDocBody,
)
from .. import WorkAPI


class WeDocAPI(WorkAPI):
    """企业微信 we_doc.we_doc 资源."""

    def create_doc(self, **fields: Unpack[CreateDocBody]) -> CreateDocResponse:
        """接口英文名：create_doc.

        该接口用于新建文档。

        https://developer.work.weixin.qq.com/document/path/97460

        Args:
            **fields: CreateDocBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_type: 必填。文档类型, 3:文档 4:表格 10:智能表格 11:智能文档。
                doc_name: 必填。文档名字（注意：文件名最多填255个字符, 超过255个字符会被截断）。
                space_id: 空间spaceid。若指定`spaceid`，则`fatherid`也要同时指定，协议字段 spaceid。
                father_id: 父目录fileid, 在根目录时为空间spaceid，协议字段 fatherid。
                admin_users: 文档管理员userid。

        Returns:
            CreateDocResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/create_doc",
            json=self._checked_body(CreateDocBody, fields),
            result_processor=response_parser(CreateDocResponse),
        )

    def create_form(self, **fields: Unpack[CreateFormBody]) -> CreateFormResponse:
        """接口英文名：create_form.

        该接口用于创建收集表。

        https://developer.work.weixin.qq.com/document/path/97462

        Args:
            **fields: CreateFormBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                form_info: 必填。收集表信息。可传 form_title、form_desc、form_header 等。
                space_id: 空间spaceid，协议字段 spaceid。
                father_id: 父目录fileid, 在根目录时为空间spaceid，协议字段 fatherid。

        Returns:
            CreateFormResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/create_form",
            json=self._checked_body(CreateFormBody, fields),
            result_processor=response_parser(CreateFormResponse),
        )

    def del_doc(self, **fields: Unpack[DelDocBody]) -> StatusResponse:
        """接口英文名：del_doc.

        该接口用于删除文档。

        doc_id 和 form_id 必须且只能提供一项。

        https://developer.work.weixin.qq.com/document/path/97735

        Args:
            **fields: DelDocBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 文档 ID，与 form_id 二选一，仅限本应用创建，协议字段 docid。
                form_id: 收集表 ID，与 doc_id 二选一，仅限本应用创建，协议字段 formid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/del_doc",
            json=self._checked_body(DelDocBody, fields, one_of=("doc_id", "form_id")),
            result_processor=response_parser(StatusResponse),
        )

    def doc_get_auth(self, **fields: Unpack[DocGetAuthBody]) -> DocGetAuthResponse:
        """接口英文名：doc_get_auth.

        该接口用于获取文档权限信息。

        https://developer.work.weixin.qq.com/document/path/97461

        Args:
            **fields: DocGetAuthBody 定义的关键字参数。
                doc_id: 必填。文档id，协议字段 docid。

        Returns:
            DocGetAuthResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/doc_get_auth",
            json=self._checked_body(DocGetAuthBody, fields),
            result_processor=response_parser(DocGetAuthResponse),
        )

    def doc_share(self, **fields: Unpack[DocShareBody]) -> DocShareResponse:
        """接口英文名：doc_share.

        该接口用于分享文档。

        doc_id 和 form_id 必须且只能提供一项。

        https://developer.work.weixin.qq.com/document/path/97733

        Args:
            **fields: DocShareBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 文档 ID，与 form_id 二选一，协议字段 docid。
                form_id: 收集表 ID，与 doc_id 二选一，协议字段 formid。

        Returns:
            DocShareResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/doc_share",
            json=self._checked_body(DocShareBody, fields, one_of=("doc_id", "form_id")),
            result_processor=response_parser(DocShareResponse),
        )

    def file_upload(self, **fields: Unpack[FileUploadBody]) -> FileUploadResponse:
        """接口英文名：file_upload.

        该接口用于上传文档文件。

        https://developer.work.weixin.qq.com/document/path/101870

        Args:
            **fields: FileUploadBody 定义的关键字参数。
                doc_id: 必填。文档id，通过创建后获得，协议字段 docid。
                file_name: 必填。文件名字（注意：文件名最多填255个字符, 英文算1个, 汉字算2个）。
                file_base64_content: 必填。Base64 编码的文件内容。

        Returns:
            FileUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/file_upload",
            json=self._checked_body(FileUploadBody, fields),
            result_processor=response_parser(FileUploadResponse),
        )

    def file_upload_finish(
        self, **fields: Unpack[FileUploadFinishBody]
    ) -> FileUploadFinishResponse:
        """接口英文名：file_upload_finish.

        该接口用于分块上传完成。

        https://developer.work.weixin.qq.com/document/path/101871

        Args:
            **fields: FileUploadFinishBody 定义的关键字参数。
                upload_key: 必填。文件上传凭证。不命中秒传时返回，作为file_upload_part参数。

        Returns:
            FileUploadFinishResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/file_upload_finish",
            json=self._checked_body(FileUploadFinishBody, fields),
            result_processor=response_parser(FileUploadFinishResponse),
        )

    def file_upload_init(
        self, **fields: Unpack[FileUploadInitBody]
    ) -> FileUploadInitResponse:
        """接口英文名：file_upload_init.

        该接口用于分块上传初始化。

        https://developer.work.weixin.qq.com/document/path/101871

        Args:
            **fields: FileUploadInitBody 定义的关键字参数。
                doc_id: 必填。文档id，通过创建后获得，协议字段 docid。
                file_name: 必填。文件名字。
                size: 必填。文件大小。最大支持20G。
                block_sha: 必填。文件分块累积sha值，按分块顺序填入数组。

        Returns:
            FileUploadInitResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/file_upload_init",
            json=self._checked_body(FileUploadInitBody, fields),
            result_processor=response_parser(FileUploadInitResponse),
        )

    def file_upload_part(self, **fields: Unpack[FileUploadPartBody]) -> StatusResponse:
        """接口英文名：file_upload_part.

        该接口用于分块上传文件。

        https://developer.work.weixin.qq.com/document/path/101871

        Args:
            **fields: FileUploadPartBody 定义的关键字参数。
                upload_key: 必填。文件上传凭证。不命中秒传时返回，作为file_upload_part参数。
                index: 必填。文件分块号。文件内容按2M分块，从1开始。
                file_base64_content: 必填。分块的文件内容base64。
                    （注意：只需要填入文件内容的Base64，
                    不需要添加任何如："data:application/x-javascript;base64" 的数据类型描述信息）。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/file_upload_part",
            json=self._checked_body(FileUploadPartBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_doc_base_info(
        self, **fields: Unpack[GetDocBaseInfoBody]
    ) -> GetDocBaseInfoResponse:
        """接口英文名：get_doc_base_info.

        该接口用于获取文档基础信息。

        https://developer.work.weixin.qq.com/document/path/97734

        Args:
            **fields: GetDocBaseInfoBody 定义的关键字参数。
                doc_id: 必填。文档docid，协议字段 docid。

        Returns:
            GetDocBaseInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/get_doc_base_info",
            json=self._checked_body(GetDocBaseInfoBody, fields),
            result_processor=response_parser(GetDocBaseInfoResponse),
        )

    def get_form_answer(
        self, **fields: Unpack[GetFormAnswerBody]
    ) -> GetFormAnswerResponse:
        """接口英文名：get_form_answer.

        该接口用于读取收集表答案。

        https://developer.work.weixin.qq.com/document/path/97819

        Args:
            **fields: GetFormAnswerBody 定义的关键字参数。
                repeated_id: 必填。操作的收集表周期id。
                answer_ids: 必填。需要拉取的答案列表，批次大小最大100。

        Returns:
            GetFormAnswerResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/get_form_answer",
            json=self._checked_body(GetFormAnswerBody, fields),
            result_processor=response_parser(GetFormAnswerResponse),
        )

    def get_form_info(self, **fields: Unpack[GetFormInfoBody]) -> GetFormInfoResponse:
        """接口英文名：get_form_info.

        该接口用于获取收集表信息。

        https://developer.work.weixin.qq.com/document/path/97817

        Args:
            **fields: GetFormInfoBody 定义的关键字参数。
                form_id: 必填。操作的收集表ID，协议字段 formid。

        Returns:
            GetFormInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/get_form_info",
            json=self._checked_body(GetFormInfoBody, fields),
            result_processor=response_parser(GetFormInfoResponse),
        )

    def get_form_statistic(
        self, **fields: Unpack[GetFormStatisticBody]
    ) -> GetFormStatisticResponse:
        """接口英文名：get_form_statistic.

        该接口用于收集表的统计信息查询。

        req_type 为 2 时，须同时提供 start_time 和 end_time。

        https://developer.work.weixin.qq.com/document/path/97818

        Args:
            **fields: GetFormStatisticBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                repeated_id: 必填。操作的收集表的repeated_id,来源于get_form_info的返回。
                req_type: 必填。请求类型 1:只获取统计结果 2:获取已提交列表 3:获取未提交列表。
                start_time: 仅 req_type 为 2 时与 end_time 一起传入，从起始日期的零时开始筛选。
                end_time: 仅 req_type 为 2 时与 start_time 一起传入，筛选至结束日期的 23:59:59。
                limit: 分页拉取时批次大小，最大10000。
                cursor: 分页拉取的游标，首次不传。

        Returns:
            GetFormStatisticResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/get_form_statistic",
            json=self._checked_body(
                GetFormStatisticBody,
                fields,
                required=("start_time", "end_time")
                if fields.get("req_type") == 2
                else (),
            ),
            result_processor=response_parser(GetFormStatisticResponse),
        )

    def image_upload(self, **fields: Unpack[ImageUploadBody]) -> ImageUploadResponse:
        """接口英文名：image_upload.

        该接口用于上传文档图片。

        https://developer.work.weixin.qq.com/document/path/99933

        Args:
            **fields: ImageUploadBody 定义的关键字参数。
                doc_id: 必填。文档ID，通过创建后获得，协议字段 docid。
                base64_content: 必填。base64之后的图片内容。

        Returns:
            ImageUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/image_upload",
            json=self._checked_body(ImageUploadBody, fields),
            result_processor=response_parser(ImageUploadResponse),
        )

    def mod_doc_join_rule(self, **fields: Unpack[ModDocJoinRuleBody]) -> StatusResponse:
        """接口英文名：mod_doc_join_rule.

        该接口用于修改文档加入规则。

        https://developer.work.weixin.qq.com/document/path/97778

        Args:
            **fields: ModDocJoinRuleBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。操作的docid，协议字段 docid。
                enable_corp_internal: 是否允许企业内成员浏览文档, 有值则覆盖。
                corp_internal_auth: 企业内成员主动查看文档后获得的权限类型 1:只读 2:读写, 有值则覆盖。
                enable_corp_external: 是否允许企业外成员浏览文档, 有值则覆盖。
                corp_external_auth: 企业外成员查看文档后获得的权限，1 只读，2 读写。
                corp_internal_approve_only_by_admin: 企业内成员加入文档是否必须由管理员审批，
                    enable_corp_internal为false时，只能为true，有值则覆盖。设置为true之前，文档需要有至少一个管理员。
                corp_external_approve_only_by_admin: 是否仅允许管理员审批企业外部的加入申请。
                ban_share_external: 是否禁止文档分享到企业外, 有值则覆盖。
                update_co_auth_list: 是否更新文档查看权限的特定部门, true时更新特定部门列表。
                co_auth_list: 需要更新文档查看权限特定部门时, 覆盖之前部门, 特别的: 列表为空则清空。
                    每项可传 type、userid、departmentid 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/mod_doc_join_rule",
            json=self._checked_body(ModDocJoinRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def mod_doc_member(self, **fields: Unpack[ModDocMemberBody]) -> StatusResponse:
        """接口英文名：mod_doc_member.

        该接口用于修改文档成员与权限。

        https://developer.work.weixin.qq.com/document/path/97781

        Args:
            **fields: ModDocMemberBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。操作的文档id，协议字段 docid。
                update_file_member_list: 更新文档成员的列表, 批次大小最大100。
                    每项可传 type、userid、departmentid 等。
                del_file_member_list: 删除的文档成员列表，批次大小最大一百。
                    每项可传 type、userid、departmentid 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/mod_doc_member",
            json=self._checked_body(ModDocMemberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def mod_doc_safty_setting(
        self, **fields: Unpack[ModDocSaftySettingBody]
    ) -> StatusResponse:
        """接口英文名：mod_doc_safty_setting.

        该接口用于修改文档安全设置。

        https://developer.work.weixin.qq.com/document/path/97782

        Args:
            **fields: ModDocSaftySettingBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。操作的文档id，协议字段 docid。
                enable_read_only_copy: 是否允许只读成员复制、下载文档，有值则覆盖，协议字段 enable_readonly_copy。
                watermark: 水印设置。可传 margin_type、show_visitor_name、show_text 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/mod_doc_safty_setting",
            json=self._checked_body(ModDocSaftySettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def modify_form(self, **fields: Unpack[ModifyFormBody]) -> StatusResponse:
        """接口英文名：modify_form.

        该接口用于编辑收集表。

        https://developer.work.weixin.qq.com/document/path/97816

        Args:
            **fields: ModifyFormBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                oper: 必填。操作类型。1：全量修改问题；2：全量修改设置。
                form_id: 必填。收集表id，协议字段 formid。
                form_info: 收集表配置。可传 form_title、form_desc、form_header 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/modify_form",
            json=self._checked_body(ModifyFormBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def rename_doc(self, **fields: Unpack[RenameDocBody]) -> StatusResponse:
        """接口英文名：rename_doc.

        该接口用于重命名文档。

        doc_id 和 form_id 必须且只能提供一项。

        https://developer.work.weixin.qq.com/document/path/97736

        Args:
            **fields: RenameDocBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                new_name: 必填。重命名后的文档名 （注意：文档名最多填255个字符, 英文算1个, 汉字算2个, 超过255个字符会被截断）。
                doc_id: 文档 ID，与 form_id 二选一，仅限本应用创建，协议字段 docid。
                form_id: 收集表 ID，与 doc_id 二选一，仅限本应用创建，协议字段 formid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/rename_doc",
            json=self._checked_body(
                RenameDocBody, fields, one_of=("doc_id", "form_id")
            ),
            result_processor=response_parser(StatusResponse),
        )
