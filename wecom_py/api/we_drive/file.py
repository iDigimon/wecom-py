"""微盘文件、分享与访问权限接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.we_drive.file import (
    FileAclAddBody,
    FileAclDelBody,
    FileCreateBody,
    FileCreateResponse,
    FileDeleteBody,
    FileDownloadBody,
    FileDownloadResponse,
    FileInfoBody,
    FileInfoResponse,
    FileListBody,
    FileListResponse,
    FileMoveBody,
    FileMoveResponse,
    FileRenameBody,
    FileRenameResponse,
    FileSecureSettingBody,
    FileSettingBody,
    FileShareBody,
    FileShareResponse,
    FileUploadBody,
    FileUploadFinishBody,
    FileUploadFinishResponse,
    FileUploadInitBody,
    FileUploadInitResponse,
    FileUploadPartBody,
    FileUploadResponse,
    GetFilePermissionBody,
    GetFilePermissionResponse,
)
from .. import WorkAPI


class FileAPI(WorkAPI):
    """管理微盘文件、分享与访问权限."""

    def file_acl_add(self, **fields: Unpack[FileAclAddBody]) -> StatusResponse:
        """接口英文名：file_acl_add.

        该接口用于新增指定人。

        https://developer.work.weixin.qq.com/document/path/93658

        Args:
            **fields: FileAclAddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                auth_info: 必填。添加成员的信息。每项可传 type、userid、departmentid 等。
                user_id: 成员标识，协议字段 userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_acl_add",
            json=self._checked_body(FileAclAddBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def file_acl_del(self, **fields: Unpack[FileAclDelBody]) -> StatusResponse:
        """接口英文名：file_acl_del.

        该接口用于删除指定人。

        https://developer.work.weixin.qq.com/document/path/97888

        Args:
            **fields: FileAclDelBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                auth_info: 必填。被移除的成员信息。每项可传 type、userid、departmentid 等。
                user_id: 成员标识，协议字段 userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_acl_del",
            json=self._checked_body(FileAclDelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def file_create(self, **fields: Unpack[FileCreateBody]) -> FileCreateResponse:
        """接口英文名：file_create.

        该接口用于新建文件/微文档。

        https://developer.work.weixin.qq.com/document/path/97882

        Args:
            **fields: FileCreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                father_id: 必填。父目录fileid, 在根目录时为空间spaceid，协议字段 fatherid。
                file_type: 必填。文件类型, 1:文件夹 3:微文档(文档) 4:微文档(表格)。
                file_name: 必填。文件名字。
                user_id: 成员标识，协议字段 userid。

        Returns:
            FileCreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_create",
            json=self._checked_body(FileCreateBody, fields),
            result_processor=response_parser(FileCreateResponse),
        )

    def file_delete(self, **fields: Unpack[FileDeleteBody]) -> StatusResponse:
        """接口英文名：file_delete.

        该接口用于删除文件。

        https://developer.work.weixin.qq.com/document/path/93037

        Args:
            **fields: FileDeleteBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                user_id: 成员标识，协议字段 userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_delete",
            json=self._checked_body(FileDeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def file_download(self, **fields: Unpack[FileDownloadBody]) -> FileDownloadResponse:
        """接口英文名：file_download.

        该接口用于下载文件。

        file_id 和 selected_ticket 必须且只能提供一项。

        https://developer.work.weixin.qq.com/document/path/93033

        Args:
            **fields: FileDownloadBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 成员标识，协议字段 userid。
                file_id: 待下载的普通文件 ID，不支持文件夹。和 selected_ticket 至少提供一项，协议字段 fileid。
                selected_ticket: 客户端选择文件时返回的临时票据，和 file_id 至少提供一项。

        Returns:
            FileDownloadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_download",
            json=self._checked_body(
                FileDownloadBody, fields, one_of=("file_id", "selected_ticket")
            ),
            result_processor=self._downloads(
                response_parser(FileDownloadResponse), "download_url"
            ),
        )

    def file_list(self, **fields: Unpack[FileListBody]) -> FileListResponse:
        """接口英文名：file_list.

        该接口用于获取文件列表。

        https://developer.work.weixin.qq.com/document/path/93031

        Args:
            **fields: FileListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                father_id: 必填。当前目录的fileid,根目录时为空间spaceid，协议字段 fatherid。
                sort_type: 必填。列表排序方式 1:名字升序；2:名字降序；3:大小升序；4:大小降序；5:修改时间升序；6:修改时间降序。
                start: 必填。首次填0, 后续填上一次请求返回的next_start。
                limit: 必填。分批拉取最大文件数, 不超过1000。
                user_id: 成员标识，协议字段 userid。

        Returns:
            FileListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_list",
            json=self._checked_body(FileListBody, fields),
            result_processor=response_parser(FileListResponse),
        )

    def file_move(self, **fields: Unpack[FileMoveBody]) -> FileMoveResponse:
        """接口英文名：file_move.

        该接口用于移动文件。

        https://developer.work.weixin.qq.com/document/path/97884

        Args:
            **fields: FileMoveBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                father_id: 必填。当前目录的fileid,根目录时为空间spaceid，协议字段 fatherid。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                user_id: 成员标识，协议字段 userid。
                replace: 目标目录存在同名文件时，传 True 覆盖，传 False 自动重命名移入的文件。

        Returns:
            FileMoveResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_move",
            json=self._checked_body(FileMoveBody, fields),
            result_processor=response_parser(FileMoveResponse),
        )

    def file_rename(self, **fields: Unpack[FileRenameBody]) -> FileRenameResponse:
        """接口英文名：file_rename.

        该接口用于重命名文件。

        https://developer.work.weixin.qq.com/document/path/93035

        Args:
            **fields: FileRenameBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                new_name: 必填。重命名后的文件名。
                user_id: 成员标识，协议字段 userid。

        Returns:
            FileRenameResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_rename",
            json=self._checked_body(FileRenameBody, fields),
            result_processor=response_parser(FileRenameResponse),
        )

    def file_share(self, **fields: Unpack[FileShareBody]) -> FileShareResponse:
        """接口英文名：file_share.

        该接口用于获取分享链接。

        https://developer.work.weixin.qq.com/document/path/93042

        Args:
            **fields: FileShareBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                user_id: 成员标识，协议字段 userid。

        Returns:
            FileShareResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_share",
            json=self._checked_body(FileShareBody, fields),
            result_processor=response_parser(FileShareResponse),
        )

    def file_upload(self, **fields: Unpack[FileUploadBody]) -> FileUploadResponse:
        """接口英文名：file_upload.

        该接口用于上传文件。

        须在 space_id 与 father_id 的组合和 selected_ticket 之间二选一。

        https://developer.work.weixin.qq.com/document/path/93032

        Args:
            **fields: FileUploadBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_name: 必填。文件名字。
                file_base64_content: 必填。文件内容base64（注意：只需要填入文件内容的Base64，
                    不需要添加任何如："data:application/x-javascript;base64" 的数据类型描述信息）。
                user_id: 成员标识，协议字段 userid。
                space_id: 未传 selected_ticket 时必填。目标空间 ID，协议字段 spaceid。
                father_id: 未传 selected_ticket 时必填。父目录 ID，根目录使用空间 ID，协议字段 fatherid。
                selected_ticket: 客户端选择操作产生的临时票据。

        Returns:
            FileUploadResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_upload",
            json=self._checked_body(
                FileUploadBody,
                fields,
                one_of=("space_id", "selected_ticket"),
                together=("space_id", "father_id"),
            ),
            result_processor=response_parser(FileUploadResponse),
        )

    def file_upload_finish(
        self, **fields: Unpack[FileUploadFinishBody]
    ) -> FileUploadFinishResponse:
        """接口英文名：file_upload_finish.

        该接口用于分块上传完成。

        https://developer.work.weixin.qq.com/document/path/98004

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
            "/cgi-bin/wedrive/file_upload_finish",
            json=self._checked_body(FileUploadFinishBody, fields),
            result_processor=response_parser(FileUploadFinishResponse),
        )

    def file_upload_init(
        self, **fields: Unpack[FileUploadInitBody]
    ) -> FileUploadInitResponse:
        """接口英文名：file_upload_init.

        该接口用于分块上传初始化。

        须在 space_id 与 father_id 的组合和 selected_ticket 之间二选一。

        https://developer.work.weixin.qq.com/document/path/98004

        Args:
            **fields: FileUploadInitBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_name: 必填。文件名字。
                size: 必填。文件大小。最大支持20G。
                block_sha: 必填。文件分块累积sha值，按分块顺序填入数组。
                space_id: 空间spaceid，协议字段 spaceid。
                father_id: 当前目录的fileid，根目录时为空间spaceid，协议字段 fatherid。
                selected_ticket: 返回的selectedTicket。若填此参数，则不需要填`spaceid`/`fatherid`。
                skip_push_card: 文件创建完成时是否推送企业微信卡片。默认false，即默认推送卡片。

        Returns:
            FileUploadInitResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_upload_init",
            json=self._checked_body(
                FileUploadInitBody,
                fields,
                one_of=("space_id", "selected_ticket"),
                together=("space_id", "father_id"),
            ),
            result_processor=response_parser(FileUploadInitResponse),
        )

    def file_upload_part(self, **fields: Unpack[FileUploadPartBody]) -> StatusResponse:
        """接口英文名：file_upload_part.

        该接口用于分块上传文件。

        https://developer.work.weixin.qq.com/document/path/98004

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
            "/cgi-bin/wedrive/file_upload_part",
            json=self._checked_body(FileUploadPartBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_file_info(self, **fields: Unpack[FileInfoBody]) -> FileInfoResponse:
        """接口英文名：file_info.

        该接口用于获取微盘文件信息。

        https://developer.work.weixin.qq.com/document/path/93038

        Args:
            **fields: FileInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                user_id: 成员标识，协议字段 userid。

        Returns:
            FileInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_info",
            json=self._checked_body(FileInfoBody, fields),
            result_processor=response_parser(FileInfoResponse),
        )

    def get_file_permission(
        self, **fields: Unpack[GetFilePermissionBody]
    ) -> GetFilePermissionResponse:
        """接口英文名：get_file_permission.

        该接口用于获取文件权限信息。

        https://developer.work.weixin.qq.com/document/path/97891

        Args:
            **fields: GetFilePermissionBody 定义的关键字参数。
                file_id: 必填。微盘文件 ID，协议字段 fileid。

        Returns:
            GetFilePermissionResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/get_file_permission",
            json=self._checked_body(GetFilePermissionBody, fields),
            result_processor=response_parser(GetFilePermissionResponse),
        )

    def set_file_permission(self, **fields: Unpack[FileSettingBody]) -> StatusResponse:
        """接口英文名：file_setting.

        该接口用于设置微盘文件的分享权限。

        https://developer.work.weixin.qq.com/document/path/97889

        Args:
            **fields: FileSettingBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                auth_scope: 必填。1 指定人，2 企业内，3 企业外。仅有管理员时可选 4 企业内需管理员审批或 5 企业外需管理员审批。
                user_id: 成员标识，协议字段 userid。
                auth: 传 1 允许浏览和下载。专业版企业对普通文档可传 4 仅允许预览，省略则保持原权限。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_setting",
            json=self._checked_body(FileSettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_file_security(
        self, **fields: Unpack[FileSecureSettingBody]
    ) -> StatusResponse:
        """接口英文名：file_secure_setting.

        该接口用于修改文件安全设置。

        https://developer.work.weixin.qq.com/document/path/97892

        Args:
            **fields: FileSecureSettingBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                watermark: 文件水印设置。可传 margin_type、show_visitor_name、show_text 等。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_secure_setting",
            json=self._checked_body(FileSecureSettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )
