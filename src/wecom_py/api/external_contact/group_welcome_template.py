"""企业微信 external_contact.group_welcome_template 接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.external_contact.group_welcome_template import (
    AddBody,
    AddResponse,
    DelBody,
    EditBody,
    GetBody,
    GetResponse,
)
from .. import WorkAPI


class GroupWelcomeTemplateAPI(WorkAPI):
    """企业微信 external_contact.group_welcome_template 资源."""

    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加入群欢迎语素材。

        https://developer.work.weixin.qq.com/document/path/92366

        Args:
            **fields: AddBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            AddResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/add",
            json=wire_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    def del_(self, **fields: Unpack[DelBody]) -> StatusResponse:
        """接口英文名：del.

        该接口用于删除入群欢迎语素材。

        https://developer.work.weixin.qq.com/document/path/92366

        Args:
            **fields: DelBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 template_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def edit(self, **fields: Unpack[EditBody]) -> StatusResponse:
        """接口英文名：edit.

        该接口用于编辑入群欢迎语素材。

        https://developer.work.weixin.qq.com/document/path/92366

        Args:
            **fields: EditBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 template_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/edit",
            json=self._checked_body(EditBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取入群欢迎语素材。

        https://developer.work.weixin.qq.com/document/path/92366

        Args:
            **fields: GetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 template_id。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/group_welcome_template/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )
