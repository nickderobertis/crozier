

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FigurePanelKind(enum.StrEnum):
    SPECTRUM = "spectrum"
    AMAM = "amam"
    AMPM = "ampm"
    POWER_SCAN = "power_scan"
    ERROR_DISTRIBUTION = "error_distribution"

    def visit(
        self,
        spectrum: typing.Callable[[], T_Result],
        amam: typing.Callable[[], T_Result],
        ampm: typing.Callable[[], T_Result],
        power_scan: typing.Callable[[], T_Result],
        error_distribution: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FigurePanelKind.SPECTRUM:
            return spectrum()
        if self is FigurePanelKind.AMAM:
            return amam()
        if self is FigurePanelKind.AMPM:
            return ampm()
        if self is FigurePanelKind.POWER_SCAN:
            return power_scan()
        if self is FigurePanelKind.ERROR_DISTRIBUTION:
            return error_distribution()
