

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreflightAdmissionGpuCapacity(enum.StrEnum):
    AVAILABLE = "AVAILABLE"
    BUSY = "BUSY"
    UNKNOWN = "UNKNOWN"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        busy: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PreflightAdmissionGpuCapacity.AVAILABLE:
            return available()
        if self is PreflightAdmissionGpuCapacity.BUSY:
            return busy()
        if self is PreflightAdmissionGpuCapacity.UNKNOWN:
            return unknown()
