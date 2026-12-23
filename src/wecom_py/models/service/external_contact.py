"""企业微信 service.external_contact 数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import StatusResponse as StatusResponse


class FinishExternalUserIdMigrationBody(TypedDict, total=False):
    """设置迁移完成的 JSON 业务字段.

    Attributes:
        corp_id: 待获取的企业ID，协议字段 corpid，必填。
    """

    corp_id: Required[Annotated[str, Field(alias="corpid")]]
