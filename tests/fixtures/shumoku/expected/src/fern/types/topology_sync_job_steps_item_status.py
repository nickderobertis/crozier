

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologySyncJobStepsItemStatus(enum.StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"
    SKIPPED = "skipped"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologySyncJobStepsItemStatus.PENDING:
            return pending()
        if self is TopologySyncJobStepsItemStatus.RUNNING:
            return running()
        if self is TopologySyncJobStepsItemStatus.DONE:
            return done()
        if self is TopologySyncJobStepsItemStatus.FAILED:
            return failed()
        if self is TopologySyncJobStepsItemStatus.SKIPPED:
            return skipped()
