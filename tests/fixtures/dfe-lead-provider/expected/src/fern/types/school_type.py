

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SchoolType(enum.StrEnum):
    """
    The data type.
    """

    SCHOOL = "school"

    def visit(self, school: typing.Callable[[], T_Result]) -> T_Result:
        if self is SchoolType.SCHOOL:
            return school()
