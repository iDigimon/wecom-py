"""企业微信 kf.servicer 接口."""

from typing_extensions import Unpack

from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.kf.servicer import (
    AddBody,
    AddResponse,
    DelBody,
    DelResponse,
    ListResponse,
)
from ...models.query import OpenKfIdParams
from .. import WorkAPI


class ServicerAPI(WorkAPI):
    """企业微信 kf.servicer 资源."""

    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加接待人员。

        user_id_list 和 department_id_list 至少提供一个非空列表。

        https://developer.work.weixin.qq.com/document/path/94646

        Args:
            **fields: AddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                user_id_list: 接待人员userid列表。第三方应用填密文userid，即open_userid可填充个数：0 ~ 100。
                    超过100个需分批调用，协议字段 userid_list。
                department_id_list: 接待人员部门id列表可填充个数：0 ~ 20。

        Returns:
            AddResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/servicer/add",
            json=self._checked_body(
                AddBody,
                fields,
                any_of=("user_id_list", "department_id_list"),
            ),
            result_processor=response_parser(AddResponse),
        )

    def del_(self, **fields: Unpack[DelBody]) -> DelResponse:
        """接口英文名：del.

        该接口用于删除接待人员。

        user_id_list 和 department_id_list 至少提供一个非空列表。

        https://developer.work.weixin.qq.com/document/path/94647

        Args:
            **fields: DelBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_kf_id: 必填。客服账号ID，协议字段 open_kfid。
                user_id_list: 接待人员userid列表。第三方应用填密文userid，即open_userid可填充个数：0 ~ 100。
                    超过100个需分批调用，协议字段 userid_list。
                department_id_list: 接待人员部门id列表可填充个数：0 ~ 100。超过100个需分批调用。

        Returns:
            DelResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/servicer/del",
            json=self._checked_body(
                DelBody,
                fields,
                any_of=("user_id_list", "department_id_list"),
            ),
            result_processor=response_parser(DelResponse),
        )

    @renamed_keywords(open_kfid="open_kf_id")
    def list(self, *, open_kf_id: str) -> ListResponse:
        """接口英文名：list.

        该接口用于获取接待人员列表。

        https://developer.work.weixin.qq.com/document/path/94645

        Args:
            open_kf_id: 要查询接待人员的微信客服账号 ID。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/kf/servicer/list",
            allow_retry=True,
            params=OpenKfIdParams(open_kf_id=open_kf_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )
