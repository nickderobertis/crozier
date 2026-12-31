

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorTaxonomyEntrySeverity(enum.StrEnum):
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    FATAL = "fatal"

    def visit(
        self,
        info: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        fatal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorTaxonomyEntrySeverity.INFO:
            return info()
        if self is ErrorTaxonomyEntrySeverity.WARNING:
            return warning()
        if self is ErrorTaxonomyEntrySeverity.ERROR:
            return error()
        if self is ErrorTaxonomyEntrySeverity.FATAL:
            return fatal()
