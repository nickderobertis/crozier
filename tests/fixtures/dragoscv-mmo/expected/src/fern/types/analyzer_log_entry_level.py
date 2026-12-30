

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalyzerLogEntryLevel(enum.StrEnum):
    INFO = "info"
    WARN = "warn"
    ERROR = "error"
    DEBUG = "debug"

    def visit(
        self,
        info: typing.Callable[[], T_Result],
        warn: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        debug: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnalyzerLogEntryLevel.INFO:
            return info()
        if self is AnalyzerLogEntryLevel.WARN:
            return warn()
        if self is AnalyzerLogEntryLevel.ERROR:
            return error()
        if self is AnalyzerLogEntryLevel.DEBUG:
            return debug()
