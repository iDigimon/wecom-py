"""企业微信 menu 数据模型."""

from typing_extensions import Required, TypedDict

from ..core.models import JSONObject
from ..core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建菜单的 JSON 业务字段.

    Attributes:
        button: 一级菜单数组，个数应为1~3个，必填。
    """

    button: Required[list[JSONObject]]
