

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertSeverity(enum.StrEnum):
    EXTREME = "Extreme"
    SEVERE = "Severe"
    MODERATE = "Moderate"
    MINOR = "Minor"
    UNKNOWN = "Unknown"

    def visit(
        self,
        extreme: typing.Callable[[], T_Result],
        severe: typing.Callable[[], T_Result],
        moderate: typing.Callable[[], T_Result],
        minor: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertSeverity.EXTREME:
            return extreme()
        if self is AlertSeverity.SEVERE:
            return severe()
        if self is AlertSeverity.MODERATE:
            return moderate()
        if self is AlertSeverity.MINOR:
            return minor()
        if self is AlertSeverity.UNKNOWN:
            return unknown()
