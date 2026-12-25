"""客户朋友圈发表任务与互动接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ...models.external_contact.moment import (
    AddMomentTaskBody,
    AddMomentTaskResponse,
    CancelMomentTaskBody,
    GetMomentCommentsBody,
    GetMomentCommentsResponse,
    GetMomentCustomerListBody,
    GetMomentCustomerListResponse,
    GetMomentListBody,
    GetMomentListResponse,
    GetMomentSendResultBody,
    GetMomentSendResultResponse,
    GetMomentTaskBody,
    GetMomentTaskResponse,
    GetMomentTaskResultResponse,
)
from ...models.query import BoundedJobIdParams
from .. import WorkAPI


class MomentAPI(WorkAPI):
    """管理客户朋友圈发表任务与互动."""

    def add_moment_task(
        self, **fields: Unpack[AddMomentTaskBody]
    ) -> AddMomentTaskResponse:
        """接口英文名：add_moment_task.

        该接口用于创建发表任务。

        text 和 attachments 至少提供一项。

        https://developer.work.weixin.qq.com/document/path/95094

        Args:
            **fields: AddMomentTaskBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                text: 朋友圈正文，与 attachments 至少提供一项。须含 content。
                attachments: 与 text 至少提供一项。可选择最多 9 张图片、1 个视频或 1 个链接，类型不能混用。
                    每项可传 msgtype、image、link 等。
                visible_range: 指定的发表范围；若未指定，则表示执行者为应用可见范围内所有成员。
                    可传 sender_list、external_contact_list。

        Returns:
            AddMomentTaskResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/add_moment_task",
            json=self._checked_body(
                AddMomentTaskBody, fields, any_of=("text", "attachments")
            ),
            result_processor=response_parser(AddMomentTaskResponse),
        )

    def cancel_moment_task(
        self, **fields: Unpack[CancelMomentTaskBody]
    ) -> StatusResponse:
        """接口英文名：cancel_moment_task.

        该接口用于停止发表企业朋友圈。

        https://developer.work.weixin.qq.com/document/path/97612

        Args:
            **fields: CancelMomentTaskBody 定义的关键字参数。
                moment_id: 必填。朋友圈id，可通过接口获取朋友圈企业发表的列表。

        Returns:
            StatusResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/cancel_moment_task",
            json=self._checked_body(CancelMomentTaskBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get_moment_comments(
        self, **fields: Unpack[GetMomentCommentsBody]
    ) -> GetMomentCommentsResponse:
        """接口英文名：get_moment_comments.

        该接口用于获取客户朋友圈的互动数据。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentCommentsBody 定义的关键字参数。
                moment_id: 必填。朋友圈id,仅支持企业发表的朋友圈id。
                user_id: 必填。成员标识，协议字段 userid。

        Returns:
            GetMomentCommentsResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_comments",
            json=self._checked_body(GetMomentCommentsBody, fields),
            result_processor=response_parser(GetMomentCommentsResponse),
        )

    def get_moment_customer_list(
        self, **fields: Unpack[GetMomentCustomerListBody]
    ) -> GetMomentCustomerListResponse:
        """接口英文名：get_moment_customer_list.

        该接口用于获取客户朋友圈发表时选择的可见范围。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentCustomerListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                moment_id: 必填。朋友圈id,仅支持企业发表的朋友圈id。
                user_id: 必填。成员标识，协议字段 userid。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。

        Returns:
            GetMomentCustomerListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_customer_list",
            json=self._checked_body(GetMomentCustomerListBody, fields),
            result_processor=response_parser(GetMomentCustomerListResponse),
        )

    def get_moment_list(
        self, **fields: Unpack[GetMomentListBody]
    ) -> GetMomentListResponse:
        """接口英文名：get_moment_list.

        该接口用于获取企业全部的发表列表。

        查询跨度不能超过30天。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。朋友圈记录开始时间。Unix时间戳。
                end_time: 必填。朋友圈记录结束时间。Unix时间戳。
                creator: 朋友圈创建人的userid。
                filter_type: 朋友圈类型。0：企业发表 1：个人发表 2：所有，包括个人创建以及企业创建，默认情况下为所有类型。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。

        Returns:
            GetMomentListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_list",
            json=self._checked_body(
                GetMomentListBody,
                fields,
                max_days=30,
            ),
            result_processor=response_parser(GetMomentListResponse),
        )

    def get_moment_send_result(
        self, **fields: Unpack[GetMomentSendResultBody]
    ) -> GetMomentSendResultResponse:
        """接口英文名：get_moment_send_result.

        该接口用于获取客户朋友圈发表后的可见客户列表。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentSendResultBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                moment_id: 必填。朋友圈id,仅支持企业发表的朋友圈id。
                user_id: 必填。成员标识，协议字段 userid。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。

        Returns:
            GetMomentSendResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_send_result",
            json=self._checked_body(GetMomentSendResultBody, fields),
            result_processor=response_parser(GetMomentSendResultResponse),
        )

    def get_moment_task(
        self, **fields: Unpack[GetMomentTaskBody]
    ) -> GetMomentTaskResponse:
        """接口英文名：get_moment_task.

        该接口用于获取客户朋友圈企业发表的列表。

        https://developer.work.weixin.qq.com/document/path/93333

        Args:
            **fields: GetMomentTaskBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                moment_id: 必填。朋友圈id,仅支持企业发表的朋友圈id。
                cursor: 用于分页查询的游标，字符串类型，由上一次调用返回，首次调用可不填。
                limit: 返回的最大记录数，整型，最大值20，默认值20，超过最大值时取默认值。

        Returns:
            GetMomentTaskResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/get_moment_task",
            json=self._checked_body(GetMomentTaskBody, fields),
            result_processor=response_parser(GetMomentTaskResponse),
        )

    @renamed_keywords(jobid="job_id")
    def get_moment_task_result(self, *, job_id: str) -> GetMomentTaskResultResponse:
        """接口英文名：get_moment_task_result.

        该接口用于获取任务创建结果。

        https://developer.work.weixin.qq.com/document/path/95094

        Args:
            job_id: 提交任务时接口返回的任务 ID。

        Returns:
            GetMomentTaskResultResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "GET",
            "/cgi-bin/externalcontact/get_moment_task_result",
            allow_retry=True,
            params=BoundedJobIdParams(job_id=job_id).to_payload(),
            result_processor=response_parser(GetMomentTaskResultResponse),
        )
