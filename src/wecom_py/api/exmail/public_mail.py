"""企业微信 exmail.public_mail 接口."""

from typing import Optional

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.exmail.public_mail import (
    CreateBody,
    CreateResponse,
    DeleteAuthCodeBody,
    DeleteBody,
    GetAuthCodeListBody,
    GetAuthCodeListResponse,
    GetBody,
    GetResponse,
    SearchResponse,
    UpdateBody,
    UpdateResponse,
)
from ...models.query import MailSearchParams
from .. import WorkAPI


class PublicMailAPI(WorkAPI):
    """企业微信 exmail.public_mail 资源."""

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建公共邮箱。

        https://developer.work.weixin.qq.com/document/path/95511

        Args:
            **fields: CreateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 email、name。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/publicmail/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除公共邮箱。

        https://developer.work.weixin.qq.com/document/path/98001

        Args:
            **fields: DeleteBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/publicmail/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete_auth_code(self, **fields: Unpack[DeleteAuthCodeBody]) -> StatusResponse:
        """接口英文名：delete_auth_code.

        该接口用于删除客户端专用密码。

        https://developer.work.weixin.qq.com/document/path/100184

        Args:
            **fields: DeleteAuthCodeBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 id、auth_code_id。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/publicmail/delete_auth_code",
            json=self._checked_body(DeleteAuthCodeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取公共邮箱详情。

        https://developer.work.weixin.qq.com/document/path/98002

        Args:
            **fields: GetBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 id_list。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/publicmail/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    def get_auth_code_list(
        self, **fields: Unpack[GetAuthCodeListBody]
    ) -> GetAuthCodeListResponse:
        """接口英文名：get_auth_code_list.

        该接口用于获取客户端专用密码列表。

        https://developer.work.weixin.qq.com/document/path/100183

        Args:
            **fields: GetAuthCodeListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 id。

        Returns:
            GetAuthCodeListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/publicmail/get_auth_code_list",
            json=self._checked_body(GetAuthCodeListBody, fields),
            result_processor=response_parser(GetAuthCodeListResponse),
        )

    def search(self, *, fuzzy: int, email: Optional[str] = None) -> SearchResponse:
        """接口英文名：search.

        该接口用于模糊搜索公共邮箱。

        https://developer.work.weixin.qq.com/document/path/98003

        Args:
            fuzzy: 搜索模式，1 表示模糊搜索，0 表示获取全部。
            email: 用于匹配公共邮箱的邮件地址。

        Returns:
            SearchResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/exmail/publicmail/search",
            params=MailSearchParams(fuzzy=fuzzy, email=email).to_payload(),
            result_processor=response_parser(SearchResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update.

        该接口用于更新公共邮箱。

        https://developer.work.weixin.qq.com/document/path/98000

        Args:
            **fields: UpdateBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 id。

        Returns:
            UpdateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/publicmail/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(UpdateResponse),
        )
