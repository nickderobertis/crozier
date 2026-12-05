

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertCertainty(enum.StrEnum):
    OBSERVED = "Observed"
    LIKELY = "Likely"
    POSSIBLE = "Possible"
    UNLIKELY = "Unlikely"
    UNKNOWN = "Unknown"

    def visit(
        self,
        observed: typing.Callable[[], T_Result],
        likely: typing.Callable[[], T_Result],
        possible: typing.Callable[[], T_Result],
        unlikely: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertCertainty.OBSERVED:
            return observed()
        if self is AlertCertainty.LIKELY:
            return likely()
        if self is AlertCertainty.POSSIBLE:
            return possible()
        if self is AlertCertainty.UNLIKELY:
            return unlikely()
        if self is AlertCertainty.UNKNOWN:
            return unknown()
