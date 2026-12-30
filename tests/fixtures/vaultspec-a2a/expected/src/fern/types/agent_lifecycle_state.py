

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentLifecycleState(enum.StrEnum):
    """
    Observable agent states exposed to the frontend.

    Maps to the MCP states. Tracks
    internal process lifecycle (init/ready/running/error/done).
    """

    SUBMITTED = "submitted"
    IDLE = "idle"
    WORKING = "working"
    INPUT_REQUIRED = "input_required"
    AUTH_REQUIRED = "auth_required"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        submitted: typing.Callable[[], T_Result],
        idle: typing.Callable[[], T_Result],
        working: typing.Callable[[], T_Result],
        input_required: typing.Callable[[], T_Result],
        auth_required: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AgentLifecycleState.SUBMITTED:
            return submitted()
        if self is AgentLifecycleState.IDLE:
            return idle()
        if self is AgentLifecycleState.WORKING:
            return working()
        if self is AgentLifecycleState.INPUT_REQUIRED:
            return input_required()
        if self is AgentLifecycleState.AUTH_REQUIRED:
            return auth_required()
        if self is AgentLifecycleState.COMPLETED:
            return completed()
        if self is AgentLifecycleState.FAILED:
            return failed()
        if self is AgentLifecycleState.CANCELLED:
            return cancelled()
