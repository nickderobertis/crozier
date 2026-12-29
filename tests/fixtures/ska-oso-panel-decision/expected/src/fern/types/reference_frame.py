

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReferenceFrame(enum.StrEnum):
    EQUATORIAL = "equatorial"
    GALACTIC = "galactic"

    def visit(self, equatorial: typing.Callable[[], T_Result], galactic: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReferenceFrame.EQUATORIAL:
            return equatorial()
        if self is ReferenceFrame.GALACTIC:
            return galactic()
