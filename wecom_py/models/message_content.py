"""应用和群聊消息的内容对象，嵌套字段保持协议拼写."""

import re
from typing import Any, Literal, Mapping

from typing_extensions import Required

from ..core.models import BinaryFlag, IntOption, RequestFields


class TextMessage(RequestFields, total=False):
    """文本消息正文.

    Attributes:
        content: 必填。UTF-8 文本，应用消息最多 2048 字节。
    """

    content: Required[str]


class MediaMessage(RequestFields, total=False):
    """使用临时素材发送的图片、语音或文件.

    Attributes:
        media_id: 必填。上传对应类型的临时素材后取得的标识。
    """

    media_id: Required[str]


class VideoMessage(RequestFields, total=False):
    """应用视频消息.

    Attributes:
        media_id: 必填。视频素材标识。
        title: 标题，最多 128 字节。
        description: 视频简介，最多 512 字节。
    """

    media_id: Required[str]
    title: str
    description: str


class TextCard(RequestFields, total=False):
    """文本卡片.

    Attributes:
        title: 必填。标题，最多 128 个字符。
        description: 必填。正文，最多 512 个字符。
        url: 必填。点击卡片打开的 HTTP 或 HTTPS 链接。
        btntxt: 按钮文案，默认“详情”，最多 4 个字。
    """

    title: Required[str]
    description: Required[str]
    url: Required[str]
    btntxt: str


class Article(RequestFields, total=False):
    """图文消息中的一篇文章.

    Attributes:
        title: 必填。文章标题，最多 128 字节。
        description: 摘要，最多 512 字节。
        url: 文章链接，未指定小程序时必填。
        picurl: 封面图片链接。
        appid: 关联小程序的应用 ID，须和 pagepath 一起填写。
        pagepath: 小程序页面路径，指定后忽略 url。
    """

    title: Required[str]
    description: str
    url: str
    picurl: str
    appid: str
    pagepath: str


class NewsMessage(RequestFields, total=False):
    """图文消息.

    Attributes:
        articles: 必填。文章列表，每次 1 至 8 篇。
    """

    articles: Required[list[Article]]


class MaterialArticle(RequestFields, total=False):
    """使用素材的图文正文.

    Attributes:
        title: 必填。标题，最多 128 字节。
        thumb_media_id: 必填。缩略图的素材 ID。
        content: 必填。支持 HTML 的图文正文。
        author: 作者，最多 64 字节。
        content_source_url: 阅读原文的链接。
        digest: 摘要，最多 512 字节。
    """

    title: Required[str]
    thumb_media_id: Required[str]
    content: Required[str]
    author: str
    content_source_url: str
    digest: str


class MaterialNews(RequestFields, total=False):
    """使用素材发送的图文消息.

    Attributes:
        articles: 必填。包含正文和缩略图的文章列表。
    """

    articles: Required[list[MaterialArticle]]


class NoticeItem(RequestFields, total=False):
    """小程序通知中的一项.

    Attributes:
        key: 项目名称，最多 10 个汉字。
        value: 展示内容，最多 30 个汉字。
    """

    key: str
    value: str


class MiniProgramNotice(RequestFields, total=False):
    """小程序通知.

    Attributes:
        appid: 必填。已关联的小程序 ID。
        title: 必填。通知标题，4 至 12 个汉字。
        description: 通知描述，4 至 12 个汉字。
        page: 小程序页面路径，省略后点击通知不跳转。
        emphasis_first_item: 是否放大第一项内容。
        content_item: 通知内容，最多 10 项。
    """

    appid: Required[str]
    title: Required[str]
    description: str
    page: str
    emphasis_first_item: bool
    content_item: list[NoticeItem]


class TaskButton(RequestFields, total=False):
    """任务卡片按钮.

    Attributes:
        key: 必填。回调使用的按钮标识。
        name: 必填。按钮文字。
        color: 按钮文字颜色。
        is_bold: 是否加粗。
    """

    key: Required[str]
    name: Required[str]
    color: str
    is_bold: bool


class TaskCard(RequestFields, total=False):
    """交互任务卡片.

    Attributes:
        title: 必填。卡片标题。
        description: 必填。任务说明。
        url: 查看任务详情的链接。
        task_id: 必填。任务标识。
        btn: 必填。操作按钮列表。
    """

    title: Required[str]
    description: Required[str]
    url: str
    task_id: Required[str]
    btn: Required[list[TaskButton]]


class CardSource(RequestFields, total=False):
    """模板卡片来源.

    Attributes:
        icon_url: 来源图标地址。
        desc: 来源名称。
        desc_color: 文字颜色，0 灰色、1 黑色、2 红色、3 绿色。
    """

    icon_url: str
    desc: str
    desc_color: IntOption[Literal[0, 1, 2, 3]]


class CardTitle(RequestFields, total=False):
    """卡片标题与辅助说明.

    Attributes:
        title: 标题或强调数据。
        desc: 辅助说明。
    """

    title: str
    desc: str


class CardLink(RequestFields, total=False):
    """模板卡片点击动作.

    Attributes:
        type: 0 不跳转，1 打开链接，2 打开小程序。
        url: type 为 1 时填写的链接。
        appid: type 为 2 时填写的小程序 ID。
        pagepath: 小程序内的页面路径。
        title: 跳转文案或区域标题。
        desc: 图文区域的描述。
        image_url: 图文区域的图片地址。
        quote_text: 引用区域正文。
    """

    type: IntOption[Literal[0, 1, 2]]
    url: str
    appid: str
    pagepath: str
    title: str
    desc: str
    image_url: str
    quote_text: str


class CardRow(RequestFields, total=False):
    """卡片键值列表中的一行.

    Attributes:
        type: 0 纯文本，1 链接，2 附件，3 成员详情。
        keyname: 必填。二级标题。
        value: 二级文本。
        url: 链接地址，type 为 1 时填写。
        media_id: 附件素材 ID，type 为 2 时填写。
        userid: 成员 UserID，type 为 3 时填写。
    """

    type: IntOption[Literal[0, 1, 2, 3]]
    keyname: Required[str]
    value: str
    url: str
    media_id: str
    userid: str


class CardImage(RequestFields, total=False):
    """模板卡片主图.

    Attributes:
        url: 必填。图片地址。
        aspect_ratio: 宽高比，默认 1.3。
    """

    url: Required[str]
    aspect_ratio: float


class CardButton(RequestFields, total=False):
    """卡片按钮或菜单操作.

    Attributes:
        text: 必填。按钮或菜单项的文案。
        key: 触发回调时使用的操作标识。
        type: 0 触发回调，1 跳转链接。
        style: 按钮样式，默认 1。
        url: 跳转链接，type 为 1 时填写。
    """

    text: Required[str]
    key: str
    type: BinaryFlag
    style: IntOption[Literal[1, 2, 3, 4]]
    url: str


class CardMenu(RequestFields, total=False):
    """卡片右上角操作菜单.

    Attributes:
        desc: 菜单说明。
        action_list: 必填。操作项，每项填写 text 和 key，支持 1 至 3 项。
    """

    desc: str
    action_list: Required[list[CardButton]]


class CardOption(RequestFields, total=False):
    """卡片中的选项.

    Attributes:
        id: 必填。回调返回的选项标识。
        text: 必填。展示文案。
        is_checked: 发送投票选择题时必填，表示该选项是否默认选中。
    """

    id: Required[str]
    text: Required[str]
    is_checked: bool


class CardSelection(RequestFields, total=False):
    """卡片的下拉菜单或选择题.

    Attributes:
        question_key: 必填。回调返回的问题标识。
        option_list: 必填。可选项列表。
        title: 选择器标题。
        selected_id: 默认选项的 ID。
        mode: 选择题模式，0 单选，1 多选。
        disable: 更新卡片时是否禁止选择。
    """

    question_key: Required[str]
    option_list: Required[list[CardOption]]
    title: str
    selected_id: str
    mode: BinaryFlag
    disable: bool


class CardContent(RequestFields, total=False):
    """模板卡片的公共展示字段.

    Attributes:
        source: 卡片来源。
        main_title: 主标题及说明。
        emphasis_content: 重点数据。
        quote_area: 引用区域。
        sub_title_text: 二级正文。
        horizontal_content_list: 键值列表，最多 6 项。
        jump_list: 跳转入口，最多 3 项。
        card_action: 点击整张卡片的动作，通知型卡片必填。
        card_image: 图文展示型卡片的主图。
        image_text_area: 图文展示型卡片的左图右文区域。
        vertical_content_list: 纵向二级标题和说明列表。
    """

    source: CardSource
    main_title: CardTitle
    emphasis_content: CardTitle
    quote_area: CardLink
    sub_title_text: str
    horizontal_content_list: list[CardRow]
    jump_list: list[CardLink]
    card_action: CardLink
    card_image: CardImage
    image_text_area: CardLink
    vertical_content_list: list[CardTitle]


class TemplateCard(CardContent, total=False):
    """应用消息模板卡片.

    Attributes:
        card_type: 必填。卡片类型，分别对应文本通知、图文展示、按钮交互、投票选择和多项选择。
        task_id: 发送交互型卡片或使用 action_menu 时必填，同一应用内唯一。
        action_menu: 更多操作菜单。
        button_selection: 按钮交互型卡片使用的选择器。
        button_list: 发送按钮交互型卡片时必填，提供 1 到 6 个按钮。
        checkbox: 发送投票型卡片时必填，提供 1 至 20 个选项。
        select_list: 发送多项选择型卡片时提供 1 至 3 个选择器，每题 1 至 10 个选项。
        submit_button: 发送投票型和多项选择型卡片时必填，须有 text 和 key。
        replace_text: 更新后替换按钮的文案。
    """

    card_type: Required[
        Literal[
            "text_notice",
            "news_notice",
            "button_interaction",
            "vote_interaction",
            "multiple_interaction",
        ]
    ]
    task_id: str
    action_menu: CardMenu
    button_selection: CardSelection
    button_list: list[CardButton]
    checkbox: CardSelection
    select_list: list[CardSelection]
    submit_button: CardButton
    replace_text: str


def _check_selection_card(card: Mapping[str, Any]) -> None:
    """检查发送投票或多项选择型卡片时的题目、选项和提交按钮.

    Args:
        card: 已完成类型校验的选择型卡片。

    Raises:
        ValueError: 提交按钮、题目或选项不符合该卡片的要求。
    """
    submit = card.get("submit_button", {})
    key = submit.get("key", "")
    if (
        not submit.get("text", "").strip()
        or not key.strip()
        or len(key.encode()) > 1024
    ):
        raise ValueError("A submit button requires text and a key of 1 to 1024 bytes")
    vote = card["card_type"] == "vote_interaction"
    if vote:
        if "checkbox" not in card:
            raise ValueError("A vote requires checkbox")
        questions = [card["checkbox"]]
    else:
        questions = card.get("select_list", [])
        if not 1 <= len(questions) <= 3:
            raise ValueError("Expected 1 to 3 selectors")
    keys = set()
    for question in questions:
        key = question["question_key"]
        if not key.strip() or len(key.encode()) > 1024 or key in keys:
            raise ValueError("Expected distinct question keys of 1 to 1024 bytes")
        keys.add(key)
        options = question["option_list"]
        if not 1 <= len(options) <= (20 if vote else 10):
            raise ValueError("Invalid number of options")
        ids = set()
        for option in options:
            item = option["id"]
            if not item.strip() or len(item.encode()) > 128 or item in ids:
                raise ValueError("Expected distinct option IDs of 1 to 128 bytes")
            ids.add(item)
            if not option["text"].strip() or (vote and "is_checked" not in option):
                raise ValueError("Expected option text and is_checked for a vote")


def _check_interactive_card(card: Mapping[str, Any]) -> None:
    """检查发送应用消息时交互型卡片的必填内容和点击动作.

    Args:
        card: 类型已经过 TemplateCard 校验的卡片。

    Raises:
        ValueError: 缺少标题、任务标识不合法、按钮或选择项不符合要求。
    """
    kind = card["card_type"]
    if kind not in ("button_interaction", "vote_interaction", "multiple_interaction"):
        return
    if not card.get("main_title", {}).get("title", "").strip():
        raise ValueError("An interactive card requires main_title.title")
    if not re.fullmatch(r"[a-zA-Z0-9_@-]{1,128}", card.get("task_id", "")):
        raise ValueError("Invalid interactive card task_id")
    if kind != "button_interaction":
        _check_selection_card(card)
        return
    buttons = card.get("button_list", [])
    if not 1 <= len(buttons) <= 6:
        raise ValueError("A button card requires 1 to 6 buttons")
    keys = set()
    for button in buttons:
        if not button["text"].strip():
            raise ValueError("A button requires text")
        if button.get("type", 0) == 1:
            if not button.get("url", "").strip():
                raise ValueError("A link button requires a URL")
            continue
        key = button.get("key", "")
        if not key.strip() or len(key.encode("utf-8")) > 1024 or key in keys:
            raise ValueError("Expected distinct button keys of 1 to 1024 bytes")
        keys.add(key)
