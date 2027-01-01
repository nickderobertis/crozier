

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EdgeV2MigrationStatusEnum(enum.StrEnum):
    """
    * `NOT_STARTED` - Not Started
    * `IN_PROGRESS` - In Progress
    * `COMPLETE` - Complete
    * `INCOMPLETE` - Incomplete (identity overrides skipped)
    """

    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETE = "COMPLETE"
    INCOMPLETE = "INCOMPLETE"

    def visit(
        self,
        not_started: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        complete: typing.Callable[[], T_Result],
        incomplete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EdgeV2MigrationStatusEnum.NOT_STARTED:
            return not_started()
        if self is EdgeV2MigrationStatusEnum.IN_PROGRESS:
            return in_progress()
        if self is EdgeV2MigrationStatusEnum.COMPLETE:
            return complete()
        if self is EdgeV2MigrationStatusEnum.INCOMPLETE:
            return incomplete()
