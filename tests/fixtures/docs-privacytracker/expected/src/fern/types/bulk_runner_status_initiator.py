

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BulkRunnerStatusInitiator(enum.StrEnum):
    MANUAL = "manual"
    SCHEDULED = "scheduled"
    RESUME = "resume"

    def visit(
        self,
        manual: typing.Callable[[], T_Result],
        scheduled: typing.Callable[[], T_Result],
        resume: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BulkRunnerStatusInitiator.MANUAL:
            return manual()
        if self is BulkRunnerStatusInitiator.SCHEDULED:
            return scheduled()
        if self is BulkRunnerStatusInitiator.RESUME:
            return resume()
