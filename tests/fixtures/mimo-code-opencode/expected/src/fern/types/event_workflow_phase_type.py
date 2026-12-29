

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkflowPhaseType(enum.StrEnum):
    WORKFLOW_PHASE = "workflow.phase"

    def visit(self, workflow_phase: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkflowPhaseType.WORKFLOW_PHASE:
            return workflow_phase()
