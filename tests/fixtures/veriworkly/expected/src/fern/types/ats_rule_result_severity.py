

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AtsRuleResultSeverity(enum.StrEnum):
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"

    def visit(
        self,
        info: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AtsRuleResultSeverity.INFO:
            return info()
        if self is AtsRuleResultSeverity.WARNING:
            return warning()
        if self is AtsRuleResultSeverity.ERROR:
            return error()
