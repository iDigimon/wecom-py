"""企业微信 external_contact.customer_acquisition_app 数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import JSONValue, StatusResponse


class GetPermitResponse(StatusResponse):
    """获取客户可建联成员的返回字段.

    Attributes:
        user_list: 成员ID列表。
        department_list: 部门ID列表，可根据部门ID再调用「获取部门成员」接口，以获取部门下的成员ID。
        tag_list: 标签ID列表。
    """

    user_list: JSONValue = Field(None, description="成员ID列表")
    department_list: Optional[list[int]] = Field(
        None,
        description="部门ID列表，可根据部门ID再调用「获取部门成员」接口，以获取部门下的成员ID",
    )
    tag_list: Optional[list[int]] = Field(None, description="标签ID列表")
