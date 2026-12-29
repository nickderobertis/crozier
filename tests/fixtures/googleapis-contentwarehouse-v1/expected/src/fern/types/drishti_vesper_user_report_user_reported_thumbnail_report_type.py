

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiVesperUserReportUserReportedThumbnailReportType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    RACY = "RACY"

    def visit(self, unknown: typing.Callable[[], T_Result], racy: typing.Callable[[], T_Result]) -> T_Result:
        if self is DrishtiVesperUserReportUserReportedThumbnailReportType.UNKNOWN:
            return unknown()
        if self is DrishtiVesperUserReportUserReportedThumbnailReportType.RACY:
            return racy()
