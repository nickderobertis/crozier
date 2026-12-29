

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogLevelLevel(enum.StrEnum):
    """
    Log level
    """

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
        if self is LogLevelLevel.DEBUG:
            return debug()
        if self is LogLevelLevel.INFO:
            return info()
        if self is LogLevelLevel.WARN:
            return warn()
        if self is LogLevelLevel.ERROR:
            return error()
