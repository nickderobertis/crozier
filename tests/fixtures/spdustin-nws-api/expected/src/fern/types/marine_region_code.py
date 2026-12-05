

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MarineRegionCode(enum.StrEnum):
    """
    Marine region code. These are groups of marine areas combined.
    * AL: Alaska waters (PK)
    * AT: Atlantic Ocean (AM, AN)
    * GL: Great Lakes (LC, LE, LH, LM, LO, LS, SL)
    * GM: Gulf of Mexico (GM)
    * PA: Eastern Pacific Ocean and U.S. West Coast (PZ)
    * PI: Central and Western Pacific (PH, PM, PS)
    """

    AL = "AL"
    AT = "AT"
    GL = "GL"
    GM = "GM"
    PA = "PA"
    PI = "PI"

    def visit(
        self,
        al: typing.Callable[[], T_Result],
        at: typing.Callable[[], T_Result],
        gl: typing.Callable[[], T_Result],
        gm: typing.Callable[[], T_Result],
        pa: typing.Callable[[], T_Result],
        pi: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MarineRegionCode.AL:
            return al()
        if self is MarineRegionCode.AT:
            return at()
        if self is MarineRegionCode.GL:
            return gl()
        if self is MarineRegionCode.GM:
            return gm()
        if self is MarineRegionCode.PA:
            return pa()
        if self is MarineRegionCode.PI:
            return pi()
