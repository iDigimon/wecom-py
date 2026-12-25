"""文档内容、成员与权限接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.we_doc.document import (
    BatchUpdateBody,
    CreateDocBody,
    CreateDocResponse,
    DelDocBody,
    DocGetAuthBody,
    DocGetAuthResponse,
    DocShareBody,
    DocShareResponse,
    GetBody,
    GetDocBaseInfoBody,
    GetDocBaseInfoResponse,
    GetResponse,
    ModDocJoinRuleBody,
    ModDocMemberBody,
    ModDocSaftySettingBody,
    RenameDocBody,
)
from .. import WorkAPI


class DocumentAPI(WorkAPI):
    """管理文档内容、成员与权限."""

    def batch_update(self, **fields: Unpack[BatchUpdateBody]) -> StatusResponse:
        """接口英文名：batch_update.

        该接口用于编辑文档内容。

        使用 version 指定所编辑的文档版本。

        https://developer.work.weixin.qq.com/document/path/97626

        Args:
            **fields: BatchUpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                requests: 必填。按顺序执行的编辑操作，
                    例如 [{"insert_text": {"location": {"index": 1}, "text": "你好"}}]。
                version: 操作的文档版本, 该参数可以通过获取文档内容接口获得。操作后文档版本将更新一版。
                    要更新的文档版本与最新文档版本相差不能超过100个。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        if "verison" in fields:
            raise ValueError("Use version for this operation")
        return self._request(
            "POST",
            "/cgi-bin/wedoc/document/batch_update",
            json=self._checked_body(BatchUpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )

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
        body = self._checked_body(CreateDocBody, fields)
        if "spaceid" in body and not str(body.get("fatherid", "")).strip():
            raise ValueError("A document in a space requires father_id")
        return self._request(
            "POST",
            "/cgi-bin/wedoc/create_doc",
            json=body,
            result_processor=response_parser(CreateDocResponse),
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

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取文档数据。

        https://developer.work.weixin.qq.com/document/path/101161

        Args:
            **fields: GetBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedoc/document/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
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
