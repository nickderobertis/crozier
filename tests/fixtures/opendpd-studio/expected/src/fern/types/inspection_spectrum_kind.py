

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InspectionSpectrumKind(enum.StrEnum):
    SPECTRUM = "spectrum"

    def visit(self, spectrum: typing.Callable[[], T_Result]) -> T_Result:
        if self is InspectionSpectrumKind.SPECTRUM:
            return spectrum()
