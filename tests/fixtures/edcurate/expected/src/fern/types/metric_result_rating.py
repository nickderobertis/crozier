

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetricResultRating(enum.StrEnum):
    STRONG = "strong"
    ADEQUATE = "adequate"
    WEAK = "weak"

    def visit(
        self,
        strong: typing.Callable[[], T_Result],
        adequate: typing.Callable[[], T_Result],
        weak: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MetricResultRating.STRONG:
            return strong()
        if self is MetricResultRating.ADEQUATE:
            return adequate()
        if self is MetricResultRating.WEAK:
            return weak()
