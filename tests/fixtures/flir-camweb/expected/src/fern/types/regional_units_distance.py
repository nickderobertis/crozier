

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RegionalUnitsDistance(enum.StrEnum):
    FEET = "feet"
    METER = "meter"

    def visit(self, feet: typing.Callable[[], T_Result], meter: typing.Callable[[], T_Result]) -> T_Result:
        if self is RegionalUnitsDistance.FEET:
            return feet()
        if self is RegionalUnitsDistance.METER:
            return meter()
