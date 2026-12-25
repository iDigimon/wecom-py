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
    _check_create,
    _check_update,
)
from ...models.query import MailSearchParams
from .. import WorkAPI


class PublicMailAPI(WorkAPI):
    """企业微信 exmail.public_mail 资源."""

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建公共邮箱。

        须指定至少一类成员。

        https://developer.work.weixin.qq.com/document/path/95511

        Args:
            **fields: CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                email: 必填。公共邮箱地址。
                name: 必填。公共邮箱名称，不多于64个字符或32个汉字，不得与其他公共邮箱重名。
                user_id_list: 有权限使用公共邮箱的成员列表。
                    userid_list、department_list、taglist不能同时为空，协议字段 userid_list。
                department_list: 有权限使用公共邮箱的列表。
                tag_list: 有权限使用公共邮箱的列表。
                create_auth_code: 是否创建客户端专用密码，0表示否，1表示是，默认0。
                    客户端专用密码只会显示一次，请在客户端中输入该密码进行验证，每次生成的密码皆可使用，请勿告诉他人。
                auth_code_info: 公共邮箱授权码配置。可传 remark。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/publicmail/create",
            json=self._checked_body(
                CreateBody,
                fields,
                check=_check_create,
            ),
            result_processor=response_parser(CreateResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除公共邮箱。

        https://developer.work.weixin.qq.com/document/path/98001

        Args:
            **fields: DeleteBody 定义的关键字参数。
                id: 必填。公共邮箱ID。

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
            **fields: DeleteAuthCodeBody 定义的关键字参数。
                id: 必填。公共邮箱ID。
                auth_code_id: 必填。客户端专用密码ID。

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
            **fields: GetBody 定义的关键字参数。
                id_list: 必填。公共邮箱ID列表。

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
            **fields: GetAuthCodeListBody 定义的关键字参数。
                id: 必填。公共邮箱ID。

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
            allow_retry=True,
            params=MailSearchParams(fuzzy=fuzzy, email=email).to_payload(),
            result_processor=response_parser(SearchResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> UpdateResponse:
        """接口英文名：update.

        该接口用于更新公共邮箱。

        不能同时清空所有成员。

        https://developer.work.weixin.qq.com/document/path/98000

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                id: 必填。公共邮箱ID。
                name: 公共邮箱名称，不多于64个字符或32个汉字，不得与其他公共邮箱重名。
                user_id_list: 有权限使用公共邮箱的成员列表，不传则不变，传空为清空。
                    userid_list、department_list、tag_list不能同时为空（使用成员不允许全部清空），
                    协议字段 userid_list。
                department_list: 有权限使用公共邮箱的部门列表，不传则不变，传空为清空。
                tag_list: 有权限使用公共邮箱的标签列表，不传则不变，传空为清空。
                alias_list: 邮箱别名。长度6~64个字节，且为有效的企业邮箱格式。企业内必须唯一，最多可设置5个别名。更新时为覆盖式更新。
                    传空结构或传空数组会清空当前邮箱别名。
                create_auth_code: 是否为公共邮箱创建授权码。
                auth_code_info: 公共邮箱授权码配置。可传 remark。

        Returns:
            UpdateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/publicmail/update",
            json=self._checked_body(
                UpdateBody,
                fields,
                check=_check_update,
            ),
            result_processor=response_parser(UpdateResponse),
        )
