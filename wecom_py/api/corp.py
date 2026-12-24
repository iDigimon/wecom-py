"""企业微信 corp 接口."""

from typing import Literal, Optional

from typing_extensions import Unpack

from ..core.models import JSONValue, validate_json_object
from ..core.responses import response_parser
from ..models.corp import (
    ApplyMassCallTicketResponse,
    GetApprovalDataBody,
    GetApprovalDataResponse,
    GetJoinQrCodeResponse,
    GetOpenApprovalDataBody,
    GetOpenApprovalDataResponse,
    GetOpenIdMigrationResponse,
)
from ..models.query import SizeTypeParams
from . import WorkAPI


class CorpAPI(WorkAPI):
    """企业微信 corp 资源."""

    def apply_mass_call_ticket(self) -> ApplyMassCallTicketResponse:
        """接口英文名：apply_mass_call_ticket.

        该接口用于获取接口高频调用凭据。

        https://developer.work.weixin.qq.com/document/path/96168

        Returns:
            ApplyMassCallTicketResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
        """
        return self._request(
            "GET",
            "/cgi-bin/corp/apply_mass_call_ticket",
            allow_retry=False,
            result_processor=response_parser(ApplyMassCallTicketResponse),
        )

    def get_join_qr_code(
        self, *, size_type: Optional[Literal[1, 2, 3, 4]] = None
    ) -> GetJoinQrCodeResponse:
        """接口英文名：get_join_qrcode.

        该接口用于获取加入企业二维码。

        https://developer.work.weixin.qq.com/document/path/91714

        Args:
            size_type: 加入企业二维码的尺寸档位。1、2、3、4 分别对应边长 171、399、741、2052 像素的正方形图片。

        Returns:
            GetJoinQrCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/corp/get_join_qrcode",
            params=SizeTypeParams(size_type=size_type).to_payload(),
            result_processor=response_parser(GetJoinQrCodeResponse),
        )

    def get_open_id_migration(self, **fields: JSONValue) -> GetOpenIdMigrationResponse:
        """接口英文名：get_openid_migration.

        该接口用于代开发应用查询迁移状态。

        自建应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/96518

        Args:
            **fields: 可省略。传入扩展 JSON 字段时使用协议原名，嵌套键也保持原样。

        Returns:
            GetOpenIdMigrationResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corp/get_openid_migration",
            json=validate_json_object(fields),
            unsupported=("self-built",),
            result_processor=response_parser(GetOpenIdMigrationResponse),
        )

    def get_approval_data(
        self, **fields: Unpack[GetApprovalDataBody]
    ) -> GetApprovalDataResponse:
        """接口英文名：getapprovaldata.

        该接口用于获取审批数据（旧）。

        结束时间须晚于开始时间，查询跨度不能超过30天。

        https://developer.work.weixin.qq.com/document/path/91530

        Args:
            **fields: GetApprovalDataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。获取审批记录的开始时间。Unix时间戳，协议字段 starttime。
                end_time: 必填。获取审批记录的结束时间。Unix时间戳，协议字段 endtime。
                next_sp_num: 第一个拉取的审批单号，不填从该时间段的第一个审批单拉取，协议字段 next_spnum。

        Returns:
            GetApprovalDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corp/getapprovaldata",
            json=self._checked_body(
                GetApprovalDataBody,
                fields,
                max_days=30,
                strict_time=True,
            ),
            result_processor=response_parser(GetApprovalDataResponse),
        )

    def get_open_approval_data(
        self, **fields: Unpack[GetOpenApprovalDataBody]
    ) -> GetOpenApprovalDataResponse:
        """接口英文名：getopenapprovaldata.

        该接口用于查询应用审批单的当前状态。

        https://developer.work.weixin.qq.com/document/path/90269

        Args:
            **fields: GetOpenApprovalDataBody 定义的关键字参数。
                third_no: 必填。审批单号，由开发者自行定义，不可重复，协议字段 thirdNo。

        Returns:
            GetOpenApprovalDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corp/getopenapprovaldata",
            json=self._checked_body(GetOpenApprovalDataBody, fields),
            result_processor=response_parser(GetOpenApprovalDataResponse),
        )
