

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallWithIncludesStatus(enum.StrEnum):
    """
    Current status of the call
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
        if self is CallWithIncludesStatus.IN_PROGRESS:
            return in_progress()
        if self is CallWithIncludesStatus.ANALYZING:
            return analyzing()
        if self is CallWithIncludesStatus.COMPLETED:
            return completed()
