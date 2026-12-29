

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkflowAgentFailedType(enum.StrEnum):
    WORKFLOW_AGENT_FAILED = "workflow.agent_failed"

    def visit(self, workflow_agent_failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkflowAgentFailedType.WORKFLOW_AGENT_FAILED:
            return workflow_agent_failed()
