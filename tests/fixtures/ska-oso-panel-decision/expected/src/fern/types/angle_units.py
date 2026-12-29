

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AngleUnits(enum.StrEnum):
    """
    Enumeration of units used to measure angles.
    """

    DEG = "deg"
    ARCMIN = "arcmin"
    ARCSEC = "arcsec"

    def visit(
        self,
        deg: typing.Callable[[], T_Result],
        arcmin: typing.Callable[[], T_Result],
        arcsec: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AngleUnits.DEG:
            return deg()
        if self is AngleUnits.ARCMIN:
            return arcmin()
        if self is AngleUnits.ARCSEC:
            return arcsec()
