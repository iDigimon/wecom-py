"""企业微信 batch 接口."""

from typing_extensions import Unpack

from .._field_names import wire_body
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.batch import (
    GetResultResponse,
    InviteBody,
    InviteResponse,
    OpenUserIdToUserIdBody,
    OpenUserIdToUserIdResponse,
    ReplacePartyBody,
    ReplacePartyResponse,
    ReplaceUserBody,
    ReplaceUserResponse,
    SyncUserBody,
    SyncUserResponse,
    UserIdToOpenUserIdBody,
    UserIdToOpenUserIdResponse,
)
from ..models.query import JobIdParams
from . import WorkAPI


class BatchAPI(WorkAPI):
    """企业微信 batch 资源."""

    @renamed_keywords(jobid="job_id")
    def get_result(self, *, job_id: str) -> GetResultResponse:
        """接口英文名：getresult.

        该接口用于获取异步任务结果。

        https://developer.work.weixin.qq.com/document/path/90983

        Args:
            job_id: 提交任务时接口返回的任务 ID。

        Returns:
            GetResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/batch/getresult",
            params=JobIdParams(job_id=job_id).to_payload(),
            result_processor=response_parser(GetResultResponse),
        )

    def invite(self, **fields: Unpack[InviteBody]) -> InviteResponse:
        """接口英文名：invite.

        该接口用于邀请成员。

        https://developer.work.weixin.qq.com/document/path/90975

        Args:
            **fields: InviteBody 中的业务字段，嵌套对象使用协议字段名。

        Returns:
            InviteResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/invite",
            json=wire_body(InviteBody, fields),
            result_processor=response_parser(InviteResponse),
        )

    def open_user_id_to_user_id(
        self, **fields: Unpack[OpenUserIdToUserIdBody]
    ) -> OpenUserIdToUserIdResponse:
        """接口英文名：openuserid_to_userid.

        该接口用于将服务商或机器人的密文成员 ID 转为企业 userid。

        代开发应用、第三方应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/95884

        Args:
            **fields: OpenUserIdToUserIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 open_user_id_list。

        Returns:
            OpenUserIdToUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/openuserid_to_userid",
            json=self._checked_body(OpenUserIdToUserIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(OpenUserIdToUserIdResponse),
        )

    def replace_party(self, **fields: Unpack[ReplacePartyBody]) -> ReplacePartyResponse:
        """接口英文名：replaceparty.

        该接口用于全量覆盖部门。

        https://developer.work.weixin.qq.com/document/path/90982

        Args:
            **fields: ReplacePartyBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 media_id。

        Returns:
            ReplacePartyResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/replaceparty",
            json=self._checked_body(ReplacePartyBody, fields),
            result_processor=response_parser(ReplacePartyResponse),
        )

    def replace_user(self, **fields: Unpack[ReplaceUserBody]) -> ReplaceUserResponse:
        """接口英文名：replaceuser.

        该接口用于全量覆盖成员。

        https://developer.work.weixin.qq.com/document/path/90981

        Args:
            **fields: ReplaceUserBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 media_id。

        Returns:
            ReplaceUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/replaceuser",
            json=self._checked_body(ReplaceUserBody, fields),
            result_processor=response_parser(ReplaceUserResponse),
        )

    def sync_user(self, **fields: Unpack[SyncUserBody]) -> SyncUserResponse:
        """接口英文名：syncuser.

        该接口用于增量更新成员。

        https://developer.work.weixin.qq.com/document/path/90980

        Args:
            **fields: SyncUserBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 media_id。

        Returns:
            SyncUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/syncuser",
            json=self._checked_body(SyncUserBody, fields),
            result_processor=response_parser(SyncUserResponse),
        )

    def user_id_to_open_user_id(
        self, **fields: Unpack[UserIdToOpenUserIdBody]
    ) -> UserIdToOpenUserIdResponse:
        """接口英文名：userid_to_openuserid.

        该接口用于将企业 userid 转为服务商的 open_userid。

        自建应用暂不支持此接口。

        https://developer.work.weixin.qq.com/document/path/96516

        Args:
            **fields: UserIdToOpenUserIdBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 user_id_list。

        Returns:
            UserIdToOpenUserIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/userid_to_openuserid",
            json=self._checked_body(UserIdToOpenUserIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(UserIdToOpenUserIdResponse),
        )
