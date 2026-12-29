

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionTaskResponseItemStatus(enum.StrEnum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    DONE = "done"
    ABANDONED = "abandoned"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        abandoned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SessionTaskResponseItemStatus.OPEN:
            return open()
        if self is SessionTaskResponseItemStatus.IN_PROGRESS:
            return in_progress()
        if self is SessionTaskResponseItemStatus.BLOCKED:
            return blocked()
        if self is SessionTaskResponseItemStatus.DONE:
            return done()
        if self is SessionTaskResponseItemStatus.ABANDONED:
            return abandoned()
