

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetSystemLogsRequestLevel(enum.StrEnum):
    GENERAL = "general"
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"

    def visit(
        self,
        general: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetSystemLogsRequestLevel.GENERAL:
            return general()
        if self is GetSystemLogsRequestLevel.INFO:
            return info()
        if self is GetSystemLogsRequestLevel.WARNING:
            return warning()
        if self is GetSystemLogsRequestLevel.ERROR:
            return error()
