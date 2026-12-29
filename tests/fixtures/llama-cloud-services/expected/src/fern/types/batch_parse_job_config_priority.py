

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchParseJobConfigPriority(enum.StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

    def visit(
        self,
        low: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        critical: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchParseJobConfigPriority.LOW:
            return low()
        if self is BatchParseJobConfigPriority.MEDIUM:
            return medium()
        if self is BatchParseJobConfigPriority.HIGH:
            return high()
        if self is BatchParseJobConfigPriority.CRITICAL:
            return critical()
