

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunState(enum.StrEnum):
    RUNNING = "running"
    APPLIED = "applied"
    WAITING = "waiting"
    PARTLY_APPLIED = "partly_applied"
    DECLINED = "declined"
    UNDONE = "undone"

    def visit(
        self,
        running: typing.Callable[[], T_Result],
        applied: typing.Callable[[], T_Result],
        waiting: typing.Callable[[], T_Result],
        partly_applied: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
        undone: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunState.RUNNING:
            return running()
        if self is RunState.APPLIED:
            return applied()
        if self is RunState.WAITING:
            return waiting()
        if self is RunState.PARTLY_APPLIED:
            return partly_applied()
        if self is RunState.DECLINED:
            return declined()
        if self is RunState.UNDONE:
            return undone()
