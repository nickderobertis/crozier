

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttemptStatus(enum.StrEnum):
    INIT = "INIT"
    QUEUED = "QUEUED"
    SUCCESSFUL = "SUCCESSFUL"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    def visit(
        self,
        init: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        successful: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttemptStatus.INIT:
            return init()
        if self is AttemptStatus.QUEUED:
            return queued()
        if self is AttemptStatus.SUCCESSFUL:
            return successful()
        if self is AttemptStatus.FAILED:
            return failed()
        if self is AttemptStatus.CANCELED:
            return canceled()
