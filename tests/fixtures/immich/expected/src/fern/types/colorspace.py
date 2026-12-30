

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Colorspace(enum.StrEnum):
    """
    Colorspace
    """

    SRGB = "srgb"
    P3 = "p3"

    def visit(self, srgb: typing.Callable[[], T_Result], p3: typing.Callable[[], T_Result]) -> T_Result:
        if self is Colorspace.SRGB:
            return srgb()
        if self is Colorspace.P3:
            return p3()
