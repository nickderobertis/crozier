

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2ValetudoLogLevelRequestLevel(enum.StrEnum):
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
        if self is PutApiV2ValetudoLogLevelRequestLevel.TRACE:
            return trace()
        if self is PutApiV2ValetudoLogLevelRequestLevel.DEBUG:
            return debug()
        if self is PutApiV2ValetudoLogLevelRequestLevel.INFO:
            return info()
        if self is PutApiV2ValetudoLogLevelRequestLevel.WARN:
            return warn()
        if self is PutApiV2ValetudoLogLevelRequestLevel.ERROR:
            return error()
