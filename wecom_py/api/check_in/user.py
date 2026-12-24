"""打卡人员信息接口."""

from typing_extensions import Unpack

from ..._field_names import wire_body
from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.check_in.user import AddCheckInUserFaceBody
from .. import WorkAPI


class UserAPI(WorkAPI):
    """录入打卡人员的人脸信息."""

    def add_check_in_user_face(
        self, **fields: Unpack[AddCheckInUserFaceBody]
    ) -> StatusResponse:
        """接口英文名：addcheckinuserface.

        该接口用于录入打卡人员人脸信息。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/93378

        Args:
            **fields: AddCheckInUserFaceBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 成员标识，协议字段 userid。
                user_face: 需要录入的人脸图片数据，需要将图片数据base64处理后填入，对已录入的人脸会进行更新处理，协议字段 userface。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/checkin/addcheckinuserface",
            json=wire_body(AddCheckInUserFaceBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
