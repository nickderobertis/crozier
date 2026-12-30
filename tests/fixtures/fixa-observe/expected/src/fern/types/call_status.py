

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallStatus(enum.StrEnum):
    """
    the status of the call
    """

    IN_PROGRESS = "in_progress"
    ANALYZING = "analyzing"
    COMPLETED = "completed"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        analyzing: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CallStatus.IN_PROGRESS:
            return in_progress()
        if self is CallStatus.ANALYZING:
            return analyzing()
        if self is CallStatus.COMPLETED:
            return completed()
