"""企业应用的配置、授权与迁移接口."""

from typing_extensions import Unpack

from ...core.models import JSONValue, StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.agent.agent import (
    DeleteBody,
    GetAdminListResponse,
    GetPermissionsResponse,
    GetResponse,
    ListResponse,
    MigrateCustomizedAppBody,
    SetBody,
    SetScopeBody,
    SetScopeResponse,
)
from ...models.query import AccessTokenParams, AgentIdParams
from .. import WorkAPI


class AgentAPI(WorkAPI):
    """管理企业应用的配置、授权与迁移."""

    def claim_customized_app(
        self, **fields: Unpack[MigrateCustomizedAppBody]
    ) -> StatusResponse:
        """接口英文名：claim_customized_app.

        该接口用于将自建应用转为代开发应用或校验应用归属。

        https://developer.work.weixin.qq.com/document/path/99617

        Args:
            **fields: MigrateCustomizedAppBody 定义的关键字参数。
                suite_access_token: 必填。代开发应用模版接口调用凭证，获取方法与第三方应用凭证相同。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/claim_customized_app",
            json=self._checked_body(MigrateCustomizedAppBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除应用。

        https://developer.work.weixin.qq.com/document/path/92827

        Args:
            **fields: DeleteBody 定义的关键字参数。
                agent_id: 必填。企业应用标识，协议字段 agentid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(agentid="agent_id")
    def get(self, *, agent_id: int) -> GetResponse:
        """接口英文名：get.

        该接口用于获取指定的应用详情。

        https://developer.work.weixin.qq.com/document/path/90227

        Args:
            agent_id: 目标企业应用的 AgentID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/agent/get",
            allow_retry=True,
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def get_admin_list(self, **fields: JSONValue) -> GetAdminListResponse:
        """接口英文名：get_admin_list.

        该接口用于获取应用管理员列表。

        仅支持代开发应用或第三方应用的授权企业凭据。

        https://developer.work.weixin.qq.com/document/path/100073

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            GetAdminListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/get_admin_list",
            json=self._extension_body(fields),
            identities=("customized", "third-party"),
            result_processor=response_parser(GetAdminListResponse),
        )

    def get_permissions(self, **fields: JSONValue) -> GetPermissionsResponse:
        """接口英文名：get_permissions.

        该接口用于获取应用权限详情。

        支持代开发应用、第三方应用及获客助手组件。第三方应用和组件须使用授权企业凭据。

        https://developer.work.weixin.qq.com/document/path/99052

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            GetPermissionsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/get_permissions",
            json=self._extension_body(fields),
            identities=("customized", "third-party"),
            result_processor=response_parser(GetPermissionsResponse),
        )

    def list(self) -> ListResponse:
        """接口英文名：list.

        该接口用于获取access_token对应的应用列表。

        https://developer.work.weixin.qq.com/document/path/90227

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/agent/list",
            allow_retry=True,
            result_processor=response_parser(ListResponse),
        )

    def migrate_to_customized_app(
        self, **fields: Unpack[MigrateCustomizedAppBody]
    ) -> StatusResponse:
        """接口英文名：migrate_to_customized_app.

        该接口用于将自建应用关联到代开发应用模板。

        https://developer.work.weixin.qq.com/document/path/96072

        Args:
            **fields: MigrateCustomizedAppBody 定义的关键字参数。
                suite_access_token: 必填。代开发应用模版接口调用凭证，获取方法与第三方应用凭证相同。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/migrate_to_customized_app",
            json=self._checked_body(MigrateCustomizedAppBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set(self, **fields: Unpack[SetBody]) -> StatusResponse:
        """接口英文名：set.

        该接口用于设置当前企业凭据对应的应用。

        代开发和第三方应用不可调用。

        https://developer.work.weixin.qq.com/document/path/90228

        Args:
            **fields: SetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                report_location_flag: 0 不上报地理位置，1 在进入会话时上报。
                logo_media_id: 企业应用头像的mediaid，通过接口上传图片获得mediaid，上传后会自动裁剪成方形和圆形两个头像，
                    协议字段 logo_mediaid。
                name: 企业应用名称，长度不超过32个utf8字符。
                description: 企业应用详情，长度为4至120个utf8字符。
                redirect_domain: 企业应用可信域名。注意：域名需通过所有权校验，否则jssdk功能将受限，此时返回。
                is_report_enter: 是否上报用户进入应用事件。0：不接收；1：接收，协议字段 isreportenter。
                home_url: 应用主页url。url必须以http或者https开头（为了提高安全性，建议使用https）。
                group_id: 应用所在分组的标识，协议字段 groupid。
                order: 应用在分组中的排序值。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/set",
            unsupported=("customized", "third-party"),
            json=self._checked_body(SetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_scope(
        self, *, access_token: str, **fields: Unpack[SetScopeBody]
    ) -> SetScopeResponse:
        """接口英文名：set_scope.

        该接口用于设置授权应用可见范围。

        传入注册时取得的通讯录同步临时凭据。

        https://developer.work.weixin.qq.com/document/path/90583

        Args:
            access_token: 查询新企业注册状态返回的 contact_sync.access_token。
            **fields: SetScopeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                allow_user: 应用可见范围（成员）若未填该字段，则清空可见范围中成员列表。
                allow_party: 应用可见范围（部门）若未填该字段，则清空可见范围中部门列表。
                allow_tag: 应用可见范围（标签）若未填该字段，则清空可见范围中标签列表。

        Returns:
            SetScopeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/set_scope",
            token_param="access_token",
            identities=("provider",),
            json=self._checked_body(SetScopeBody, fields),
            credential=None,
            params=AccessTokenParams(access_token=access_token).to_payload(),
            result_processor=response_parser(SetScopeResponse),
        )
