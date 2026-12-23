"""企业微信 meeting.enroll 接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from ...models.meeting.enroll import (
    ApproveBody,
    ApproveResponse,
    DeleteBody,
    DeleteResponse,
    GetConfigBody,
    GetConfigResponse,
    ImportBody,
    ImportResponse,
    ListBody,
    ListResponse,
    QueryByTmpOpenIdBody,
    QueryByTmpOpenIdResponse,
    SetConfigBody,
    SetConfigResponse,
)
from .. import WorkAPI


class EnrollAPI(WorkAPI):
    """企业微信 meeting.enroll 资源."""

    def approve(self, **fields: Unpack[ApproveBody]) -> ApproveResponse:
        """接口英文名：approve.

        该接口用于审批会议报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98807

        Args:
            **fields: ApproveBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                action: 必填。1 取消批准并恢复为待审批，2 拒绝，3 批准。
                enroll_id_list: 必填。报名ID列表。

        Returns:
            ApproveResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/enroll/approve",
            json=self._checked_body(ApproveBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ApproveResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> DeleteResponse:
        """接口英文名：delete.

        该接口用于删除会议报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98817

        Args:
            **fields: DeleteBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                enroll_id_list: 必填。报名ID列表。每项须含 enroll_id。

        Returns:
            DeleteResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/enroll/delete",
            json=self._checked_body(DeleteBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(DeleteResponse),
        )

    def get_config(self, **fields: Unpack[GetConfigBody]) -> GetConfigResponse:
        """接口英文名：get_config.

        该接口用于获取会议报名配置。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98800

        Args:
            **fields: GetConfigBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。

        Returns:
            GetConfigResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/enroll/get_config",
            json=self._checked_body(GetConfigBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetConfigResponse),
        )

    def import_(self, **fields: Unpack[ImportBody]) -> ImportResponse:
        """接口英文名：import.

        该接口用于导入会议报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98816

        Args:
            **fields: ImportBody 定义的关键字参数。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                enroll_list: 必填。报名成员列表。每项可传 userid、area、phone_number 等。

        Returns:
            ImportResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/enroll/import",
            json=self._checked_body(ImportBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ImportResponse),
        )

    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取会议报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98810

        Args:
            **fields: ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                status: 审批状态筛选字段，默认返回全部。审批状态：0：全部。1：待审批。2：已拒绝。3：已批准。
                cursor: 分页查询用，将上一个请求返回的next_cursor字段传入。第一次查询时可不传值。
                limit: 分页大小，最大50条。默认值为50。

        Returns:
            ListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/enroll/list",
            json=self._checked_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    def query_by_tmp_open_id(
        self, **fields: Unpack[QueryByTmpOpenIdBody]
    ) -> QueryByTmpOpenIdResponse:
        """接口英文名：query_by_tmp_openid.

        该接口用于获取会议成员报名 ID。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98794

        Args:
            **fields: QueryByTmpOpenIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                tmp_open_id_list: 必填。当场会议的成员临时 ID（适用于所有成员）数组，单次最多支持500条，
                    协议字段 tmp_openid_list。
                sorting_rules: 查询报名 ID 的排序规则。当该账号存在多条报名记录（手机号导入、手动报名等）时，该接口返回的顺序。
                    1：优先查询手机号导入报名，再查询成员手动报名，默认值。2：优先查询成员手动报名，再查手机号导入。

        Returns:
            QueryByTmpOpenIdResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/enroll/query_by_tmp_openid",
            json=self._checked_body(QueryByTmpOpenIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(QueryByTmpOpenIdResponse),
        )

    def set_config(self, **fields: Unpack[SetConfigBody]) -> SetConfigResponse:
        """接口英文名：set_config.

        该接口用于修改会议报名配置。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98797

        Args:
            **fields: SetConfigBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                meeting_id: 必填。会议ID，协议字段 meetingid。
                approve_type: 审批类型：1：自动审批，默认自动审批。2：手动审批。
                is_collect_question: 是否收集问题：1：不收集，默认不收集问题。2：收集。
                no_registration_needed_for_staff: 传 True 免除本企业成员报名。默认 False，所有成员均须报名。
                question_list: 报名问题列表，非特殊问题按传入的顺序排序，特殊问题会优先放在最前面，仅开启收集问题时有效。
                    每项可传 is_required、question_type、question_title 等。

        Returns:
            SetConfigResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/enroll/set_config",
            json=self._checked_body(SetConfigBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(SetConfigResponse),
        )
