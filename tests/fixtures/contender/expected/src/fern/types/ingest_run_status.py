

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IngestRunStatus(enum.StrEnum):
    """
    Lifecycle of one ingestion run. `extracting`/`reconciling` are the non-terminal (open) states
    the one-open-run guard and the reaper key on; `review` is ready for the owner;
    `applied`/`failed`/`discarded` are terminal.
    """

    EXTRACTING = "extracting"
    RECONCILING = "reconciling"
    REVIEW = "review"
    APPLIED = "applied"
    FAILED = "failed"
    DISCARDED = "discarded"

    def visit(
        self,
        extracting: typing.Callable[[], T_Result],
        reconciling: typing.Callable[[], T_Result],
        review: typing.Callable[[], T_Result],
        applied: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        discarded: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IngestRunStatus.EXTRACTING:
            return extracting()
        if self is IngestRunStatus.RECONCILING:
            return reconciling()
        if self is IngestRunStatus.REVIEW:
            return review()
        if self is IngestRunStatus.APPLIED:
            return applied()
        if self is IngestRunStatus.FAILED:
            return failed()
        if self is IngestRunStatus.DISCARDED:
            return discarded()
