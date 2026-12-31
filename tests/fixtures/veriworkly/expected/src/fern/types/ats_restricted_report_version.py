

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AtsRestrictedReportVersion(enum.StrEnum):
    ATS_V2 = "ats-v2"

    def visit(self, ats_v2: typing.Callable[[], T_Result]) -> T_Result:
        if self is AtsRestrictedReportVersion.ATS_V2:
            return ats_v2()
