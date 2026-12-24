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
from ..models.query import BoundedJobIdParams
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
            params=BoundedJobIdParams(job_id=job_id).to_payload(),
            result_processor=response_parser(GetResultResponse),
        )

    def invite(self, **fields: Unpack[InviteBody]) -> InviteResponse:
        """接口英文名：invite.

        该接口用于邀请成员。

        user、party 和 tag 至少提供一个非空列表。

        https://developer.work.weixin.qq.com/document/path/90975

        Args:
            **fields: InviteBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user: 成员ID列表, 最多支持1000个。
                party: 部门ID列表，最多支持100个。
                tag: 标签ID列表，最多支持100个。

        Returns:
            InviteResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/batch/invite",
            json=wire_body(
                InviteBody,
                fields,
                any_of=("user", "party", "tag"),
            ),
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
            **fields: OpenUserIdToUserIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_user_id_list: 必填。open_userid列表，最多不超过1000个。
                    必须是source_agentid对应的应用所获取，协议字段 open_userid_list。
                source_agent_id: 企业授权的代开发自建应用或第三方应用的agentid，协议字段 source_agentid。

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
            **fields: ReplacePartyBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                media_id: 必填。上传的csv文件的media_id。
                callback: 回调信息。如填写该项则任务完成后，通过callback推送事件给企业。具体请参考应用回调模式中的相应选项。
                    可传 url、token、encodingaeskey。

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
            **fields: ReplaceUserBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                media_id: 必填。上传的csv文件的media_id。
                to_invite: 是否邀请新建的成员使用企业微信（将通过微信服务通知或短信或邮件下发邀请，每天自动下发一次，最多持续3个工作日），
                    默认值为true。
                callback: 回调信息。如填写该项则任务完成后，通过callback推送事件给企业。具体请参考应用回调模式中的相应选项。
                    可传 url、token、encodingaeskey。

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
            **fields: SyncUserBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                media_id: 必填。上传的csv文件的media_id。
                to_invite: 是否邀请新建的成员使用企业微信（将通过微信服务通知或短信或邮件下发邀请，每天自动下发一次，最多持续3个工作日），
                    默认值为true。
                callback: 回调信息。如填写该项则任务完成后，通过callback推送事件给企业。具体请参考应用回调模式中的相应选项。
                    可传 url、token、encodingaeskey。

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
            **fields: UserIdToOpenUserIdBody 定义的关键字参数。
                user_id_list: 必填。获取到的成员ID列表，最多不超过1000个，协议字段 userid_list。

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
