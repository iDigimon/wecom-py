"""企业微信 doc_data 接口."""

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.models import JSONValue, validate_json_object
from ..core.responses import response_parser
from ..models.doc_data import (
    GetAuthInfoResponse,
    GetAuthUserListBody,
    GetAuthUserListResponse,
)
from . import WorkAPI


class DocDataAPI(WorkAPI):
    """企业微信 doc_data 资源."""

    def get_auth_info(self, **fields: JSONValue) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info.

        该接口用于获取文件内容存档授权信息。

        自建应用、代开发应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/101488

        Args:
            **fields: 按协议拼写传入的额外 JSON 业务字段。

        Returns:
            GetAuthInfoResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/docdata/get_auth_info",
            json=validate_json_object(fields),
            unsupported=("self-built", "customized"),
            result_processor=response_parser(GetAuthInfoResponse),
        )

    def get_auth_user_list(
        self, **fields: Unpack[GetAuthUserListBody]
    ) -> GetAuthUserListResponse:
        """接口英文名：get_auth_user_list.

        该接口用于获取文件内容存档授权成员列表。

        https://developer.work.weixin.qq.com/document/path/101873

        Args:
            **fields: GetAuthUserListBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            GetAuthUserListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/docdata/get_auth_user_list",
            json=wire_body(GetAuthUserListBody, fields),
            result_processor=response_parser(GetAuthUserListResponse),
        )
