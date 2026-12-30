

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataReportStateStatus(enum.StrEnum):
    """
    Whether device report state is out of sync with Query response.
    """

    RSS_UNSPECIFIED = "RSS_UNSPECIFIED"
    RSS_IN_SYNC = "RSS_IN_SYNC"
    RSS_OUT_OF_SYNC = "RSS_OUT_OF_SYNC"

    def visit(
        self,
        rss_unspecified: typing.Callable[[], T_Result],
        rss_in_sync: typing.Callable[[], T_Result],
        rss_out_of_sync: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataReportStateStatus.RSS_UNSPECIFIED:
            return rss_unspecified()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataReportStateStatus.RSS_IN_SYNC:
            return rss_in_sync()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataReportStateStatus.RSS_OUT_OF_SYNC:
            return rss_out_of_sync()
