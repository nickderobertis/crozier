

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpType(enum.StrEnum):
    SLED = "sled"
    POWER = "power"
    SWITCH = "switch"

    def visit(
        self,
        sled: typing.Callable[[], T_Result],
        power: typing.Callable[[], T_Result],
        switch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SpType.SLED:
            return sled()
        if self is SpType.POWER:
            return power()
        if self is SpType.SWITCH:
            return switch()
