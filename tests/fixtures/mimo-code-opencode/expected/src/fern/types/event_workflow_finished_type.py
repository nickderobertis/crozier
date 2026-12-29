

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkflowFinishedType(enum.StrEnum):
    WORKFLOW_FINISHED = "workflow.finished"

    def visit(self, workflow_finished: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkflowFinishedType.WORKFLOW_FINISHED:
            return workflow_finished()
