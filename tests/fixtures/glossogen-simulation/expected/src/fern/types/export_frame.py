

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExportFrame(enum.StrEnum):
    """
    One CSV table shape an export can emit.
    """

    RUN_LEVEL = "run_level"
    ROUND_LEVEL = "round_level"
    AGENT_LEVEL = "agent_level"
    MESSAGE_LEVEL = "message_level"
    ROUND_CONTEXT = "round_context"

    def visit(
        self,
        run_level: typing.Callable[[], T_Result],
        round_level: typing.Callable[[], T_Result],
        agent_level: typing.Callable[[], T_Result],
        message_level: typing.Callable[[], T_Result],
        round_context: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExportFrame.RUN_LEVEL:
            return run_level()
        if self is ExportFrame.ROUND_LEVEL:
            return round_level()
        if self is ExportFrame.AGENT_LEVEL:
            return agent_level()
        if self is ExportFrame.MESSAGE_LEVEL:
            return message_level()
        if self is ExportFrame.ROUND_CONTEXT:
            return round_context()
