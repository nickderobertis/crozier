

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkflowChildFailedType(enum.StrEnum):
    WORKFLOW_CHILD_FAILED = "workflow.child_failed"

    def visit(self, workflow_child_failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkflowChildFailedType.WORKFLOW_CHILD_FAILED:
            return workflow_child_failed()
