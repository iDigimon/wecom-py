"""企业微信 meeting.poll 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import BinaryFlag, JSONObject, RequestFields
from ...core.models import StatusResponse as StatusResponse


class PollQuestion(RequestFields, total=False):
    """会议投票问题.

    Attributes:
        question_type: 必填。0 单选，1 多选。
        question_desc: 必填。问题描述。
        poll_option: 必填。选项内容列表。
    """

    question_type: Required[BinaryFlag]
    question_desc: Required[str]
    poll_option: Required[list[str]]


class CreateThemeBody(TypedDict, total=False):
    """创建会议投票主题的 JSON 业务字段.

    Attributes:
        operator_user_id: 操作者的openid，协议字段 operator_userid，必填。
        instance_id: 操作者入会所用的设备id，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
        poll_topic: 投票主题，最多50个字符，必填。
        poll_desc: 投票主题描述，最多100个字符，必填。
        is_anony: 投票是否匿名，0 实名（默认），1 匿名。
        poll_questions: 投票问题数组，每个投票支持添加10个问题，必填。
    """

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_topic: Required[Annotated[str, Field(max_length=50)]]
    poll_desc: Required[Annotated[str, Field(max_length=100)]]
    is_anony: BinaryFlag
    poll_questions: Required[list[PollQuestion]]


class CreateThemeResponse(StatusResponse):
    """创建会议投票主题的返回字段.

    Attributes:
        poll_theme_id: 投票主题 ID。
    """

    poll_theme_id: Optional[str] = Field(None, description="投票主题 ID")


class DeleteBody(TypedDict, total=False):
    """删除会议投票的 JSON 业务字段.

    Attributes:
        operator_user_id: 操作者的openid，协议字段 operator_userid，必填。
        instance_id: 操作者入会的设备id，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
        poll_theme_id: 投票主题 ID，传入则代表删除投票主题，删除投票主题不影响投票实例。投票主题 ID 和投票 ID 二选一，如果都传入，会使用投票 ID。
        poll_id: 投票 ID，传入则代表删除投票实例。当主题下所有主题实例被删，则投票主题也被删除。投票主题 ID 和投票 ID 二选一，如果都传入，会使用投票 ID。
    """

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_theme_id: str
    poll_id: str


class FinishBody(TypedDict, total=False):
    """结束会议投票的 JSON 业务字段.

    Attributes:
        operator_user_id: 操作者openid，协议字段 operator_userid，必填。
        instance_id: 操作者入会设备id，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
        poll_theme_id: 投票主题ID，必填。
        poll_id: 投票 ID，必填。
    """

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_theme_id: Required[str]
    poll_id: Required[str]


class GetPollDetailBody(TypedDict, total=False):
    """获取会议投票详情的 JSON 业务字段.

    Attributes:
        operator_user_id: 操作者openid，协议字段 operator_userid，必填。
        instance_id: 操作者入会设备对应的id，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
        poll_id: 投票ID，必填。
    """

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_id: Required[str]


class GetPollDetailResponse(StatusResponse):
    """获取会议投票详情的返回字段.

    Attributes:
        poll_theme_id: 投票主题id。
        poll_topic: 投票主题。
        poll_desc: 投票描述。
        is_anony: 是否匿名。
        status: 投票状态。
        is_shared: 是否共享。
        vote_total_num: 投票人数。
        poll_question_data: 投票结果数组。
    """

    poll_theme_id: Optional[str] = Field(None, description="投票主题id")
    poll_topic: Optional[str] = Field(None, description="投票主题")
    poll_desc: Optional[str] = Field(None, description="投票描述")
    is_anony: Optional[int] = Field(None, description="是否匿名")
    status: Optional[int] = Field(None, description="投票状态")
    is_shared: Optional[int] = Field(None, description="是否共享")
    vote_total_num: Optional[int] = Field(None, description="投票人数")
    poll_question_data: Optional[list[JSONObject]] = Field(
        None, description="投票结果数组"
    )


class GetPollListBody(TypedDict, total=False):
    """获取会议投票列表的 JSON 业务字段.

    Attributes:
        operator_user_id: 操作者openid，协议字段 operator_userid，必填。
        instance_id: 操作者入会设备对应的id，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
    """

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]


class GetPollListResponse(StatusResponse):
    """获取会议投票列表的返回字段.

    Attributes:
        polls_theme_info: 投票主题信息列表，详见PollThemeInfo。
    """

    polls_theme_info: Optional[list[JSONObject]] = Field(
        None, description="投票主题信息列表，详见PollThemeInfo"
    )


class GetThemeInfoBody(TypedDict, total=False):
    """获取会议投票主题信息的 JSON 业务字段.

    Attributes:
        operator_user_id: 操作者openid，协议字段 operator_userid，必填。
        instance_id: 操作者入会设备对应的id，必填。
        meeting_id: 会议ID，协议字段 meetingid。
        poll_theme_id: 投票主题id，必填。
    """

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Annotated[str, Field(alias="meetingid")]
    poll_theme_id: Required[str]


class GetThemeInfoResponse(StatusResponse):
    """获取会议投票主题信息的返回字段.

    Attributes:
        poll_topic: 投票主题。
        poll_desc: 投票描述。
        is_anony: 是否匿名。
        poll_question_data: 投票问题数组，详见Question。
    """

    poll_topic: Optional[str] = Field(None, description="投票主题")
    poll_desc: Optional[str] = Field(None, description="投票描述")
    is_anony: Optional[int] = Field(None, description="是否匿名")
    poll_question_data: Optional[list[JSONObject]] = Field(
        None, description="投票问题数组，详见Question"
    )


class StartBody(TypedDict, total=False):
    """发起会议投票的 JSON 业务字段.

    Attributes:
        operator_user_id: 操作者openid，协议字段 operator_userid，必填。
        instance_id: 操作者入会的设备id，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
        poll_theme_id: 投票主题 ID，必填。
    """

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_theme_id: Required[str]


class StartResponse(StatusResponse):
    """发起会议投票的返回字段.

    Attributes:
        poll_id: 投票ID。
    """

    poll_id: Optional[str] = Field(None, description="投票ID")


class UpdateThemeBody(TypedDict, total=False):
    """修改会议投票主题的 JSON 业务字段.

    Attributes:
        operator_user_id: 操作者openid，协议字段 operator_userid，必填。
        instance_id: 操作者入会设备对应的id，必填。
        meeting_id: 会议ID，协议字段 meetingid，必填。
        poll_theme_id: 投票主题id，必填。
        poll_topic: 投票主题，最多50个字符，必填。
        poll_desc: 投票主题描述，最多100个字符，必填。
        is_anony: 投票是否匿名，0 实名（默认），1 匿名。
        poll_questions: 投票问题数组，每个投票支持添加10个问题，必填。
    """

    operator_user_id: Required[Annotated[str, Field(alias="operator_userid")]]
    instance_id: Required[int]
    meeting_id: Required[Annotated[str, Field(alias="meetingid")]]
    poll_theme_id: Required[str]
    poll_topic: Required[Annotated[str, Field(max_length=50)]]
    poll_desc: Required[Annotated[str, Field(max_length=100)]]
    is_anony: BinaryFlag
    poll_questions: Required[list[PollQuestion]]
