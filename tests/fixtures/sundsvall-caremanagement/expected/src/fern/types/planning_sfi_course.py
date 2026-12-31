

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlanningSfiCourse(enum.StrEnum):
    """
    SFI course
    """

    A = "A"
    B = "B"
    C = "C"
    D = "D"

    def visit(
        self,
        a: typing.Callable[[], T_Result],
        b: typing.Callable[[], T_Result],
        c: typing.Callable[[], T_Result],
        d: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PlanningSfiCourse.A:
            return a()
        if self is PlanningSfiCourse.B:
            return b()
        if self is PlanningSfiCourse.C:
            return c()
        if self is PlanningSfiCourse.D:
            return d()
