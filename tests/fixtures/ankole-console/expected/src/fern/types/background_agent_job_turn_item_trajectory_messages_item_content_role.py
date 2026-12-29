

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundAgentJobTurnItemTrajectoryMessagesItemContentRole(enum.StrEnum):
    TOOL = "tool"

    def visit(self, tool: typing.Callable[[], T_Result]) -> T_Result:
        if self is BackgroundAgentJobTurnItemTrajectoryMessagesItemContentRole.TOOL:
            return tool()
