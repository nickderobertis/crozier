

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkflowChildFailedPropertiesStatus(enum.StrEnum):
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(self, failed: typing.Callable[[], T_Result], cancelled: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWorkflowChildFailedPropertiesStatus.FAILED:
            return failed()
        if self is EventWorkflowChildFailedPropertiesStatus.CANCELLED:
            return cancelled()
