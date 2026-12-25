"""企业微信 tag 接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.query import TagIdParams
from ..models.tag import (
    AddTagUsersBody,
    CreateBody,
    CreateResponse,
    DelTagUsersBody,
    GetResponse,
    ListResponse,
    TagUsersResponse,
    UpdateBody,
)
from . import WorkAPI


class TagAPI(WorkAPI):
    """管理通讯录标签及其成员.

    普通应用只能管理自己创建的标签。通讯录同步助手和通讯录应用
    还可管理超级管理组创建的标签，具体权限由企业微信核定。
    """

    def add_tag_users(self, **fields: Unpack[AddTagUsersBody]) -> TagUsersResponse:
        """接口英文名：addtagusers.

        该接口用于增加标签成员。

        普通应用须为标签创建者，成员须在调用方的可见范围内。
        user_list 和 party_list 至少提供一个非空列表。

        https://developer.work.weixin.qq.com/document/path/90214

        Args:
            **fields: AddTagUsersBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 必填。标签ID，协议字段 tagid。
                user_list: 企业成员ID列表，注意：userlist、partylist不能同时为空，单次请求个数不超过1000，
                    协议字段 userlist。
                party_list: 企业部门ID列表，注意：userlist、partylist不能同时为空，单次请求个数不超过100，
                    协议字段 partylist。

        Returns:
            TagUsersResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/addtagusers",
            identities=(
                "self-built",
                "customized",
                "third-party",
                "downstream",
                "customized-downstream",
                "contacts",
            ),
            json=self._checked_body(
                AddTagUsersBody,
                fields,
                any_of=("user_list", "party_list"),
            ),
            result_processor=response_parser(TagUsersResponse),
        )

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建标签。标签归创建它的应用所有。

        https://developer.work.weixin.qq.com/document/path/90210

        Args:
            **fields: CreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_name: 必填。标签名称，长度限制为32个字以内（汉字或英文字母），标签名不可与其他标签重名，协议字段 tagname。
                tag_id: 标签id，非负整型，指定此参数时新增的标签会生成对应的标签id，不指定时则以目前最大的id自增，协议字段 tagid。

        Returns:
            CreateResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/create",
            identities=(
                "self-built",
                "customized",
                "third-party",
                "downstream",
                "customized-downstream",
                "contacts",
            ),
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(tagid="tag_id")
    def delete(self, *, tag_id: int) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除标签。普通应用须为标签创建者。

        https://developer.work.weixin.qq.com/document/path/90212

        Args:
            tag_id: 待操作的通讯录标签 ID。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/tag/delete",
            identities=(
                "self-built",
                "customized",
                "third-party",
                "downstream",
                "customized-downstream",
                "contacts",
            ),
            params=TagIdParams(tag_id=tag_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    def del_tag_users(self, **fields: Unpack[DelTagUsersBody]) -> TagUsersResponse:
        """接口英文名：deltagusers.

        该接口用于删除标签成员。

        普通应用须为标签创建者，成员须在调用方的可见范围内。
        user_list 和 party_list 至少提供一个非空列表。

        https://developer.work.weixin.qq.com/document/path/90215

        Args:
            **fields: DelTagUsersBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 必填。标签ID，协议字段 tagid。
                user_list: 企业成员ID列表，注意：userlist、partylist不能同时为空，单次请求长度不超过1000，
                    协议字段 userlist。
                party_list: 企业部门ID列表，注意：userlist、partylist不能同时为空，单次请求长度不超过100，
                    协议字段 partylist。

        Returns:
            TagUsersResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/deltagusers",
            identities=(
                "self-built",
                "customized",
                "third-party",
                "downstream",
                "customized-downstream",
                "contacts",
            ),
            json=self._checked_body(
                DelTagUsersBody,
                fields,
                any_of=("user_list", "party_list"),
            ),
            result_processor=response_parser(TagUsersResponse),
        )

    @renamed_keywords(tagid="tag_id")
    def get(self, *, tag_id: int) -> GetResponse:
        """接口英文名：get.

        该接口用于获取标签成员。仅返回调用方可见范围内的成员。
        第三方应用可查询自己创建的标签或可见范围内的标签。

        https://developer.work.weixin.qq.com/document/path/90213

        Args:
            tag_id: 待操作的通讯录标签 ID。

        Returns:
            GetResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/tag/get",
            identities=(
                "self-built",
                "customized",
                "third-party",
                "downstream",
                "customized-downstream",
                "contacts",
            ),
            allow_retry=True,
            params=TagIdParams(tag_id=tag_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    def list(self) -> ListResponse:
        """接口英文名：list.

        该接口用于获取标签列表。通讯录同步助手可获取企业全部标签，
        第三方应用只能获取自己创建的标签。

        https://developer.work.weixin.qq.com/document/path/90216

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/tag/list",
            identities=(
                "self-built",
                "customized",
                "third-party",
                "downstream",
                "customized-downstream",
                "contacts",
            ),
            allow_retry=True,
            result_processor=response_parser(ListResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update.

        该接口用于更新标签名称。普通应用须为标签创建者。

        https://developer.work.weixin.qq.com/document/path/90211

        Args:
            **fields: UpdateBody 定义的关键字参数。
                tag_id: 必填。标签ID，协议字段 tagid。
                tag_name: 必填。标签名称，长度限制为32个字（汉字或英文字母），标签不可与其他标签重名，协议字段 tagname。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/update",
            identities=(
                "self-built",
                "customized",
                "third-party",
                "downstream",
                "customized-downstream",
                "contacts",
            ),
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
