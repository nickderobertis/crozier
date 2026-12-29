

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExtractConfigPriority(enum.StrEnum):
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
        if self is ExtractConfigPriority.LOW:
            return low()
        if self is ExtractConfigPriority.MEDIUM:
            return medium()
        if self is ExtractConfigPriority.HIGH:
            return high()
        if self is ExtractConfigPriority.CRITICAL:
            return critical()
