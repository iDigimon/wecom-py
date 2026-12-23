"""企业微信 agent 接口."""

from typing_extensions import Unpack

from ..core.models import JSONValue, StatusResponse, validate_json_object
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.agent import (
    BatchSetWorkbenchDataBody,
    DeleteBody,
    GetAdminListResponse,
    GetPermissionsResponse,
    GetResponse,
    GetWorkbenchDataBody,
    GetWorkbenchDataResponse,
    GetWorkbenchTemplateBody,
    GetWorkbenchTemplateResponse,
    ListGroupResponse,
    ListResponse,
    MigrateCustomizedAppBody,
    ReplaceGroupBody,
    SetBody,
    SetScopeBody,
    SetScopeResponse,
    SetWorkbenchDataBody,
    SetWorkbenchTemplateBody,
)
from ..models.query import AccessTokenParams, AgentIdParams
from . import WorkAPI


class AgentAPI(WorkAPI):
    """企业微信 agent 资源."""

    def batch_set_workbench_data(
        self, **fields: Unpack[BatchSetWorkbenchDataBody]
    ) -> StatusResponse:
        """接口英文名：batch_set_workbench_data.

        该接口用于批量设置应用在用户工作台展示的数据。

        https://developer.work.weixin.qq.com/document/path/92535

        Args:
            **fields: BatchSetWorkbenchDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 agent_id、user_id_list、data。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/batch_set_workbench_data",
            json=self._checked_body(BatchSetWorkbenchDataBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def claim_customized_app(
        self, **fields: Unpack[MigrateCustomizedAppBody]
    ) -> StatusResponse:
        """接口英文名：claim_customized_app.

        该接口用于自建应用迁移成代开发应用。

        https://developer.work.weixin.qq.com/document/path/99617

        Args:
            **fields: MigrateCustomizedAppBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 suite_access_token。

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
            **fields: DeleteBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 agent_id。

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
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def get_admin_list(self, **fields: JSONValue) -> GetAdminListResponse:
        """接口英文名：get_admin_list.

        该接口用于获取应用管理员列表。

        https://developer.work.weixin.qq.com/document/path/100073

        Args:
            **fields: 按协议拼写传入的额外 JSON 业务字段。

        Returns:
            GetAdminListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/get_admin_list",
            json=validate_json_object(fields),
            result_processor=response_parser(GetAdminListResponse),
        )

    def get_permissions(self, **fields: JSONValue) -> GetPermissionsResponse:
        """接口英文名：get_permissions.

        该接口用于获取应用权限详情。

        https://developer.work.weixin.qq.com/document/path/99052

        Args:
            **fields: 按协议拼写传入的额外 JSON 业务字段。

        Returns:
            GetPermissionsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/get_permissions",
            json=validate_json_object(fields),
            result_processor=response_parser(GetPermissionsResponse),
        )

    def get_workbench_data(
        self, **fields: Unpack[GetWorkbenchDataBody]
    ) -> GetWorkbenchDataResponse:
        """接口英文名：get_workbench_data.

        该接口用于获取应用在用户工作台展示的数据。

        https://developer.work.weixin.qq.com/document/path/92535

        Args:
            **fields: GetWorkbenchDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 agent_id、user_id。

        Returns:
            GetWorkbenchDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/get_workbench_data",
            json=self._checked_body(GetWorkbenchDataBody, fields),
            result_processor=response_parser(GetWorkbenchDataResponse),
        )

    def get_workbench_template(
        self, **fields: Unpack[GetWorkbenchTemplateBody]
    ) -> GetWorkbenchTemplateResponse:
        """接口英文名：get_workbench_template.

        该接口用于获取应用在工作台展示的模版。

        https://developer.work.weixin.qq.com/document/path/92535

        Args:
            **fields: GetWorkbenchTemplateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 agent_id。

        Returns:
            GetWorkbenchTemplateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/get_workbench_template",
            json=self._checked_body(GetWorkbenchTemplateBody, fields),
            result_processor=response_parser(GetWorkbenchTemplateResponse),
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
            result_processor=response_parser(ListResponse),
        )

    def list_group(self) -> ListGroupResponse:
        """接口英文名：list_group.

        该接口用于获取企业应用分组列表。

        https://developer.work.weixin.qq.com/document/path/92820

        Returns:
            ListGroupResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/agent/list_group",
            result_processor=response_parser(ListGroupResponse),
        )

    def migrate_to_customized_app(
        self, **fields: Unpack[MigrateCustomizedAppBody]
    ) -> StatusResponse:
        """接口英文名：migrate_to_customized_app.

        该接口用于自建应用迁移成代开发自建应用。

        https://developer.work.weixin.qq.com/document/path/96072

        Args:
            **fields: MigrateCustomizedAppBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 suite_access_token。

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

    def replace_group(self, **fields: Unpack[ReplaceGroupBody]) -> StatusResponse:
        """接口英文名：replace_group.

        该接口用于批量设置分组。

        未指定 reset=True 时，须提供 group_list。

        https://developer.work.weixin.qq.com/document/path/92820

        Args:
            **fields: ReplaceGroupBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/replace_group",
            json=self._checked_body(
                ReplaceGroupBody,
                fields,
                required=() if fields.get("reset") else ("group_list",),
            ),
            result_processor=response_parser(StatusResponse),
        )

    def set(self, **fields: Unpack[SetBody]) -> StatusResponse:
        """接口英文名：set.

        该接口用于设置当前企业凭据对应的应用。

        代开发和第三方应用不可调用。

        https://developer.work.weixin.qq.com/document/path/90228

        Args:
            **fields: SetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 agent_id。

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
            **fields: SetScopeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 agent_id。

        Returns:
            SetScopeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/set_scope",
            json=self._checked_body(SetScopeBody, fields),
            credential=None,
            params=AccessTokenParams(access_token=access_token).to_payload(),
            result_processor=response_parser(SetScopeResponse),
        )

    def set_workbench_data(
        self, **fields: Unpack[SetWorkbenchDataBody]
    ) -> StatusResponse:
        """接口英文名：set_workbench_data.

        该接口用于设置应用在用户工作台展示的数据。

        https://developer.work.weixin.qq.com/document/path/92535

        Args:
            **fields: SetWorkbenchDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 agent_id、user_id、type。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/set_workbench_data",
            json=self._checked_body(SetWorkbenchDataBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def set_workbench_template(
        self, **fields: Unpack[SetWorkbenchTemplateBody]
    ) -> StatusResponse:
        """接口英文名：set_workbench_template.

        该接口用于设置应用在工作台展示的模版。

        https://developer.work.weixin.qq.com/document/path/92535

        Args:
            **fields: SetWorkbenchTemplateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 agent_id、type。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/set_workbench_template",
            json=self._checked_body(SetWorkbenchTemplateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
