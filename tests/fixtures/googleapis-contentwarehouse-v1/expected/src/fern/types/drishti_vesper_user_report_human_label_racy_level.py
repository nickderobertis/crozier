

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiVesperUserReportHumanLabelRacyLevel(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    SAFE = "SAFE"
    BORDERLINE = "BORDERLINE"
    SEXUAL = "SEXUAL"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        safe: typing.Callable[[], T_Result],
        borderline: typing.Callable[[], T_Result],
        sexual: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DrishtiVesperUserReportHumanLabelRacyLevel.UNKNOWN:
            return unknown()
        if self is DrishtiVesperUserReportHumanLabelRacyLevel.SAFE:
            return safe()
        if self is DrishtiVesperUserReportHumanLabelRacyLevel.BORDERLINE:
            return borderline()
        if self is DrishtiVesperUserReportHumanLabelRacyLevel.SEXUAL:
            return sexual()
