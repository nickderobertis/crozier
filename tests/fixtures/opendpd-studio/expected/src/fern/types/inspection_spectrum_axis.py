

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InspectionSpectrumAxis(enum.StrEnum):
    HZ = "hz"
    NORMALIZED = "normalized"

    def visit(self, hz: typing.Callable[[], T_Result], normalized: typing.Callable[[], T_Result]) -> T_Result:
        if self is InspectionSpectrumAxis.HZ:
            return hz()
        if self is InspectionSpectrumAxis.NORMALIZED:
            return normalized()
