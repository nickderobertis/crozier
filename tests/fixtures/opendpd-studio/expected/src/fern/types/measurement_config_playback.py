

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasurementConfigPlayback(enum.StrEnum):
    LOOP = "loop"
    SINGLE = "single"

    def visit(self, loop: typing.Callable[[], T_Result], single: typing.Callable[[], T_Result]) -> T_Result:
        if self is MeasurementConfigPlayback.LOOP:
            return loop()
        if self is MeasurementConfigPlayback.SINGLE:
            return single()
