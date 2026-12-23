"""企业微信 school.agent 数据模型."""

from pydantic import Field

from ...core.models import JSONValue, StatusResponse


class GetAllowScopeResponse(StatusResponse):
    """获取可使用的家长范围的返回字段.

    Attributes:
        allow_scope: 可在微信「学校通知-学校应用」使用该应用的家长范围。
    """

    allow_scope: JSONValue = Field(
        None, description="可在微信「学校通知-学校应用」使用该应用的家长范围"
    )
