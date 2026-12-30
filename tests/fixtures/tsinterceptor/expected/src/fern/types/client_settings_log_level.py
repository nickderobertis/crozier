

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClientSettingsLogLevel(enum.StrEnum):
    """
    The current log level for the client
    """

    ERROR = "error"
    WARN = "warn"
    INFO = "info"
    DEBUG = "debug"
    TRACE = "trace"

    def visit(
        self,
        error: typing.Callable[[], T_Result],
        warn: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
        debug: typing.Callable[[], T_Result],
        trace: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClientSettingsLogLevel.ERROR:
            return error()
        if self is ClientSettingsLogLevel.WARN:
            return warn()
        if self is ClientSettingsLogLevel.INFO:
            return info()
        if self is ClientSettingsLogLevel.DEBUG:
            return debug()
        if self is ClientSettingsLogLevel.TRACE:
            return trace()
