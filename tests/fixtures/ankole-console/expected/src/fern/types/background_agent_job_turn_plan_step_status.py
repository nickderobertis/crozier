

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundAgentJobTurnPlanStepStatus(enum.StrEnum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BackgroundAgentJobTurnPlanStepStatus.PENDING:
            return pending()
        if self is BackgroundAgentJobTurnPlanStepStatus.IN_PROGRESS:
            return in_progress()
        if self is BackgroundAgentJobTurnPlanStepStatus.COMPLETED:
            return completed()
