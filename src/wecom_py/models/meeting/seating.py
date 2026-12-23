"""普通会议布局与高级布局的宫格和页面."""

from ...core.models import RequestFields


class SeatUser(RequestFields, total=False):
    """宫格中显示的参会人.

    Attributes:
        userid: 企业成员 UserID。
        tmp_openid: 参会人临时标识。
        nick_name: 参会昵称。
    """

    userid: str
    tmp_openid: str
    nick_name: str


class LayoutSeat(RequestFields, total=False):
    """会议画面中的宫格.

    Attributes:
        grid_id: 宫格标识。
        grid_type: 宫格类型。
        userid: 指定成员的 UserID。
        tmp_openid: 参会人临时标识。
        nick_name: 参会昵称。
        tool_sdkid: 会议应用的标识。
        video_type: 视频来源类型。
        user_list: 高级布局中的显示人员。
    """

    grid_id: str
    grid_type: int
    userid: str
    tmp_openid: str
    nick_name: str
    tool_sdkid: str
    video_type: int
    user_list: list[SeatUser]


class Polling(RequestFields, total=False):
    """会议画面轮询策略.

    Attributes:
        polling_interval_unit: 轮询间隔单位。
        polling_interval: 每次切换的间隔。
        ignore_user_novideo: 跳过未开视频的成员。
        ignore_user_absence: 跳过未入会的成员。
    """

    polling_interval_unit: int
    polling_interval: int
    ignore_user_novideo: bool
    ignore_user_absence: bool


class LayoutPage(RequestFields, total=False):
    """会议布局的一页.

    Attributes:
        layout_template_id: 布局模板标识。
        user_seat_list: 宫格与人员的对应关系。
        enable_polling: 是否轮询画面。
        polling_setting: 轮询参数。
    """

    layout_template_id: str
    user_seat_list: list[LayoutSeat]
    enable_polling: bool
    polling_setting: Polling


class ScreenLayout(RequestFields, total=False):
    """一套会议布局.

    Attributes:
        layout_name: 布局名称。
        page_list: 按展示顺序排列的布局页。
    """

    layout_name: str
    page_list: list[LayoutPage]
