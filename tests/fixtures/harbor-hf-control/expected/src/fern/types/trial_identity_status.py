

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrialIdentityStatus(enum.StrEnum):
    COMPLETED = "completed"
    ERROR = "error"
    CANCELLED = "cancelled"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrialIdentityStatus.COMPLETED:
            return completed()
        if self is TrialIdentityStatus.ERROR:
            return error()
        if self is TrialIdentityStatus.CANCELLED:
            return cancelled()
