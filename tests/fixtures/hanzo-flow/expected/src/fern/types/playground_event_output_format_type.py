

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlaygroundEventOutputFormatType(enum.StrEnum):
    DEFAULT = "default"
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PlaygroundEventOutputFormatType.DEFAULT:
            return default()
        if self is PlaygroundEventOutputFormatType.ERROR:
            return error()
        if self is PlaygroundEventOutputFormatType.WARNING:
            return warning()
        if self is PlaygroundEventOutputFormatType.INFO:
            return info()
