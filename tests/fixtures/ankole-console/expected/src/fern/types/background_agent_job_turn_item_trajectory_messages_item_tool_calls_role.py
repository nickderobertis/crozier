

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsRole(enum.StrEnum):
    ASSISTANT = "assistant"

    def visit(self, assistant: typing.Callable[[], T_Result]) -> T_Result:
        if self is BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsRole.ASSISTANT:
            return assistant()
