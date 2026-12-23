"""企业微信 hr 数据模型."""

from typing import Annotated, Optional

from pydantic import AliasChoices, Field
from typing_extensions import Required, TypedDict

from ..core.models import BaseResponse, JSONObject, StatusResponse


class StaffFieldId(TypedDict, total=False):
    """Staff Field Id 字段.

    Attributes:
        field_id: 人事档案字段标识，协议字段 fieldid，必填。
        sub_idx: 重复字段组内的条目下标。
    """

    field_id: Required[Annotated[int, Field(alias="fieldid")]]
    sub_idx: int


class RemoveStaffGroup(TypedDict):
    """Remove Staff Group 字段.

    Attributes:
        group_type: 人事档案字段组类型。
        sub_idx: 重复字段组内的条目下标。
    """

    group_type: int
    sub_idx: int


class InsertStaffGroup(TypedDict, total=False):
    """Insert Staff Group 字段.

    Attributes:
        group_type: 人事档案字段组类型，必填。
        item: 要插入的字段组条目。
    """

    group_type: Required[int]
    item: list[StaffFieldId]


class GetStaffInfoBody(TypedDict, total=False):
    """Get Staff Info Body 字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填，最短长度 1。
        get_all: 是否获取全部字段信息，不填时默认为否。
        field_ids: 需要获取的字段信息。参数get_all为否或不填时，此字段不能为空；参数get_all为是时，此字段填写的内容将被忽略，协议字段 fieldids。
    """

    user_id: Required[Annotated[str, Field(alias="userid", min_length=1)]]
    get_all: bool
    field_ids: Annotated[list[StaffFieldId], Field(alias="fieldids")]


class UpdateStaffInfoBody(TypedDict, total=False):
    """Update Staff Info Body 字段.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填，最短长度 1。
        update_items: 需要更新、增加或清空单个字段的内容。有一些字段不支持更新。这个字段和remove_items、insert_items字段不能全部为空。
        remove_items: 可重复的字段组(参考)中需要整组字段进行删除的字段组。这个字段和update_items、insert_items字段不能全部为空。
        insert_items: 可重复的字段组(参考)中需要增加一组字段的字段组。这个字段和update_items、remove_items字段不能全部为空。
    """

    user_id: Required[Annotated[str, Field(alias="userid", min_length=1)]]
    update_items: list[StaffFieldId]
    remove_items: list[RemoveStaffGroup]
    insert_items: list[InsertStaffGroup]


class StaffFieldOption(BaseResponse):
    """Staff Field Option 字段.

    Attributes:
        id: 选项的枚举值。
        value: 选项显示文本。
    """

    id: int = Field(description="选项的枚举值")
    value: str = Field(description="选项显示文本")


class StaffField(BaseResponse):
    # The response example uses fieldid; the field table also lists field_id.
    """Staff Field 字段.

    Attributes:
        field_id: 员工字段 ID，协议字段 fieldid。
        field_name: 字段名称。
        field_type: 字段类型。
        value_type: 字段值类型。
        is_must: 是否必填。
        option_list: 枚举字段的可选项。
    """

    field_id: int = Field(
        alias="fieldid",
        validation_alias=AliasChoices("fieldid", "field_id"),
        description="员工字段 ID",
    )
    field_name: str = Field(description="字段名称")
    field_type: int = Field(description="字段类型")
    value_type: int = Field(description="字段值类型")
    is_must: bool = Field(description="是否必填")
    option_list: Optional[list[StaffFieldOption]] = Field(
        None, description="枚举字段的可选项"
    )


class StaffFieldGroup(BaseResponse):
    """Staff Field Group 字段.

    Attributes:
        group_id: 字段组 ID。
        group_name: 字段组名称。
        field_list: 组内字段配置。
    """

    group_id: int = Field(description="字段组 ID")
    group_name: str = Field(description="字段组名称")
    field_list: list[StaffField] = Field(description="组内字段配置")


class StaffFieldsResponse(BaseResponse):
    """Staff Fields Response 字段.

    Attributes:
        group_list: 员工字段配置分组。
    """

    group_list: list[StaffFieldGroup] = Field(description="员工字段配置分组")


class GetStaffInfoResponse(StatusResponse):
    """获取员工花名册信息的返回字段.

    Attributes:
        field_info: 获取到的字段信息，参考字段信息说明。
    """

    field_info: list[JSONObject] = Field(
        description="获取到的字段信息，参考字段信息说明"
    )


class UpdateStaffInfoResponse(StatusResponse):
    """更新员工花名册信息的返回字段.

    Attributes:
        update_results: 更新字段的结果。
        remove_results: 删除字段组的结果。
        insert_result: 新增字段组的处理结果。
    """

    update_results: Optional[list[JSONObject]] = Field(
        None, description="更新字段的结果"
    )
    remove_results: Optional[list[JSONObject]] = Field(
        None, description="删除字段组的结果"
    )
    insert_result: Optional[list[JSONObject]] = Field(None, description="insert_result")
