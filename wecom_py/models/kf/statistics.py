"""客服数据统计的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse, UInt32


class GetCorpStatisticBody(TypedDict, total=False):
    """获取「客户数据统计」企业汇总数据的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        start_time: 起始日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
        end_time: 结束日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    start_time: Required[UInt32]
    end_time: Required[UInt32]


class GetCorpStatisticResponse(StatusResponse):
    """获取「客户数据统计」企业汇总数据的返回字段.

    Attributes:
        statistic_list: 统计数据列表。
    """

    statistic_list: Optional[list[JSONObject]] = Field(None, description="统计数据列表")


class GetServicerStatisticBody(TypedDict, total=False):
    """获取「客户数据统计」接待人员明细数据的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        servicer_user_id: 接待人员的userid。第三方应用为密文userid，即open_userid，协议字段 servicer_userid。
        start_time: 起始日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
        end_time: 结束日期的时间戳，填当天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    servicer_user_id: Annotated[str, Field(alias="servicer_userid")]
    start_time: Required[UInt32]
    end_time: Required[UInt32]


class GetServicerStatisticResponse(StatusResponse):
    """获取「客户数据统计」接待人员明细数据的返回字段.

    Attributes:
        statistic_list: 统计数据列表。
    """

    statistic_list: Optional[list[JSONObject]] = Field(None, description="统计数据列表")


class GetStatisticBody(TypedDict, total=False):
    """获取客服数据统计的 JSON 业务字段.

    Attributes:
        start_time: 起始日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
        end_time: 结束日期的时间戳，填这一天的0时0分0秒（否则系统自动处理为当天的0分0秒）。取值范围：昨天至前180天，必填。
    """

    start_time: Required[UInt32]
    end_time: Required[UInt32]


class GetStatisticResponse(StatusResponse):
    """获取客服数据统计的返回字段.

    Attributes:
        statistic_list: 统计数据列表。
    """

    statistic_list: Optional[list[JSONObject]] = Field(None, description="统计数据列表")
