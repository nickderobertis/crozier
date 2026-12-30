

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreflightAdmissionSchedulerCapacity(enum.StrEnum):
    AVAILABLE = "AVAILABLE"
    BUSY = "BUSY"
    UNKNOWN = "UNKNOWN"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        busy: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PreflightAdmissionSchedulerCapacity.AVAILABLE:
            return available()
        if self is PreflightAdmissionSchedulerCapacity.BUSY:
            return busy()
        if self is PreflightAdmissionSchedulerCapacity.UNKNOWN:
            return unknown()
