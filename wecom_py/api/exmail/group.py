"""企业微信 exmail.group 接口."""

from typing import Optional

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.exmail.group import (
    CreateBody,
    DeleteBody,
    GetResponse,
    SearchResponse,
    UpdateBody,
    _check_create,
    _check_update,
)
from ...models.query import GroupIdParams, MailGroupSearchParams
from .. import WorkAPI


class GroupAPI(WorkAPI):
    """企业微信 exmail.group 资源."""

    def create(self, **fields: Unpack[CreateBody]) -> StatusResponse:
        """接口英文名：create.

        该接口用于创建邮件群组。

        须指定至少一类成员。allow_type 为 3 时须指定自定义范围，为 0、1、2 时禁止指定。

        https://developer.work.weixin.qq.com/document/path/95510

        Args:
            **fields: CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                group_id: 必填。邮件群组ID，邮箱格式，协议字段 groupid。
                group_name: 必填。邮件群组名称，不能与其他群组重名，长度限定200字节，协议字段 groupname。
                email_list: 邮件组包含的邮箱地址。
                tag_list: 邮件群组包含的标签 ID。
                department_list: 邮件群组包含的部门 ID。
                group_list: 群组内包含的群组邮箱。
                allow_type: 群组使用权限，0 企业成员，1 任何人，2 组内成员，3 自定义成员。
                allow_email_list: 允许使用群组群发的成员邮箱地址，读取成员的字段，协议字段 allow_emaillist。
                allow_department_list: 允许使用群组群发的部门ID，协议字段 allow_departmentlist。
                allow_tag_list: 允许使用群组群发的标签ID，协议字段 allow_taglist。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/group/create",
            json=self._checked_body(
                CreateBody,
                fields,
                check=_check_create,
            ),
            result_processor=response_parser(StatusResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除邮件群组。

        https://developer.work.weixin.qq.com/document/path/97996

        Args:
            **fields: DeleteBody 定义的关键字参数。
                group_id: 必填。邮件群组ID，邮箱格式，协议字段 groupid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/group/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(groupid="group_id")
    def get(self, *, group_id: str) -> GetResponse:
        """接口英文名：get.

        该接口用于获取邮件群组详情。

        https://developer.work.weixin.qq.com/document/path/97997

        Args:
            group_id: 邮件群组的邮箱地址，用作群组 ID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/exmail/group/get",
            allow_retry=True,
            params=GroupIdParams(group_id=group_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    @renamed_keywords(groupid="group_id")
    def search(self, *, fuzzy: int, group_id: Optional[str] = None) -> SearchResponse:
        """接口英文名：search.

        该接口用于模糊搜索邮件群组。

        https://developer.work.weixin.qq.com/document/path/97998

        Args:
            fuzzy: 搜索模式，1 表示模糊搜索，0 表示获取全部。
            group_id: 模糊搜索邮件群组时用于匹配邮箱地址的搜索词。

        Returns:
            SearchResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/exmail/group/search",
            allow_retry=True,
            params=MailGroupSearchParams(fuzzy=fuzzy, group_id=group_id).to_payload(),
            result_processor=response_parser(SearchResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新邮件群组。

        不能同时清空所有成员。allow_type 为 3 时须指定自定义范围，为 0、1、2 时禁止指定。

        https://developer.work.weixin.qq.com/document/path/97995

        Args:
            **fields: UpdateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                group_id: 必填。邮件群组ID，邮箱格式，协议字段 groupid。
                group_name: 邮件群组名称，不能与其他群组重名，长度限定200字节，协议字段 groupname。
                email_list: 群组内成员邮箱地址，读取成员的字段，不传则不变，传空则清空。
                    成员由email_list，group_list，department_list，tag_list共同组成，不允许全部清空。
                tag_list: 群组内包含的，不传则不变，传空为清空。
                department_list: 群组内包含的，不传则不变，传空为清空。
                group_list: 群组内包含的群组邮箱ID，不传则不变，传空为清空。
                allow_type: 群组使用权限，0 企业成员，1 任何人，2 组内成员，3 自定义成员。
                allow_email_list: 允许使用群组群发的成员邮箱地址，不传则不变，传空为清空，协议字段 allow_emaillist。
                allow_department_list: 允许使用群组群发的部门ID，不传则不变，传空为清空，
                    协议字段 allow_departmentlist。
                allow_tag_list: 允许使用群组群发的标签ID，不传则不变，传空为清空，协议字段 allow_taglist。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/group/update",
            json=self._checked_body(
                UpdateBody,
                fields,
                check=_check_update,
            ),
            result_processor=response_parser(StatusResponse),
        )
