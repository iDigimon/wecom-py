"""企业微信 meeting.record.transcript 接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ....models.meeting.record.transcript import (
    GetDetailBody,
    GetDetailResponse,
    GetParagraphListBody,
    GetParagraphListResponse,
    SearchBody,
    SearchResponse,
)
from ... import WorkAPI


class TranscriptAPI(WorkAPI):
    """企业微信 meeting.record.transcript 资源."""

    def get_detail(self, **fields: Unpack[GetDetailBody]) -> GetDetailResponse:
        """接口英文名：get_detail.

        该接口用于获取录制转写详情。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98211

        Args:
            **fields: GetDetailBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 record_file_id、meeting_id。

        Returns:
            GetDetailResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/transcript/get_detail",
            json=self._checked_body(GetDetailBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetDetailResponse),
        )

    def get_paragraph_list(
        self, **fields: Unpack[GetParagraphListBody]
    ) -> GetParagraphListResponse:
        """接口英文名：get_paragraph_list.

        该接口用于获取录制转写段落信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98212

        Args:
            **fields: GetParagraphListBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 record_file_id、meeting_id。

        Returns:
            GetParagraphListResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/transcript/get_paragraph_list",
            json=self._checked_body(GetParagraphListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetParagraphListResponse),
        )

    def search(self, **fields: Unpack[SearchBody]) -> SearchResponse:
        """接口英文名：search.

        该接口用于获取录制转写搜索结果。

        仅已配置在会议可调用列表中的自建应用可调用。

        https://developer.work.weixin.qq.com/document/path/98213

        Args:
            **fields: SearchBody 中的业务字段，嵌套对象使用协议字段名。必填字段为 record_file_id、meeting_id、text。

        Returns:
            SearchResponse 对象，保留微信返回的业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。
        """
        return self._request(
            "POST",
            "/cgi-bin/meeting/record/transcript/search",
            json=self._checked_body(SearchBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(SearchResponse),
        )
