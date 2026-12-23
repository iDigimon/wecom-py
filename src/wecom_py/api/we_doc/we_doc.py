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
            **fields: CreateDocBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_type、doc_name。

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
            **fields: CreateFormBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 form_info。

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

        doc_id 和 form_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/97735

        Args:
            **fields: DelDocBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/del_doc",
            json=self._checked_body(DelDocBody, fields, any_of=("doc_id", "form_id")),
            result_processor=response_parser(StatusResponse),
        )

    def doc_get_auth(self, **fields: Unpack[DocGetAuthBody]) -> DocGetAuthResponse:
        """接口英文名：doc_get_auth.

        该接口用于获取文档权限信息。

        https://developer.work.weixin.qq.com/document/path/97461

        Args:
            **fields: DocGetAuthBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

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

        doc_id 和 form_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/97733

        Args:
            **fields: DocShareBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            DocShareResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/doc_share",
            json=self._checked_body(DocShareBody, fields, any_of=("doc_id", "form_id")),
            result_processor=response_parser(DocShareResponse),
        )

    def file_upload(self, **fields: Unpack[FileUploadBody]) -> FileUploadResponse:
        """接口英文名：file_upload.

        该接口用于上传文档文件。

        https://developer.work.weixin.qq.com/document/path/101870

        Args:
            **fields: FileUploadBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、file_name、file_base64_content。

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
            **fields: FileUploadFinishBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 upload_key。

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
            **fields: FileUploadInitBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、file_name、size、block_sha。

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
            **fields: FileUploadPartBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 upload_key、index、file_base64_content。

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
            **fields: GetDocBaseInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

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
            **fields: GetFormAnswerBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 repeated_id、answer_ids。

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
            **fields: GetFormInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 form_id。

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
            **fields: GetFormStatisticBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 repeated_id、req_type。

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
            **fields: ImageUploadBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id、base64_content。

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
            **fields: ModDocJoinRuleBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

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
            **fields: ModDocMemberBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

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
            **fields: ModDocSaftySettingBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 doc_id。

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
            **fields: ModifyFormBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 oper、form_id。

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

        doc_id 和 form_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/97736

        Args:
            **fields: RenameDocBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 new_name。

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
                RenameDocBody, fields, any_of=("doc_id", "form_id")
            ),
            result_processor=response_parser(StatusResponse),
        )
