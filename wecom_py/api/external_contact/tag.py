"""企业和规则组的客户标签接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.external_contact.tag import (
    AddCorpTagBody,
    AddCorpTagResponse,
    AddStrategyTagBody,
    AddStrategyTagResponse,
    DelCorpTagBody,
    DelStrategyTagBody,
    EditCorpTagBody,
    EditStrategyTagBody,
    GetCorpTagListBody,
    GetCorpTagListResponse,
    GetStrategyTagListBody,
    GetStrategyTagListResponse,
    MarkTagBody,
)
from .. import WorkAPI


class TagAPI(WorkAPI):
    """管理企业和规则组的客户标签."""

    def add_corp_tag(self, **fields: Unpack[AddCorpTagBody]) -> AddCorpTagResponse:
        """接口英文名：add_corp_tag.

        该接口用于添加企业客户或班级标签。

        https://developer.work.weixin.qq.com/document/path/92305
        https://developer.work.weixin.qq.com/document/path/92117

        Args:
            **fields: AddCorpTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                group_id: 标签组id。
                group_name: 标签组名称，最长为30个字符。
                order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
                tag: 客户标签信息。每项须含 name。
                agent_id: 企业应用标识，协议字段 agentid。

        Returns:
            AddCorpTagResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_corp_tag",
            json=wire_body(AddCorpTagBody, fields),
            result_processor=response_parser(AddCorpTagResponse),
        )

    def add_strategy_tag(
        self, **fields: Unpack[AddStrategyTagBody]
    ) -> AddStrategyTagResponse:
        """接口英文名：add_strategy_tag.

        该接口用于为指定规则组创建企业客户标签。

        https://developer.work.weixin.qq.com/document/path/94882

        Args:
            **fields: AddStrategyTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                strategy_id: 必填。规则组id。
                group_id: 要添加标签的已有标签组 ID。指定后忽略 group_name 和标签组的 order。
                group_name: 标签组名称，最长为30个字符。
                order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
                tag: 客户标签信息。每项须含 name。

        Returns:
            AddStrategyTagResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_strategy_tag",
            json=self._checked_body(AddStrategyTagBody, fields),
            result_processor=response_parser(AddStrategyTagResponse),
        )

    def del_corp_tag(self, **fields: Unpack[DelCorpTagBody]) -> StatusResponse:
        """接口英文名：del_corp_tag.

        该接口用于删除企业客户或班级标签。

        tag_id 和 group_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/92305
        https://developer.work.weixin.qq.com/document/path/92117

        Args:
            **fields: DelCorpTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 要删除的标签 ID 列表。
                group_id: 要删除的标签组 ID 列表。
                agent_id: 企业应用标识，协议字段 agentid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_corp_tag",
            json=self._checked_body(
                DelCorpTagBody, fields, any_of=("tag_id", "group_id")
            ),
            result_processor=response_parser(StatusResponse),
        )

    def del_strategy_tag(self, **fields: Unpack[DelStrategyTagBody]) -> StatusResponse:
        """接口英文名：del_strategy_tag.

        该接口用于删除指定规则组下的企业客户标签。

        tag_id 和 group_id 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/94882

        Args:
            **fields: DelStrategyTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 要删除的标签 ID 列表。
                group_id: 要删除的标签组 ID 列表。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/del_strategy_tag",
            json=self._checked_body(
                DelStrategyTagBody, fields, any_of=("tag_id", "group_id")
            ),
            result_processor=response_parser(StatusResponse),
        )

    def edit_corp_tag(self, **fields: Unpack[EditCorpTagBody]) -> StatusResponse:
        """接口英文名：edit_corp_tag.

        该接口用于编辑企业客户或班级标签。

        https://developer.work.weixin.qq.com/document/path/92305
        https://developer.work.weixin.qq.com/document/path/92117

        Args:
            **fields: EditCorpTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                id: 必填。标签或标签组的id列表。
                name: 新的标签或标签组名称，最长为30个字符。
                order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。
                agent_id: 企业应用标识，协议字段 agentid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/edit_corp_tag",
            json=self._checked_body(EditCorpTagBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def edit_strategy_tag(
        self, **fields: Unpack[EditStrategyTagBody]
    ) -> StatusResponse:
        """接口英文名：edit_strategy_tag.

        该接口用于编辑指定规则组下的企业客户标签。

        https://developer.work.weixin.qq.com/document/path/94882

        Args:
            **fields: EditStrategyTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                id: 必填。标签或标签组的id。
                name: 新的标签或标签组名称，最长为30个字符。
                order: 标签组次序值。order值大的排序靠前。有效的值范围是[0, 2^32)。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/edit_strategy_tag",
            json=self._checked_body(EditStrategyTagBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_corp_tag_list(
        self, **fields: Unpack[GetCorpTagListBody]
    ) -> GetCorpTagListResponse:
        """接口英文名：get_corp_tag_list.

        该接口用于获取企业客户或班级标签库。

        https://developer.work.weixin.qq.com/document/path/92305
        https://developer.work.weixin.qq.com/document/path/92117

        Args:
            **fields: GetCorpTagListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                tag_id: 要查询的标签 ID 列表。未指定筛选条件时返回全部标签。
                group_id: 仅企业客户标签支持。按标签组 ID 列表筛选，传入后忽略 tag_id。

        Returns:
            GetCorpTagListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_corp_tag_list",
            json=wire_body(GetCorpTagListBody, fields),
            result_processor=response_parser(GetCorpTagListResponse),
        )

    def get_strategy_tag_list(
        self, **fields: Unpack[GetStrategyTagListBody]
    ) -> GetStrategyTagListResponse:
        """接口英文名：get_strategy_tag_list.

        该接口用于获取指定规则组下的企业客户标签。

        https://developer.work.weixin.qq.com/document/path/94882

        Args:
            **fields: GetStrategyTagListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                strategy_id: 规则组id。
                tag_id: 要查询的标签id。
                group_id: 要查询的标签组id，返回该标签组以及其下的所有标签信息。

        Returns:
            GetStrategyTagListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_strategy_tag_list",
            json=wire_body(GetStrategyTagListBody, fields),
            result_processor=response_parser(GetStrategyTagListResponse),
        )

    def mark_tag(self, **fields: Unpack[MarkTagBody]) -> StatusResponse:
        """接口英文名：mark_tag.

        该接口用于编辑客户企业标签。

        https://developer.work.weixin.qq.com/document/path/92118

        Args:
            **fields: MarkTagBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                external_user_id: 必填。外部联系人userid，协议字段 external_userid。
                add_tag: 要标记的标签列表。
                remove_tag: 要移除的标签列表。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/mark_tag",
            json=self._checked_body(MarkTagBody, fields),
            result_processor=response_parser(StatusResponse),
        )
