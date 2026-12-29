

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkflowLogType(enum.StrEnum):
    WORKFLOW_LOG = "workflow.log"

    def visit(self, workflow_log: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkflowLogType.WORKFLOW_LOG:
            return workflow_log()
