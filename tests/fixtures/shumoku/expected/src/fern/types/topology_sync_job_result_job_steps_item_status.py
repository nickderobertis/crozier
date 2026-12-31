

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologySyncJobResultJobStepsItemStatus(enum.StrEnum):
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
        if self is TopologySyncJobResultJobStepsItemStatus.PENDING:
            return pending()
        if self is TopologySyncJobResultJobStepsItemStatus.RUNNING:
            return running()
        if self is TopologySyncJobResultJobStepsItemStatus.DONE:
            return done()
        if self is TopologySyncJobResultJobStepsItemStatus.FAILED:
            return failed()
        if self is TopologySyncJobResultJobStepsItemStatus.SKIPPED:
            return skipped()
