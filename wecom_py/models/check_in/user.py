"""打卡人员信息的数据模型."""

from typing import Annotated

from pydantic import Field
from typing_extensions import TypedDict


class AddCheckInUserFaceBody(TypedDict, total=False):
    """录入打卡人员人脸信息的 JSON 业务字段.

    Attributes:
        user_id: 成员标识，协议字段 userid。
        user_face: 需要录入的人脸图片数据，需要将图片数据base64处理后填入，对已录入的人脸会进行更新处理，协议字段 userface。
    """

    user_id: Annotated[str, Field(alias="userid")]
    user_face: Annotated[str, Field(alias="userface")]
