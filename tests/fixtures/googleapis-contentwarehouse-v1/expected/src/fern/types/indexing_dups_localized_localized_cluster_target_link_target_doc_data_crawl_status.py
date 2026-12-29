

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataCrawlStatus(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    CONTENT = "CONTENT"
    ROBOTED = "ROBOTED"
    ERROR = "ERROR"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        content: typing.Callable[[], T_Result],
        roboted: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataCrawlStatus.UNKNOWN:
            return unknown()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataCrawlStatus.CONTENT:
            return content()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataCrawlStatus.ROBOTED:
            return roboted()
        if self is IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocDataCrawlStatus.ERROR:
            return error()
