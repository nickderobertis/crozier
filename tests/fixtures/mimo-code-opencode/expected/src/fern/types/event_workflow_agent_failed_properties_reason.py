

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkflowAgentFailedPropertiesReason(enum.StrEnum):
    OVER_CAP = "over-cap"
    SPAWN_REJECT = "spawn-reject"
    TIMEOUT = "timeout"
    ACTOR_ERROR = "actor-error"
    NO_DELIVERABLE = "no-deliverable"

    def visit(
        self,
        over_cap: typing.Callable[[], T_Result],
        spawn_reject: typing.Callable[[], T_Result],
        timeout: typing.Callable[[], T_Result],
        actor_error: typing.Callable[[], T_Result],
        no_deliverable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventWorkflowAgentFailedPropertiesReason.OVER_CAP:
            return over_cap()
        if self is EventWorkflowAgentFailedPropertiesReason.SPAWN_REJECT:
            return spawn_reject()
        if self is EventWorkflowAgentFailedPropertiesReason.TIMEOUT:
            return timeout()
        if self is EventWorkflowAgentFailedPropertiesReason.ACTOR_ERROR:
            return actor_error()
        if self is EventWorkflowAgentFailedPropertiesReason.NO_DELIVERABLE:
            return no_deliverable()
