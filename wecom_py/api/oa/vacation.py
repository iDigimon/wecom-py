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
            allow_retry=True,
            result_processor=response_parser(GetCorpConfResponse),
        )

    def get_user_vacation_quota(
        self, **fields: Unpack[GetUserVacationQuotaBody]
    ) -> GetUserVacationQuotaResponse:
        """接口英文名：getuservacationquota.

        该接口用于获取成员假期余额。

        https://developer.work.weixin.qq.com/document/path/93376

        Args:
            **fields: GetUserVacationQuotaBody 定义的关键字参数。
                user_id: 必填。成员标识，协议字段 userid。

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
            **fields: SetOneUserQuotaBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 必填。成员标识，协议字段 userid。
                vacation_id: 必填。假期id。
                left_duration: 必填。设置的假期余额,单位为秒不能大于1000天或24000小时，当假期时间刻度为按小时请假时，
                    必须为360整倍数，即0.1小时整倍数，按天请假时，必须为8640整倍数，即0.1天整倍数，协议字段 leftduration。
                time_attr: 必填。假期时间刻度：0-按天请假；1-按小时请假 主要用于校验，必须等于企业假期管理配置中设置的假期时间刻度类型。
                remarks: 修改备注，用于显示在假期余额的修改记录当中，可对修改行为作说明，不超过200字符。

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
