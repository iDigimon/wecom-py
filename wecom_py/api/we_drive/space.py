"""微盘空间、成员与容量接口."""

from typing_extensions import Unpack

from ...core.models import JSONValue, StatusResponse, validate_json_object
from ...core.responses import response_parser
from ...models.we_drive.space import (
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


class SpaceAPI(WorkAPI):
    """管理微盘空间、成员与容量."""

    def get_capacity(self, **fields: JSONValue) -> MngCapacityResponse:
        """接口英文名：mng_capacity.

        该接口用于获取盘容量信息。

        https://developer.work.weixin.qq.com/document/path/95856

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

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

    def get_new_space_info(
        self, **fields: Unpack[NewSpaceInfoBody]
    ) -> NewSpaceInfoResponse:
        """接口英文名：new_space_info.

        该接口用于获取微盘空间成员、权限及安全设置。

        https://developer.work.weixin.qq.com/document/path/97878

        Args:
            **fields: NewSpaceInfoBody 定义的关键字参数。
                space_id: 必填。空间spaceid，协议字段 spaceid。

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

    def get_pro_info(self, **fields: JSONValue) -> MngProInfoResponse:
        """接口英文名：mng_pro_info.

        该接口用于获取盘专业版信息。

        https://developer.work.weixin.qq.com/document/path/95856

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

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

    def get_space_info(self, **fields: Unpack[SpaceInfoBody]) -> SpaceInfoResponse:
        """接口英文名：space_info.

        该接口用于查询微盘空间信息及成员权限。

        https://developer.work.weixin.qq.com/document/path/93026

        Args:
            **fields: SpaceInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                user_id: 成员标识，协议字段 userid。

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

    def set_space_permission(
        self, **fields: Unpack[SpaceSettingBody]
    ) -> StatusResponse:
        """接口英文名：space_setting.

        该接口用于修改微盘空间权限。

        https://developer.work.weixin.qq.com/document/path/93029

        Args:
            **fields: SpaceSettingBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                user_id: 成员标识，协议字段 userid。
                enable_watermark: 是否启用水印。仅专业版企业可设置，省略则保持原设置。
                add_member_only_admin: 是否仅允许管理员增减空间成员和修改文件分享设置，省略则保持原设置。
                enable_share_url: 是否启用成员邀请链接，省略则保持原设置。
                share_url_no_approve: 是否允许通过链接免审批加入空间，省略则保持原设置。
                share_url_no_approve_default_auth: 邀请链接默认权限。
                    1:仅浏览（可下载）2:可编辑 4:可预览（仅专业版企业可设置）；如果不填充此字段为保持原有状态。
                ban_share_external: 是否禁止分享到企业外部。
                default_file_scope: 空间中文件的默认访问范围。
                enable_confidential_mode: 是否开启保密模式。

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

    def space_acl_add(self, **fields: Unpack[SpaceAclAddBody]) -> StatusResponse:
        """接口英文名：space_acl_add.

        该接口用于添加成员/部门。

        https://developer.work.weixin.qq.com/document/path/93027

        Args:
            **fields: SpaceAclAddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                auth_info: 必填。被添加的空间成员信息。每项可传 type、userid、departmentid 等。
                user_id: 成员标识，协议字段 userid。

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
            **fields: SpaceAclDelBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                auth_info: 必填。被移除的空间成员信息。每项可传 type、userid、departmentid 等。
                user_id: 成员标识，协议字段 userid。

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
            **fields: SpaceCreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_name: 必填。空间标题。
                user_id: 成员标识，协议字段 userid。
                auth_info: 空间其他成员信息。每项可传 type、userid、departmentid 等。
                space_sub_type: 微盘空间的子类型。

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
            **fields: SpaceDismissBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                user_id: 成员标识，协议字段 userid。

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

    def space_rename(self, **fields: Unpack[SpaceRenameBody]) -> StatusResponse:
        """接口英文名：space_rename.

        该接口用于重命名空间。

        https://developer.work.weixin.qq.com/document/path/93024

        Args:
            **fields: SpaceRenameBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                space_name: 必填。重命名后的空间名。
                user_id: 成员标识，协议字段 userid。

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

    def space_share(self, **fields: Unpack[SpaceShareBody]) -> SpaceShareResponse:
        """接口英文名：space_share.

        该接口用于获取邀请链接。

        https://developer.work.weixin.qq.com/document/path/93030

        Args:
            **fields: SpaceShareBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                user_id: 成员标识，协议字段 userid。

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
