"""客户联系和客户群使用的消息内容与可见范围."""

from typing_extensions import Required

from ...core.models import RequestFields


class CustomerText(RequestFields, total=False):
    """客户消息正文.

    Attributes:
        content: 必填。消息的文本内容。
    """

    content: Required[str]


class CustomerImage(RequestFields, total=False):
    """消息附图.

    Attributes:
        media_id: 上传图片返回的素材标识。
        pic_url: 图片地址，按接口要求与素材标识择一填写。
    """

    media_id: str
    pic_url: str


class CustomerLink(RequestFields, total=False):
    """消息链接.

    Attributes:
        title: 链接标题。
        url: 跳转地址。
        desc: 摘要。
        picurl: 缩略图地址。
        media_id: 朋友圈封面素材标识。
    """

    title: str
    url: str
    desc: str
    picurl: str
    media_id: str


class CustomerMiniProgram(RequestFields, total=False):
    """客户消息中的小程序卡片.

    Attributes:
        title: 卡片标题。
        pic_media_id: 封面素材标识。
        appid: 小程序应用标识。
        page: 小程序页面路径。
    """

    title: str
    pic_media_id: str
    appid: str
    page: str


class CustomerMedia(RequestFields, total=False):
    """客户消息附件.

    Attributes:
        media_id: 必填。上传对应文件或视频后取得的素材标识。
    """

    media_id: Required[str]


class CustomerAttachment(RequestFields, total=False):
    """客户群发或欢迎语中的附件.

    Attributes:
        msgtype: 附件类型，填写同名的内容对象。
        image: 图片。
        link: 网页链接。
        miniprogram: 小程序卡片。
        video: 视频。
        file: 文件。
    """

    msgtype: str
    image: CustomerImage
    link: CustomerLink
    miniprogram: CustomerMiniProgram
    video: CustomerMedia
    file: CustomerMedia


class MemberScope(RequestFields, total=False):
    """成员和部门范围.

    Attributes:
        user_list: 成员 UserID 列表。
        department_list: 部门 ID 列表。
    """

    user_list: list[str]
    department_list: list[int]


class StrategyMember(RequestFields, total=False):
    """客户管理规则的适用对象.

    Attributes:
        type: 对象类型。
        userid: 成员 UserID。
        partyid: 部门 ID。
    """

    type: int
    userid: str
    partyid: int


class CustomerTagGroup(RequestFields, total=False):
    """一组客户标签.

    Attributes:
        tag_list: 标签标识列表。
    """

    tag_list: list[str]
