"""企业微信 kf.servicer 数据模型."""

from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from ...core.models import JSONObject, StatusResponse


class AddBody(TypedDict, total=False):
    """添加接待人员的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        user_id_list: 接待人员userid列表。第三方应用填密文userid，即open_userid可填充个数：0 ~ 100。超过100个需分批调用，协议字段 userid_list。
        department_id_list: 接待人员部门id列表可填充个数：0 ~ 20。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    user_id_list: Annotated[list[str], Field(alias="userid_list", max_length=100)]
    department_id_list: list[int]


class AddResponse(StatusResponse):
    """添加接待人员的返回字段.

    Attributes:
        result_list: 操作结果。
    """

    result_list: Optional[list[JSONObject]] = Field(None, description="操作结果")


class DelBody(TypedDict, total=False):
    """删除接待人员的 JSON 业务字段.

    Attributes:
        open_kf_id: 客服账号ID，协议字段 open_kfid，必填。
        user_id_list: 接待人员userid列表。第三方应用填密文userid，即open_userid可填充个数：0 ~ 100。超过100个需分批调用，协议字段 userid_list。
        department_id_list: 接待人员部门id列表可填充个数：0 ~ 100。超过100个需分批调用。
    """

    open_kf_id: Required[Annotated[str, Field(alias="open_kfid")]]
    user_id_list: Annotated[list[str], Field(alias="userid_list", max_length=100)]
    department_id_list: list[int]


class DelResponse(StatusResponse):
    """删除接待人员的返回字段.

    Attributes:
        result_list: 操作结果。
    """

    result_list: Optional[list[JSONObject]] = Field(None, description="操作结果")


class ListResponse(StatusResponse):
    """获取接待人员列表的返回字段.

    Attributes:
        servicer_list: 客服账号的接待人员列表。
    """

    servicer_list: Optional[list[JSONObject]] = Field(
        None, description="客服账号的接待人员列表"
    )
