

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V3ResourceProgressEntryStatus(enum.StrEnum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    DONE = "done"
    FAILED = "failed"
    SKIPPED = "skipped"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is V3ResourceProgressEntryStatus.PENDING:
            return pending()
        if self is V3ResourceProgressEntryStatus.IN_PROGRESS:
            return in_progress()
        if self is V3ResourceProgressEntryStatus.DONE:
            return done()
        if self is V3ResourceProgressEntryStatus.FAILED:
            return failed()
        if self is V3ResourceProgressEntryStatus.SKIPPED:
            return skipped()
