"""会议与网络研讨会共用的报名和参会对象."""

from typing_extensions import Required

from ...core.models import RequestFields


class MeetingUser(RequestFields, total=False):
    """企业内部参会成员.

    Attributes:
        userid: 必填。企业成员 UserID。
    """

    userid: Required[str]


class EnrollmentId(RequestFields, total=False):
    """待删除的报名项.

    Attributes:
        enroll_id: 必填。会议报名标识。
    """

    enroll_id: Required[str]


class Enrollee(RequestFields, total=False):
    """导入的报名成员.

    Attributes:
        userid: 内部成员 UserID。
        area: 按手机号导入时必填的国家或地区代码。
        phone_number: 不含国家或地区代码的手机号码。
        nick_name: 报名昵称。
    """

    userid: str
    area: str
    phone_number: str
    nick_name: str


class RegistrationOption(RequestFields, total=False):
    """报名问题选项.

    Attributes:
        content: 选项内容。
    """

    content: str


class RegistrationQuestion(RequestFields, total=False):
    """报名时收集的问题.

    Attributes:
        is_required: 是否必答。
        question_type: 问题类型。
        question_title: 问题标题。
        special_type: 预设问题类型。
        option_list: 选择题的备选项。
    """

    is_required: int
    question_type: int
    question_title: str
    special_type: int
    option_list: list[RegistrationOption]
