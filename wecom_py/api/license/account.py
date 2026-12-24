"""接口许可账号与激活码接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ...models.license.account import (
    ActiveAccountBody,
    ActiveAccountByTypeBody,
    BatchActiveAccountBody,
    BatchActiveAccountResponse,
    BatchGetActiveInfoByCodeBody,
    BatchGetActiveInfoByCodeResponse,
    BatchShareActiveCodeBody,
    BatchShareActiveCodeResponse,
    BatchTransferLicenseBody,
    BatchTransferLicenseResponse,
    GetActiveInfoByCodeBody,
    GetActiveInfoByCodeResponse,
    GetActiveInfoByUserBody,
    GetActiveInfoByUserResponse,
    ListActivedAccountBody,
    ListActivedAccountResponse,
)
from .. import WorkAPI


class AccountAPI(WorkAPI):
    """管理接口许可账号与激活码."""

    def active_account(self, **fields: Unpack[ActiveAccountBody]) -> StatusResponse:
        """接口英文名：active_account.

        该接口用于激活账号。

        https://developer.work.weixin.qq.com/document/path/95553

        Args:
            **fields: ActiveAccountBody 定义的关键字参数。
                active_code: 必填。账号激活码。
                corp_id: 必填。激活码所属企业corpid，协议字段 corpid。
                user_id: 必填。成员标识，协议字段 userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/active_account",
            json=self._checked_body(ActiveAccountBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def active_account_by_type(
        self, **fields: Unpack[ActiveAccountByTypeBody]
    ) -> StatusResponse:
        """接口英文名：active_account_by_type.

        该接口用于指定账号类型激活。

        https://developer.work.weixin.qq.com/document/path/95553

        Args:
            **fields: ActiveAccountByTypeBody 定义的关键字参数。
                type: 必填。账号类型。1：基础账号 2：互通账号。
                corp_id: 必填。激活码所属企业corpid，协议字段 corpid。
                user_id: 必填。成员标识，协议字段 userid。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/active_account_by_type",
            json=self._checked_body(ActiveAccountByTypeBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def batch_active_account(
        self, **fields: Unpack[BatchActiveAccountBody]
    ) -> BatchActiveAccountResponse:
        """接口英文名：batch_active_account.

        该接口用于批量激活账号。

        https://developer.work.weixin.qq.com/document/path/95553

        Args:
            **fields: BatchActiveAccountBody 定义的关键字参数。
                corp_id: 必填。激活码所属企业corpid，协议字段 corpid。
                active_list: 必填。需要激活的账号列表。每项须含 active_code、userid。

        Returns:
            BatchActiveAccountResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/batch_active_account",
            json=self._checked_body(BatchActiveAccountBody, fields),
            credential="provider",
            result_processor=response_parser(BatchActiveAccountResponse),
        )

    def batch_get_active_info_by_code(
        self, **fields: Unpack[BatchGetActiveInfoByCodeBody]
    ) -> BatchGetActiveInfoByCodeResponse:
        """接口英文名：batch_get_active_info_by_code.

        该接口用于批量获取激活码详情。

        https://developer.work.weixin.qq.com/document/path/95552

        Args:
            **fields: BatchGetActiveInfoByCodeBody 定义的关键字参数。
                corp_id: 必填。要查询的企业的corpid，协议字段 corpid。
                active_code_list: 必填。激活码列表，最多不超过1000个。

        Returns:
            BatchGetActiveInfoByCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/batch_get_active_info_by_code",
            json=self._checked_body(BatchGetActiveInfoByCodeBody, fields),
            credential="provider",
            result_processor=response_parser(BatchGetActiveInfoByCodeResponse),
        )

    def batch_share_active_code(
        self, **fields: Unpack[BatchShareActiveCodeBody]
    ) -> BatchShareActiveCodeResponse:
        """接口英文名：batch_share_active_code.

        该接口用于分配激活码给下游/下级企业。

        https://developer.work.weixin.qq.com/document/path/96059

        Args:
            **fields: BatchShareActiveCodeBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                from_corp_id: 必填。上游/上级企业corpid，协议字段 from_corpid。
                to_corp_id: 必填。下游/下级企业corpid，协议字段 to_corpid。
                share_list: 必填。分配的接口许可列表。
                    每次分配激活码不可超过1000个，且每次分配给下游/下级企业的激活码数不可超过上下游/企业互联通讯录中该下游企业人数的2倍。
                    每项须含 active_code。
                corp_link_type: 分配场景，0 表示上下游，1 表示企业互联，默认 0。

        Returns:
            BatchShareActiveCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/batch_share_active_code",
            json=self._checked_body(BatchShareActiveCodeBody, fields),
            credential="provider",
            result_processor=response_parser(BatchShareActiveCodeResponse),
        )

    def batch_transfer_license(
        self, **fields: Unpack[BatchTransferLicenseBody]
    ) -> BatchTransferLicenseResponse:
        """接口英文名：batch_transfer_license.

        该接口用于账号继承。

        https://developer.work.weixin.qq.com/document/path/95673

        Args:
            **fields: BatchTransferLicenseBody 定义的关键字参数。
                corp_id: 必填。待绑定激活的成员所属企业corpid，协议字段 corpid。
                transfer_list: 必填。继承信息列表。每项须含 handover_userid、takeover_userid。

        Returns:
            BatchTransferLicenseResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/batch_transfer_license",
            json=self._checked_body(BatchTransferLicenseBody, fields),
            credential="provider",
            result_processor=response_parser(BatchTransferLicenseResponse),
        )

    def get_active_info_by_code(
        self, **fields: Unpack[GetActiveInfoByCodeBody]
    ) -> GetActiveInfoByCodeResponse:
        """接口英文名：get_active_info_by_code.

        该接口用于获取激活码详情。

        https://developer.work.weixin.qq.com/document/path/95552

        Args:
            **fields: GetActiveInfoByCodeBody 定义的关键字参数。
                corp_id: 必填。要查询的企业的corpid，协议字段 corpid。
                active_code: 必填。激活码。

        Returns:
            GetActiveInfoByCodeResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/get_active_info_by_code",
            json=self._checked_body(GetActiveInfoByCodeBody, fields),
            credential="provider",
            result_processor=response_parser(GetActiveInfoByCodeResponse),
        )

    def get_active_info_by_user(
        self, **fields: Unpack[GetActiveInfoByUserBody]
    ) -> GetActiveInfoByUserResponse:
        """接口英文名：get_active_info_by_user.

        该接口用于获取成员的激活详情。

        https://developer.work.weixin.qq.com/document/path/95555

        Args:
            **fields: GetActiveInfoByUserBody 定义的关键字参数。
                corp_id: 必填。企业corpid，协议字段 corpid。
                user_id: 必填。成员标识，协议字段 userid。

        Returns:
            GetActiveInfoByUserResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/get_active_info_by_user",
            json=self._checked_body(GetActiveInfoByUserBody, fields),
            credential="provider",
            result_processor=response_parser(GetActiveInfoByUserResponse),
        )

    def list_actived_account(
        self, **fields: Unpack[ListActivedAccountBody]
    ) -> ListActivedAccountResponse:
        """接口英文名：list_actived_account.

        该接口用于获取企业的账号列表。

        https://developer.work.weixin.qq.com/document/path/95544

        Args:
            **fields: ListActivedAccountBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                corp_id: 必填。企业corpid。若为上下游场景，为上游企业corpid，协议字段 corpid。
                limit: 返回的最大记录数，整型，最大值1000，默认值500。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。

        Returns:
            ListActivedAccountResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/license/list_actived_account",
            json=self._checked_body(ListActivedAccountBody, fields),
            credential="provider",
            result_processor=response_parser(ListActivedAccountResponse),
        )
