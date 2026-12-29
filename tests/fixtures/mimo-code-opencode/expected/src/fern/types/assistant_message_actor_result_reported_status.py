

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantMessageActorResultReportedStatus(enum.StrEnum):
    SUCCESS = "success"
    PARTIAL = "partial"
    FAILED = "failed"
    BLOCKED = "blocked"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantMessageActorResultReportedStatus.SUCCESS:
            return success()
        if self is AssistantMessageActorResultReportedStatus.PARTIAL:
            return partial()
        if self is AssistantMessageActorResultReportedStatus.FAILED:
            return failed()
        if self is AssistantMessageActorResultReportedStatus.BLOCKED:
            return blocked()
