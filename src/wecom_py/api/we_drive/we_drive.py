"""企业微信 we_drive.we_drive 接口."""

from typing_extensions import Unpack

from ...core.models import JSONValue, StatusResponse, validate_json_object
from ...core.responses import response_parser
from ...models.we_drive.we_drive import (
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
    MngCapacityResponse,
    MngProInfoResponse,
    NewSpaceInfoBody,
    NewSpaceInfoResponse,
    SpaceAclAddBody,
    SpaceAclDelBody,
    SpaceCreateBody,
    SpaceCreateResponse,
    SpaceDismissBody,
    SpaceInfoBody,
    SpaceInfoResponse,
    SpaceRenameBody,
    SpaceSettingBody,
    SpaceShareBody,
    SpaceShareResponse,
)
from .. import WorkAPI


class WeDriveAPI(WorkAPI):
    """企业微信 we_drive.we_drive 资源."""

    def file_acl_add(self, **fields: Unpack[FileAclAddBody]) -> StatusResponse:
        """接口英文名：file_acl_add.

        该接口用于新增指定人。

        https://developer.work.weixin.qq.com/document/path/93039

        Args:
            **fields: FileAclAddBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_id、auth_info。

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

        https://developer.work.weixin.qq.com/document/path/93040

        Args:
            **fields: FileAclDelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_id、auth_info。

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

        https://developer.work.weixin.qq.com/document/path/93034

        Args:
            **fields: FileCreateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_id、father_id、file_type、file_name。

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
            **fields: FileDeleteBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_id。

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

        file_id 和 selected_ticket 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/93033

        Args:
            **fields: FileDownloadBody 中的业务字段，嵌套对象使用协议字段名。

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
                FileDownloadBody, fields, any_of=("file_id", "selected_ticket")
            ),
            result_processor=self._downloads(
                response_parser(FileDownloadResponse), "download_url"
            ),
        )

    def file_info(self, **fields: Unpack[FileInfoBody]) -> FileInfoResponse:
        """接口英文名：file_info.

        该接口用于获取微盘文件信息。

        https://developer.work.weixin.qq.com/document/path/93038

        Args:
            **fields: FileInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_id。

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

    def file_list(self, **fields: Unpack[FileListBody]) -> FileListResponse:
        """接口英文名：file_list.

        该接口用于获取文件列表。

        https://developer.work.weixin.qq.com/document/path/93031

        Args:
            **fields: FileListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_id、father_id、sort_type、start、limit。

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

        https://developer.work.weixin.qq.com/document/path/93036

        Args:
            **fields: FileMoveBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 father_id、file_id。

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
            **fields: FileRenameBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_id、new_name。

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

    def file_secure_setting(
        self, **fields: Unpack[FileSecureSettingBody]
    ) -> StatusResponse:
        """接口英文名：file_secure_setting.

        该接口用于修改文件安全设置。

        https://developer.work.weixin.qq.com/document/path/97892

        Args:
            **fields: FileSecureSettingBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_id。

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

    def file_setting(self, **fields: Unpack[FileSettingBody]) -> StatusResponse:
        """接口英文名：file_setting.

        该接口用于设置微盘文件的分享权限。

        https://developer.work.weixin.qq.com/document/path/93041

        Args:
            **fields: FileSettingBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_id、auth_scope。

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

    def file_share(self, **fields: Unpack[FileShareBody]) -> FileShareResponse:
        """接口英文名：file_share.

        该接口用于获取分享链接。

        https://developer.work.weixin.qq.com/document/path/93042

        Args:
            **fields: FileShareBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_id。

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

        未使用 selected_ticket 时，须提供 space_id 和 father_id。

        https://developer.work.weixin.qq.com/document/path/93032

        Args:
            **fields: FileUploadBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_name、file_base64_content。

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
                required=("space_id", "father_id")
                if fields.get("selected_ticket") is None
                else (),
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
            **fields: FileUploadFinishBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 upload_key。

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

        https://developer.work.weixin.qq.com/document/path/98004

        Args:
            **fields: FileUploadInitBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_name、size、block_sha。

        Returns:
            FileUploadInitResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/file_upload_init",
            json=self._checked_body(FileUploadInitBody, fields),
            result_processor=response_parser(FileUploadInitResponse),
        )

    def file_upload_part(self, **fields: Unpack[FileUploadPartBody]) -> StatusResponse:
        """接口英文名：file_upload_part.

        该接口用于分块上传文件。

        https://developer.work.weixin.qq.com/document/path/98004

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
            "/cgi-bin/wedrive/file_upload_part",
            json=self._checked_body(FileUploadPartBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_file_permission(
        self, **fields: Unpack[GetFilePermissionBody]
    ) -> GetFilePermissionResponse:
        """接口英文名：get_file_permission.

        该接口用于获取文件权限信息。

        https://developer.work.weixin.qq.com/document/path/97891

        Args:
            **fields: GetFilePermissionBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 file_id。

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

    def mng_capacity(self, **fields: JSONValue) -> MngCapacityResponse:
        """接口英文名：mng_capacity.

        该接口用于获取盘容量信息。

        https://developer.work.weixin.qq.com/document/path/95856

        Args:
            **fields: 按协议拼写传入的额外 JSON 业务字段。

        Returns:
            MngCapacityResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/mng_capacity",
            json=validate_json_object(fields),
            result_processor=response_parser(MngCapacityResponse),
        )

    def mng_pro_info(self, **fields: JSONValue) -> MngProInfoResponse:
        """接口英文名：mng_pro_info.

        该接口用于获取盘专业版信息。

        https://developer.work.weixin.qq.com/document/path/95856

        Args:
            **fields: 按协议拼写传入的额外 JSON 业务字段。

        Returns:
            MngProInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/mng_pro_info",
            json=validate_json_object(fields),
            result_processor=response_parser(MngProInfoResponse),
        )

    def new_space_info(
        self, **fields: Unpack[NewSpaceInfoBody]
    ) -> NewSpaceInfoResponse:
        """接口英文名：new_space_info.

        该接口用于获取空间信息。

        https://developer.work.weixin.qq.com/document/path/97878

        Args:
            **fields: NewSpaceInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_id。

        Returns:
            NewSpaceInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/new_space_info",
            json=self._checked_body(NewSpaceInfoBody, fields),
            result_processor=response_parser(NewSpaceInfoResponse),
        )

    def space_acl_add(self, **fields: Unpack[SpaceAclAddBody]) -> StatusResponse:
        """接口英文名：space_acl_add.

        该接口用于添加成员/部门。

        https://developer.work.weixin.qq.com/document/path/93027

        Args:
            **fields: SpaceAclAddBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_id、auth_info。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/space_acl_add",
            json=self._checked_body(SpaceAclAddBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def space_acl_del(self, **fields: Unpack[SpaceAclDelBody]) -> StatusResponse:
        """接口英文名：space_acl_del.

        该接口用于移除成员/部门。

        https://developer.work.weixin.qq.com/document/path/93028

        Args:
            **fields: SpaceAclDelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_id、auth_info。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/space_acl_del",
            json=self._checked_body(SpaceAclDelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def space_create(self, **fields: Unpack[SpaceCreateBody]) -> SpaceCreateResponse:
        """接口英文名：space_create.

        该接口用于新建空间。

        https://developer.work.weixin.qq.com/document/path/93023

        Args:
            **fields: SpaceCreateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_name。

        Returns:
            SpaceCreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/space_create",
            json=self._checked_body(SpaceCreateBody, fields),
            result_processor=response_parser(SpaceCreateResponse),
        )

    def space_dismiss(self, **fields: Unpack[SpaceDismissBody]) -> StatusResponse:
        """接口英文名：space_dismiss.

        该接口用于解散空间。

        https://developer.work.weixin.qq.com/document/path/93025

        Args:
            **fields: SpaceDismissBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/space_dismiss",
            json=self._checked_body(SpaceDismissBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def space_info(self, **fields: Unpack[SpaceInfoBody]) -> SpaceInfoResponse:
        """接口英文名：space_info.

        该接口用于获取空间信息。

        https://developer.work.weixin.qq.com/document/path/93026

        Args:
            **fields: SpaceInfoBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_id。

        Returns:
            SpaceInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/space_info",
            json=self._checked_body(SpaceInfoBody, fields),
            result_processor=response_parser(SpaceInfoResponse),
        )

    def space_rename(self, **fields: Unpack[SpaceRenameBody]) -> StatusResponse:
        """接口英文名：space_rename.

        该接口用于重命名空间。

        https://developer.work.weixin.qq.com/document/path/93024

        Args:
            **fields: SpaceRenameBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_id、space_name。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/space_rename",
            json=self._checked_body(SpaceRenameBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def space_setting(self, **fields: Unpack[SpaceSettingBody]) -> StatusResponse:
        """接口英文名：space_setting.

        该接口用于修改微盘空间权限。

        https://developer.work.weixin.qq.com/document/path/93029

        Args:
            **fields: SpaceSettingBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/space_setting",
            json=self._checked_body(SpaceSettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def space_share(self, **fields: Unpack[SpaceShareBody]) -> SpaceShareResponse:
        """接口英文名：space_share.

        该接口用于获取邀请链接。

        https://developer.work.weixin.qq.com/document/path/93030

        Args:
            **fields: SpaceShareBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 space_id。

        Returns:
            SpaceShareResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/wedrive/space_share",
            json=self._checked_body(SpaceShareBody, fields),
            result_processor=response_parser(SpaceShareResponse),
        )
