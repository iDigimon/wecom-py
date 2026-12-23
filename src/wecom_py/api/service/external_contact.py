"""企业微信 service.external_contact 接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.service.external_contact import (
    FinishExternalUserIdMigrationBody,
)
from .. import WorkAPI


class ExternalContactAPI(WorkAPI):
    """企业微信 service.external_contact 资源."""

    def finish_external_user_id_migration(
        self, **fields: Unpack[FinishExternalUserIdMigrationBody]
    ) -> StatusResponse:
        """接口英文名：finish_external_userid_migration.

        该接口用于设置迁移完成。

        https://developer.work.weixin.qq.com/document/path/96516

        Args:
            **fields: FinishExternalUserIdMigrationBody 定义的关键字参数。
                corp_id: 必填。待获取的企业ID，协议字段 corpid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/service/externalcontact/finish_external_userid_migration",
            json=self._checked_body(FinishExternalUserIdMigrationBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )
