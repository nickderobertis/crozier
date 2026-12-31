

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlanningSfiStudyPath(enum.StrEnum):
    """
    SFI study path
    """

    ONE = "1"
    TWO = "2"
    THREE = "3"

    def visit(
        self,
        one: typing.Callable[[], T_Result],
        two: typing.Callable[[], T_Result],
        three: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PlanningSfiStudyPath.ONE:
            return one()
        if self is PlanningSfiStudyPath.TWO:
            return two()
        if self is PlanningSfiStudyPath.THREE:
            return three()
