

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JudgmentResultConfidence(enum.StrEnum):
    HIGH = "high"
    MODERATE = "moderate"
    LOW = "low"

    def visit(
        self,
        high: typing.Callable[[], T_Result],
        moderate: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JudgmentResultConfidence.HIGH:
            return high()
        if self is JudgmentResultConfidence.MODERATE:
            return moderate()
        if self is JudgmentResultConfidence.LOW:
            return low()
