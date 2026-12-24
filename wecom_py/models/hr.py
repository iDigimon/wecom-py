"""企业微信 hr 数据模型."""

from typing import Annotated, Optional

from pydantic import AliasChoices, Field
from typing_extensions import Required, TypedDict

from ..core.models import BaseResponse, JSONObject, RequestFields, StatusResponse


class StaffFieldId(RequestFields, total=False):
    """花名册字段在请求列表中的定位信息，使用协议原名.

    Attributes:
        fieldid: 必填。通过 get_fields 查询的花名册字段 ID。
        sub_idx: 可重复字段组中的下标，默认 0，非重复字段填 0。
    """

    fieldid: Required[int]
    sub_idx: int


class StaffPhone(RequestFields, total=False):
    """花名册中的电话号码.

    Attributes:
        value_country_code: 电话区号。
        value_mobile: 电话号码。清空号码时可传空字符串。
    """

    value_country_code: str
    value_mobile: str


class StaffFieldUpdate(StaffFieldId, total=False):
    """更新或插入花名册字段，按字段类型提供对应的值.

    Attributes:
        value_string: 字符串字段的新值。
        value_uint64: 64 位非负整数。
        value_uint32: 32 位非负整数，例如枚举选项的值。
        value_int64: 64 位有符号整数。
        value_mobile: 电话区号及号码。
    """

    value_string: str
    value_uint64: int
    value_uint32: int
    value_int64: int
    value_mobile: StaffPhone


class RemoveStaffGroup(RequestFields):
    """要删除的可重复字段组.

    Attributes:
        group_type: 人事档案字段组类型。
        sub_idx: 要删除的字段组下标。
    """

    group_type: int
    sub_idx: int


class InsertStaffGroup(RequestFields, total=False):
    """要新增的可重复字段组.

    Attributes:
        group_type: 必填。人事档案字段组类型。
        item: 新组内的字段及其值，忽略各字段的 sub_idx。
    """

    group_type: Required[int]
    item: list[StaffFieldUpdate]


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
    """更新花名册时至少提供一种更改.

    Attributes:
        user_id: 成员标识，协议字段 userid，必填，最短长度 1。
        update_items: 按字段 ID 更新、增加或清空单个字段。
        remove_items: 按字段组类型和下标整组删除。
        insert_items: 增加新的可重复字段组及其字段值。
    """

    user_id: Required[Annotated[str, Field(alias="userid", min_length=1)]]
    update_items: list[StaffFieldUpdate]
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
        insert_results: 增加字段组的处理结果。
    """

    update_results: Optional[list[JSONObject]] = Field(
        None, description="更新字段的结果"
    )
    remove_results: Optional[list[JSONObject]] = Field(
        None, description="删除字段组的结果"
    )
    insert_result: Optional[list[JSONObject]] = Field(None, description="insert_result")
    insert_results: Optional[list[JSONObject]] = Field(
        None, description="增加字段组的处理结果"
    )
