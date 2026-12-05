

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetarPhenomenonIntensity(enum.StrEnum):
    LIGHT = "light"
    HEAVY = "heavy"

    def visit(self, light: typing.Callable[[], T_Result], heavy: typing.Callable[[], T_Result]) -> T_Result:
        if self is MetarPhenomenonIntensity.LIGHT:
            return light()
        if self is MetarPhenomenonIntensity.HEAVY:
            return heavy()
