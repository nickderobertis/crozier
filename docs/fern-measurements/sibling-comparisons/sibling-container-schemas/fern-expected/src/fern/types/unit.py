

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Unit(enum.StrEnum):
    KWH = "kwh"
    M3 = "m3"

    def visit(self, kwh: typing.Callable[[], T_Result], m3: typing.Callable[[], T_Result]) -> T_Result:
        if self is Unit.KWH:
            return kwh()
        if self is Unit.M3:
            return m3()
