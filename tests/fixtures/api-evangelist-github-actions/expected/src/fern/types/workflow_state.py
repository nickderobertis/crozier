

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowState(enum.StrEnum):
    ACTIVE = "active"
    DELETED = "deleted"
    DISABLED_FORK = "disabled_fork"
    DISABLED_INACTIVITY = "disabled_inactivity"
    DISABLED_MANUALLY = "disabled_manually"
    UNKNOWN = "unknown"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        disabled_fork: typing.Callable[[], T_Result],
        disabled_inactivity: typing.Callable[[], T_Result],
        disabled_manually: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkflowState.ACTIVE:
            return active()
        if self is WorkflowState.DELETED:
            return deleted()
        if self is WorkflowState.DISABLED_FORK:
            return disabled_fork()
        if self is WorkflowState.DISABLED_INACTIVITY:
            return disabled_inactivity()
        if self is WorkflowState.DISABLED_MANUALLY:
            return disabled_manually()
        if self is WorkflowState.UNKNOWN:
            return unknown()
