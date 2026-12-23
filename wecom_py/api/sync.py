"""企业微信 sync 接口."""

from ..core.models import StatusResponse
from ..core.responses import response_parser
from ..models.query import AccessTokenParams
from . import WorkAPI


class SyncAPI(WorkAPI):
    """企业微信 sync 资源."""

    def contact_sync_success(self, *, access_token: str) -> StatusResponse:
        """接口英文名：contact_sync_success.

        该接口用于设置通讯录同步完成。

        传入注册时取得的通讯录同步临时凭据。

        https://developer.work.weixin.qq.com/document/path/90584

        Args:
            access_token: 查询新企业注册状态返回的 contact_sync.access_token。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/sync/contact_sync_success",
            allow_retry=False,
            credential=None,
            params=AccessTokenParams(access_token=access_token).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
