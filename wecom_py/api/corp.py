"""企业信息与迁移接口."""

from typing import Literal, Optional

from ..core.models import JSONValue
from ..core.responses import response_parser
from ..models.corp import (
    ApplyMassCallTicketResponse,
    GetJoinQrCodeResponse,
    GetOpenIdMigrationResponse,
)
from ..models.query import SizeTypeParams
from . import WorkAPI


class CorpAPI(WorkAPI):
    """申请高频调用凭据，查询入企二维码和迁移状态."""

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

        须使用具有通讯录管理权限的通讯录同步助手凭据。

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
            allow_retry=True,
            params=SizeTypeParams(size_type=size_type).to_payload(),
            identities=("contacts",),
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
            json=self._extension_body(fields),
            unsupported=("self-built",),
            result_processor=response_parser(GetOpenIdMigrationResponse),
        )
