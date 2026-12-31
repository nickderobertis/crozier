

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigurationLogLevel(enum.StrEnum):
    TRACE = "trace"
    DEBUG = "debug"
    INFO = "info"
    WARN = "warn"
    ERROR = "error"

    def visit(
        self,
        trace: typing.Callable[[], T_Result],
        debug: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
        warn: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConfigurationLogLevel.TRACE:
            return trace()
        if self is ConfigurationLogLevel.DEBUG:
            return debug()
        if self is ConfigurationLogLevel.INFO:
            return info()
        if self is ConfigurationLogLevel.WARN:
            return warn()
        if self is ConfigurationLogLevel.ERROR:
            return error()
