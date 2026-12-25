"""家校通讯录与班级设置的数据模型."""

from typing import Literal, Optional

from pydantic import Field, StrictInt
from typing_extensions import Required, TypedDict

from ...core.models import IntOption, StatusResponse


class GetChatCreateModeResponse(StatusResponse):
    """获取创建方式的返回字段.

    Attributes:
        create_mode: 创建模式取值范围：&#160;&#160;&#160;&#160;0 - 自动创建&#160;&#160;&#160;&#160;1 - 手动创建。
    """

    create_mode: Optional[StrictInt] = Field(
        None,
        description="创建模式取值范围：&#160;&#160;&#160;&#160;0 - 自动创建&#160;&#160;&#160;&#160;1 - 手动创建",
    )


class GetTeacherViewModeResponse(StatusResponse):
    """获取「老师可查看班级」的模式的返回字段.

    Attributes:
        view_mode: 查看模式, 1-全部班级, 2-仅负责范围内的班级。
    """

    view_mode: Optional[StrictInt] = Field(
        None, description="查看模式, 1-全部班级, 2-仅负责范围内的班级"
    )


class SetArchSyncModeBody(TypedDict, total=False):
    """设置家校通讯录自动同步模式的 JSON 业务字段.

    Attributes:
        arch_sync_mode: 家校通讯录同步模式：1-禁止将标签同步至家校通讯录，2-禁止将家校通讯录同步至标签，3-禁止家校通讯录和标签相互同步，必填。
    """

    arch_sync_mode: Required[IntOption[Literal[1, 2, 3]]]


class SetChatCreateModeBody(TypedDict, total=False):
    """设置创建方式的 JSON 业务字段.

    Attributes:
        create_mode: 班级群的创建方式，必填。
    """

    create_mode: Required[int]


class SetTeacherViewModeBody(TypedDict, total=False):
    """设置「老师可查看班级」的模式的 JSON 业务字段.

    Attributes:
        view_mode: 查看模式, 1-全部班级, 2-仅负责范围内的班级，必填。
    """

    view_mode: Required[IntOption[Literal[1, 2]]]


class SetUpgradeInfoBody(TypedDict, total=False):
    """修改自动升年级的配置的 JSON 业务字段.

    Attributes:
        upgrade_time: 自动升年级的时间，该时间戳只有月和日有效，不传则默认为传0，代表的1月1号。
        upgrade_switch: 开启或关闭自动升年级。0：表示关闭，1：表示开启，不传默认关闭，传所有非1的值也视为关闭。
    """

    upgrade_time: int
    upgrade_switch: int


class SetUpgradeInfoResponse(StatusResponse):
    """修改自动升年级的配置的返回字段.

    Attributes:
        next_upgrade_time: 下次升级的时间，只有年月日有效，如果该学校今年已经升过年级，那本参数会给明年对应日期的时间戳。
    """

    next_upgrade_time: Optional[StrictInt] = Field(
        None,
        description="下次升级的时间，只有年月日有效，如果该学校今年已经升过年级，那本参数会给明年对应日期的时间戳",
    )
