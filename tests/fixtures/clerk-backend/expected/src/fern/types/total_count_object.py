

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TotalCountObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    TOTAL_COUNT = "total_count"

    def visit(self, total_count: typing.Callable[[], T_Result]) -> T_Result:
        if self is TotalCountObject.TOTAL_COUNT:
            return total_count()
