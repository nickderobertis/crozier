

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunChangeState(enum.StrEnum):
    APPLIED = "applied"
    WAITING = "waiting"
    DECLINED = "declined"
    CHANGED_SINCE = "changed_since"
    UNDONE = "undone"

    def visit(
        self,
        applied: typing.Callable[[], T_Result],
        waiting: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
        changed_since: typing.Callable[[], T_Result],
        undone: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunChangeState.APPLIED:
            return applied()
        if self is RunChangeState.WAITING:
            return waiting()
        if self is RunChangeState.DECLINED:
            return declined()
        if self is RunChangeState.CHANGED_SINCE:
            return changed_since()
        if self is RunChangeState.UNDONE:
            return undone()
