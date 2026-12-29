

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchReplyDataRedirectsHstsInfo(enum.StrEnum):
    """
    This specifies if the url in a redirect was rewritten to HTTPS because of an HSTS policy for the domain. See comments on FetchReplyData.HSTSInfo for how this field's values. A redirect that was rewritten with HSTS will have HSTS_STATUS_REWRITTEN ## here.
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
        if self is TrawlerFetchReplyDataRedirectsHstsInfo.HSTS_STATUS_NONE:
            return hsts_status_none()
        if self is TrawlerFetchReplyDataRedirectsHstsInfo.HSTS_STATUS_AVAILABLE:
            return hsts_status_available()
        if self is TrawlerFetchReplyDataRedirectsHstsInfo.HSTS_STATUS_REWRITTEN:
            return hsts_status_rewritten()
