

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthFindingSeverity(enum.StrEnum):
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"

    def visit(
        self,
        error: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HealthFindingSeverity.ERROR:
            return error()
        if self is HealthFindingSeverity.WARNING:
            return warning()
        if self is HealthFindingSeverity.INFO:
            return info()
