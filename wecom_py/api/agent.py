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

        data 须包含 type 和对应的同名内容对象。

        https://developer.work.weixin.qq.com/document/path/92535

        Args:
            **fields: BatchSetWorkbenchDataBody 定义的关键字参数。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                user_id_list: 必填。需要设置的用户userid列表，最多1000个，协议字段 userid_list。
                data: 必填。工作台数据。须设置 type 和对应的同名内容对象。须含 type。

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
            params=AgentIdParams(agent_id=agent_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def get_admin_list(self, **fields: JSONValue) -> GetAdminListResponse:
        """接口英文名：get_admin_list.

        该接口用于获取应用管理员列表。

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
            json=validate_json_object(fields),
            result_processor=response_parser(GetAdminListResponse),
        )

    def get_permissions(self, **fields: JSONValue) -> GetPermissionsResponse:
        """接口英文名：get_permissions.

        该接口用于获取应用权限详情。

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
            json=validate_json_object(fields),
            result_processor=response_parser(GetPermissionsResponse),
        )

    @renamed_keywords(userid="user_id")
    def get_workbench_data(
        self, **fields: Unpack[GetWorkbenchDataBody]
    ) -> GetWorkbenchDataResponse:
        """接口英文名：get_workbench_data.

        该接口用于获取应用在用户工作台展示的数据。

        https://developer.work.weixin.qq.com/document/path/92535

        Args:
            **fields: GetWorkbenchDataBody 定义的关键字参数。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                user_id: 必填。成员标识，协议字段 useridt。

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
            **fields: GetWorkbenchTemplateBody 定义的关键字参数。
                agent_id: 必填。企业应用标识，协议字段 agentid。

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

    def replace_group(self, **fields: Unpack[ReplaceGroupBody]) -> StatusResponse:
        """接口英文名：replace_group.

        该接口用于批量设置分组。

        未指定 reset=True 时，须提供 group_list。

        https://developer.work.weixin.qq.com/document/path/92820

        Args:
            **fields: ReplaceGroupBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                reset: 传 True 恢复默认分组排序，传 False 或省略时须提供 group_list。
                group_list: 完整的应用分组列表。传空列表删除所有分组，协议字段 grouplist。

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

        须提供 type 对应的内容，keydata 类型使用 key_data。

        https://developer.work.weixin.qq.com/document/path/92535

        Args:
            **fields: SetWorkbenchDataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                user_id: 必填。成员标识，协议字段 userid。
                type: 必填。目前支持 "keydata"、 "image"、 "list" 、"webview"。
                key_data: type 为 "keydata" 时必填，协议字段 keydata。须含 items。
                image: type 为 "image" 时必填。展示图片及跳转目标。须含 url。
                list: type 为 "list" 时必填。展示列表及各行的跳转目标。须含 items。
                webview: type 为 "webview" 时必填。展示网页及点击行为。须含 url。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/agent/set_workbench_data",
            json=self._checked_body(SetWorkbenchDataBody, fields, content_key="type"),
            result_processor=response_parser(StatusResponse),
        )

    def set_workbench_template(
        self, **fields: Unpack[SetWorkbenchTemplateBody]
    ) -> StatusResponse:
        """接口英文名：set_workbench_template.

        该接口用于设置应用在工作台展示的模版。

        https://developer.work.weixin.qq.com/document/path/92535

        Args:
            **fields: SetWorkbenchTemplateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                agent_id: 必填。企业应用标识，协议字段 agentid。
                type: 必填。模板类型。传 "normal" 恢复普通展示模式。
                key_data: type 为 "keydata" 时的默认关键数据，协议字段 keydata。须含 items。
                image: type 为 "image" 时的默认图片和跳转链接。须含 url。
                list: type 为 "list" 时的默认展示列表。须含 items。
                webview: type 为 "webview" 时的默认展示网页。须含 url。
                replace_user_data: 传 True 覆盖所有成员的工作台数据，默认 False。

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
