

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundAgentJobTurnItemTrajectoryMessagesItemZeroRole(enum.StrEnum):
    USER = "user"
    DEVELOPER = "developer"

    def visit(self, user: typing.Callable[[], T_Result], developer: typing.Callable[[], T_Result]) -> T_Result:
        if self is BackgroundAgentJobTurnItemTrajectoryMessagesItemZeroRole.USER:
            return user()
        if self is BackgroundAgentJobTurnItemTrajectoryMessagesItemZeroRole.DEVELOPER:
            return developer()
