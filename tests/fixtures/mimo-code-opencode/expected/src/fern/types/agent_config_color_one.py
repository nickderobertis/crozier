

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentConfigColorOne(enum.StrEnum):
    PRIMARY = "primary"
    SECONDARY = "secondary"
    ACCENT = "accent"
    SUCCESS = "success"
    WARNING = "warning"
    ERROR = "error"
    INFO = "info"

    def visit(
        self,
        primary: typing.Callable[[], T_Result],
        secondary: typing.Callable[[], T_Result],
        accent: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AgentConfigColorOne.PRIMARY:
            return primary()
        if self is AgentConfigColorOne.SECONDARY:
            return secondary()
        if self is AgentConfigColorOne.ACCENT:
            return accent()
        if self is AgentConfigColorOne.SUCCESS:
            return success()
        if self is AgentConfigColorOne.WARNING:
            return warning()
        if self is AgentConfigColorOne.ERROR:
            return error()
        if self is AgentConfigColorOne.INFO:
            return info()
