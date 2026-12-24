"""客服账号及接入链接的数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse, UInt32


class AddBody(TypedDict, total=False):
    """添加客服账号的 JSON 业务字段.

    Attributes:
        name: 客服名称不多于16个字符，必填。
        media_id: 客服头像临时素材。可以调用接口获取。不多于128个字节，必填。
    """

    name: Required[str]
    media_id: Required[str]


class AddResponse(StatusResponse):
    """添加客服账号的返回字段.

    Attributes:
        open_kf_id: 新创建的客服账号ID，协议字段 open_kfid。
    """

    open_kf_id: Optional[str] = Field(
        None, alias="open_kfid", description="新创建的客服账号ID"
    )


class DelBody(TypedDict, total=False):
    """删除客服账号的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID。不多于64字节，协议字段 open_kfid，必填。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]


class ListBody(TypedDict, total=False):
    """获取客服账号列表的 JSON 业务字段.

    Attributes:
        offset: 分页，偏移量, 默认为0。
        limit: 分页，预期请求的数据量，默认为100，取值范围 1 ~ 100。
    """

    offset: UInt32
    limit: Annotated[int, Field(ge=1, le=100)]


class ListResponse(StatusResponse):
    """获取客服账号列表的返回字段.

    Attributes:
        account_list: 账号信息列表。
    """

    account_list: Optional[list[JSONObject]] = Field(None, description="账号信息列表")


class UpdateBody(TypedDict, total=False):
    """修改客服账号的 JSON 业务字段.

    Attributes:
        open_kf_id: 要修改的客服账号ID。不多于64字节，协议字段 open_kfid，必填。
        name: 新的客服名称，如不需要修改可不填。不多于16个字符。
        media_id: 新的客服头像临时素材，如不需要修改可不填。可以调用接口获取。不多于128个字节。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    name: str
    media_id: str


class AddContactWayBody(TypedDict, total=False):
    """获取客服账号链接的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        scene: 场景值，字符串类型，由开发者自定义。不多于32字节字符串取值范围(正则表达式)：[0-9a-zA-Z_-]*。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    scene: str


class AddContactWayResponse(StatusResponse):
    """获取客服账号链接的返回字段.

    Attributes:
        url: 客服链接，开发者可将该链接嵌入到H5页面中，用户点击链接即可向对应的微信客服账号发起咨询。
    """

    url: Optional[str] = Field(
        None,
        description="客服链接，开发者可将该链接嵌入到H5页面中，用户点击链接即可向对应的微信客服账号发起咨询",
    )
