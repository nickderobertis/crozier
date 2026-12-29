

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResourceFlagSeverity(enum.StrEnum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

    def visit(
        self,
        high: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResourceFlagSeverity.HIGH:
            return high()
        if self is ResourceFlagSeverity.MEDIUM:
            return medium()
        if self is ResourceFlagSeverity.LOW:
            return low()
