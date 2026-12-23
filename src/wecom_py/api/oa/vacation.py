"""企业微信 oa.vacation 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.oa.vacation import (
    GetCorpConfResponse,
    GetUserVacationQuotaBody,
    GetUserVacationQuotaResponse,
    SetOneUserQuotaBody,
)
from .. import WorkAPI


class VacationAPI(WorkAPI):
    """企业微信 oa.vacation 资源."""

    def get_corp_conf(self) -> GetCorpConfResponse:
        """接口英文名：getcorpconf.

        该接口用于获取企业假期管理配置。

        https://developer.work.weixin.qq.com/document/path/93375

        Returns:
            GetCorpConfResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/oa/vacation/getcorpconf",
            result_processor=response_parser(GetCorpConfResponse),
        )

    def get_user_vacation_quota(
        self, **fields: Unpack[GetUserVacationQuotaBody]
    ) -> GetUserVacationQuotaResponse:
        """接口英文名：getuservacationquota.

        该接口用于获取成员假期余额。

        https://developer.work.weixin.qq.com/document/path/93376

        Args:
            **fields: GetUserVacationQuotaBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id。

        Returns:
            GetUserVacationQuotaResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/vacation/getuservacationquota",
            json=self._checked_body(GetUserVacationQuotaBody, fields),
            result_processor=response_parser(GetUserVacationQuotaResponse),
        )

    def set_one_user_quota(
        self, **fields: Unpack[SetOneUserQuotaBody]
    ) -> StatusResponse:
        """接口英文名：setoneuserquota.

        该接口用于修改成员假期余额。

        https://developer.work.weixin.qq.com/document/path/93377

        Args:
            **fields: SetOneUserQuotaBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id、vacation_id、left_duration、time_attr。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/vacation/setoneuserquota",
            json=self._checked_body(SetOneUserQuotaBody, fields),
            result_processor=response_parser(StatusResponse),
        )
