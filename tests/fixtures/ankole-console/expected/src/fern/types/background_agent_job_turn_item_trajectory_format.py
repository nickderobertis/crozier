

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundAgentJobTurnItemTrajectoryFormat(enum.StrEnum):
    ANKOLE_CHATML = "ankole_chatml"

    def visit(self, ankole_chatml: typing.Callable[[], T_Result]) -> T_Result:
        if self is BackgroundAgentJobTurnItemTrajectoryFormat.ANKOLE_CHATML:
            return ankole_chatml()
