

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BeaconSignal(enum.StrEnum):
    GUIDE = "guide"
    WARN = "warn"

    def visit(self, guide: typing.Callable[[], T_Result], warn: typing.Callable[[], T_Result]) -> T_Result:
        if self is BeaconSignal.GUIDE:
            return guide()
        if self is BeaconSignal.WARN:
            return warn()
