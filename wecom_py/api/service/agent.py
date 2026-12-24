"""第三方应用管理接口."""

from typing import Union

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import media_response_parser, response_parser
from ...models.service.agent import (
    GetAdminListBody,
    GetAdminListResponse,
    GetAppQrCodeBody,
    GetAppQrCodeRequestBody,
)
from .. import WorkAPI


class AgentAPI(WorkAPI):
    """查询第三方应用管理员和应用二维码."""

    def get_admin_list(
        self, **fields: Unpack[GetAdminListBody]
    ) -> GetAdminListResponse:
        """接口英文名：get_admin_list.

        该接口用于获取应用的管理员列表。

        https://developer.work.weixin.qq.com/document/path/90791

        Args:
            **fields: GetAdminListBody 定义的关键字参数。
                auth_corp_id: 必填。授权方corpid，协议字段 auth_corpid。
                agent_id: 必填。企业应用标识，协议字段 agentid。

        Returns:
            GetAdminListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/get_admin_list",
            json=self._checked_body(GetAdminListBody, fields),
            credential="suite",
            result_processor=response_parser(GetAdminListResponse),
        )

    def get_app_qr_code(
        self, **fields: Unpack[GetAppQrCodeBody]
    ) -> Union[bytes, StatusResponse]:
        """接口英文名：get_app_qrcode.

        该接口用于获取应用二维码。

        调用方须使用第三方客户端，suite_id 由客户端提供。

        https://developer.work.weixin.qq.com/document/path/95430

        Args:
            **fields: GetAppQrCodeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                app_id: 第三方应用id，单应用不需要该参数，多应用旧套件才需要传该参数。若不传默认为1，协议字段 appid。
                state: state值，用于区分不同的安装渠道，可以填写a-zA-Z0-9，长度不可超过32个字节，默认为空。
                    扫应用带参二维码授权安装后，接口会返回该state值。
                style: 应用二维码样式。
                result_type: 结果返回方式，默认为返回二维码图片buffer。1：二维码图片buffer，2：二维码图片url。

        Returns:
            返回二维码图片字节或含图片地址的 StatusResponse。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        self.client._require_role("third-party")
        if "suite_id" in fields:
            raise ValueError("Configure suite_id on the third-party client")
        return self._request(
            "POST",
            "/cgi-bin/service/get_app_qrcode",
            json=self._checked_body(
                GetAppQrCodeRequestBody,
                {"suite_id": self.client._require_credential("suite_id"), **fields},
            ),
            credential="suite",
            allow_binary=True,
            response_decoder=self.client.response_decoder.download,
            result_processor=self._downloads(
                media_response_parser(StatusResponse), "qrcode"
            ),
        )
