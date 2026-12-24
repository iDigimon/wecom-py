"""企业微信 meeting.phone 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, RequestFields, StatusResponse


class DialNumber(RequestFields, total=False):
    """电话呼叫对象.

    Attributes:
        area: 必填。国家或地区代码。
        phone: 必填。电话号码。
        extension_number: 分机号。
    """

    area: Required[int]
    phone: Required[str]
    extension_number: str


class CallOutBody(TypedDict, total=False):
    """批量外呼的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        phone_numbers: 外呼的电话号码对象数组，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    phone_numbers: Required[list[DialNumber]]


class CallOutResponse(StatusResponse):
    """批量外呼的返回字段.

    Attributes:
        phone_numbers: 成功外呼的电话号码对象数组。
        invalid_phone_numbers: 不合法的外呼电话号码对象数组。
    """

    phone_numbers: Optional[list[JSONObject]] = Field(
        None, description="成功外呼的电话号码对象数组"
    )
    invalid_phone_numbers: Optional[list[JSONObject]] = Field(
        None, description="不合法的外呼电话号码对象数组"
    )


class GetCallOutStatusBody(TypedDict, total=False):
    """获取会议的外呼状态的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
        limit: 分页大小，默认20，最大100。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    cursor: str
    limit: Annotated[int, Field(ge=0, le=100)]


class GetCallOutStatusResponse(StatusResponse):
    """获取会议的外呼状态的返回字段.

    Attributes:
        phone_numbers: 电话号码对象数组。
        next_cursor: 分页用，下一次拉取列表将该字段填入cursor字段。
        has_more: 是否还有待拉取的列表。
    """

    phone_numbers: Optional[list[JSONObject]] = Field(
        None, description="电话号码对象数组"
    )
    next_cursor: Optional[str] = Field(
        None, description="分页用，下一次拉取列表将该字段填入cursor字段"
    )
    has_more: Optional[bool] = Field(None, description="是否还有待拉取的列表")


class GetTmpOpenIdBody(TypedDict, total=False):
    """获取电话入会的成员ID的 JSON 业务字段.

    Attributes:
        meeting_id: 会议ID，协议字段 meetingid，必填。
        phone_numbers: 外呼的电话号码对象数组，上限20个，必填。
    """

    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    phone_numbers: Required[list[DialNumber]]


class GetTmpOpenIdResponse(StatusResponse):
    """获取电话入会的成员ID的返回字段.

    Attributes:
        tmp_open_id_list: 返回的 tmp_openid 对象数组，协议字段 tmp_openid_list。
    """

    tmp_open_id_list: Optional[list[JSONObject]] = Field(
        None, alias="tmp_openid_list", description="返回的 tmp_openid 对象数组"
    )
