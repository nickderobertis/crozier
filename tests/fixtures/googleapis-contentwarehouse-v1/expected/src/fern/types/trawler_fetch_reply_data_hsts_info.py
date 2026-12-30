

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchReplyDataHstsInfo(enum.StrEnum):
    """
    Set to: o HSTS_STATUS_NONE if there was no HSTS policy match for the URL's host. o HSTS_STATUS_AVAILABLE if there was an HSTS policy, but the URL was not rewritten from HTTP to HTTPS because enable_hsts was not set in client capability config. o HSTS_STATUS_REWRITTEN if the HSTS policy was followed and url was rewritten from HTTP to HTTPS. This field only pertains to the current URL fetch and does not explain a redirect's HSTS status. However, FetchReplyData.Redirects have their own HSTSInfo.
    """

    HSTS_STATUS_NONE = "HSTS_STATUS_NONE"
    HSTS_STATUS_AVAILABLE = "HSTS_STATUS_AVAILABLE"
    HSTS_STATUS_REWRITTEN = "HSTS_STATUS_REWRITTEN"

    def visit(
        self,
        hsts_status_none: typing.Callable[[], T_Result],
        hsts_status_available: typing.Callable[[], T_Result],
        hsts_status_rewritten: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerFetchReplyDataHstsInfo.HSTS_STATUS_NONE:
            return hsts_status_none()
        if self is TrawlerFetchReplyDataHstsInfo.HSTS_STATUS_AVAILABLE:
            return hsts_status_available()
        if self is TrawlerFetchReplyDataHstsInfo.HSTS_STATUS_REWRITTEN:
            return hsts_status_rewritten()
