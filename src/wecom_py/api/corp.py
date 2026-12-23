"""企业微信 corp 接口."""

from typing import Optional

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
        self, *, size_type: Optional[int] = None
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
            **fields: 按协议拼写传入的额外 JSON 业务字段。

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

        https://developer.work.weixin.qq.com/document/path/91530

        Args:
            **fields: GetApprovalDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 start_time、end_time。

        Returns:
            GetApprovalDataResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/corp/getapprovaldata",
            json=self._checked_body(GetApprovalDataBody, fields),
            result_processor=response_parser(GetApprovalDataResponse),
        )

    def get_open_approval_data(
        self, **fields: Unpack[GetOpenApprovalDataBody]
    ) -> GetOpenApprovalDataResponse:
        """接口英文名：getopenapprovaldata.

        该接口用于查询应用审批单的当前状态。

        https://developer.work.weixin.qq.com/document/path/90269

        Args:
            **fields: GetOpenApprovalDataBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 third_no。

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
