

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogLevel(enum.StrEnum):
    """
    Log level
    """

    VERBOSE = "verbose"
    DEBUG = "debug"
    LOG = "log"
    WARN = "warn"
    ERROR = "error"
    FATAL = "fatal"

    def visit(
        self,
        verbose: typing.Callable[[], T_Result],
        debug: typing.Callable[[], T_Result],
        log: typing.Callable[[], T_Result],
        warn: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        fatal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogLevel.VERBOSE:
            return verbose()
        if self is LogLevel.DEBUG:
            return debug()
        if self is LogLevel.LOG:
            return log()
        if self is LogLevel.WARN:
            return warn()
        if self is LogLevel.ERROR:
            return error()
        if self is LogLevel.FATAL:
            return fatal()
