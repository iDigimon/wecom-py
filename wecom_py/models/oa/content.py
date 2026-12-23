"""审批和汇报共用的本地化文本与筛选条件."""

from typing_extensions import Required

from ...core.models import RequestFields


class LocalizedText(RequestFields, total=False):
    """多语言文本.

    Attributes:
        text: 必填。显示的文字。
        lang: 必填。语言代码，例如 zh_CN。
    """

    text: Required[str]
    lang: Required[str]


class RecordFilter(RequestFields, total=False):
    """审批或汇报记录的筛选条件.

    Attributes:
        key: 必填。筛选项名称。
        value: 必填。筛选条件的值。
    """

    key: Required[str]
    value: Required[str]
