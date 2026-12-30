

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ScheduleCronWriteRequestStatus(enum.StrEnum):
    ACTIVE = "active"
    PAUSED = "paused"

    def visit(self, active: typing.Callable[[], T_Result], paused: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScheduleCronWriteRequestStatus.ACTIVE:
            return active()
        if self is ScheduleCronWriteRequestStatus.PAUSED:
            return paused()
