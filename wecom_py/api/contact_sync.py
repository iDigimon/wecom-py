"""通讯录同步任务接口."""

from typing_extensions import Unpack

from ..core.models import StatusResponse
from ..core.request import renamed_keywords
from ..core.responses import response_parser
from ..models.contact_sync import (
    GetResultResponse,
    ReplacePartyBody,
    ReplacePartyResponse,
    ReplaceUserBody,
    ReplaceUserResponse,
    SyncUserBody,
    SyncUserResponse,
)
from ..models.query import AccessTokenParams, BoundedJobIdParams
from . import WorkAPI


class ContactSyncAPI(WorkAPI):
    """管理通讯录同步任务."""

    def finish_contact_sync(self, *, access_token: str) -> StatusResponse:
        """接口英文名：contact_sync_success.

        该接口用于设置通讯录同步完成。

        传入注册时取得的通讯录同步临时凭据。

        https://developer.work.weixin.qq.com/document/path/90584

        Args:
            access_token: 查询新企业注册状态返回的 contact_sync.access_token。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/sync/contact_sync_success",
            token_param="access_token",
            identities=("provider",),
            allow_retry=False,
            credential=None,
            params=AccessTokenParams(access_token=access_token).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(jobid="job_id")
    def get_result(self, *, job_id: str) -> GetResultResponse:
        """接口英文名：getresult.

        该接口用于查询通讯录批量导入任务的进度与结果。

        只能查询已提交的任务。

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
            identities=(
                "self-built",
                "customized",
                "third-party",
                "downstream",
                "customized-downstream",
                "contacts",
            ),
            allow_retry=True,
            params=BoundedJobIdParams(job_id=job_id).to_payload(),
            result_processor=response_parser(GetResultResponse),
        )

    def replace_party(self, **fields: Unpack[ReplacePartyBody]) -> ReplacePartyResponse:
        """接口英文名：replaceparty.

        该接口用于全量覆盖部门。

        仅具备通讯录写权限的通讯录同步助手或第三方通讯录应用可调用。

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
            identities=("contacts", "third-party"),
            json=self._checked_body(ReplacePartyBody, fields),
            result_processor=response_parser(ReplacePartyResponse),
        )

    def replace_user(self, **fields: Unpack[ReplaceUserBody]) -> ReplaceUserResponse:
        """接口英文名：replaceuser.

        该接口用于全量覆盖成员。

        仅具备通讯录写权限的通讯录同步助手或第三方通讯录应用可调用。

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
            identities=("contacts", "third-party"),
            json=self._checked_body(ReplaceUserBody, fields),
            result_processor=response_parser(ReplaceUserResponse),
        )

    def sync_user(self, **fields: Unpack[SyncUserBody]) -> SyncUserResponse:
        """接口英文名：syncuser.

        该接口用于增量更新成员。

        仅具备通讯录写权限的通讯录同步助手或第三方通讯录应用可调用。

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
            identities=("contacts", "third-party"),
            json=self._checked_body(SyncUserBody, fields),
            result_processor=response_parser(SyncUserResponse),
        )
