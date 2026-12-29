

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangeModelStatus(enum.StrEnum):
    APPLIED = "applied"
    NOT_APPLIED = "not_applied"
    CANCELLED = "cancelled"

    def visit(
        self,
        applied: typing.Callable[[], T_Result],
        not_applied: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChangeModelStatus.APPLIED:
            return applied()
        if self is ChangeModelStatus.NOT_APPLIED:
            return not_applied()
        if self is ChangeModelStatus.CANCELLED:
            return cancelled()
