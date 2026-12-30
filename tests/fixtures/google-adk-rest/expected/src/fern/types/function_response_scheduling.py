

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FunctionResponseScheduling(enum.StrEnum):
    """
    Specifies how the response should be scheduled in the conversation.

    Only applicable to NON_BLOCKING function calls, is ignored otherwise. Defaults
    to WHEN_IDLE.
    """

    SCHEDULING_UNSPECIFIED = "SCHEDULING_UNSPECIFIED"
    SILENT = "SILENT"
    WHEN_IDLE = "WHEN_IDLE"
    INTERRUPT = "INTERRUPT"

    def visit(
        self,
        scheduling_unspecified: typing.Callable[[], T_Result],
        silent: typing.Callable[[], T_Result],
        when_idle: typing.Callable[[], T_Result],
        interrupt: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FunctionResponseScheduling.SCHEDULING_UNSPECIFIED:
            return scheduling_unspecified()
        if self is FunctionResponseScheduling.SILENT:
            return silent()
        if self is FunctionResponseScheduling.WHEN_IDLE:
            return when_idle()
        if self is FunctionResponseScheduling.INTERRUPT:
            return interrupt()
