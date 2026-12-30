

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DebugEventLevel(enum.StrEnum):
    DEBUG = "debug"
    INFO = "info"
    WARN = "warn"
    ERROR = "error"

    def visit(
        self,
        debug: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
        warn: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DebugEventLevel.DEBUG:
            return debug()
        if self is DebugEventLevel.INFO:
            return info()
        if self is DebugEventLevel.WARN:
            return warn()
        if self is DebugEventLevel.ERROR:
            return error()
