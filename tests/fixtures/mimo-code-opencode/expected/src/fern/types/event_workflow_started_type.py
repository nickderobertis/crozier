

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkflowStartedType(enum.StrEnum):
    WORKFLOW_STARTED = "workflow.started"

    def visit(self, workflow_started: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkflowStartedType.WORKFLOW_STARTED:
            return workflow_started()
