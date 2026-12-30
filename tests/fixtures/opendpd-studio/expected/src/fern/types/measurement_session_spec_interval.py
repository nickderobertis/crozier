

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasurementSessionSpecInterval(enum.StrEnum):
    NONE = "none"
    STUDENT_T95 = "student_t_95"

    def visit(self, none: typing.Callable[[], T_Result], student_t95: typing.Callable[[], T_Result]) -> T_Result:
        if self is MeasurementSessionSpecInterval.NONE:
            return none()
        if self is MeasurementSessionSpecInterval.STUDENT_T95:
            return student_t95()
