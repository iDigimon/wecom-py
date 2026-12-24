"""应用工作台模板与展示数据接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.agent.workbench import (
    BatchSetWorkbenchDataBody,
    GetWorkbenchDataBody,
    GetWorkbenchDataResponse,
    GetWorkbenchTemplateBody,
    GetWorkbenchTemplateResponse,
    SetWorkbenchDataBody,
    SetWorkbenchTemplateBody,
)
from .. import WorkAPI


class WorkbenchAPI(WorkAPI):
    """管理应用工作台模板与展示数据."""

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
