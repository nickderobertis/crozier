

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChildResidenceExtent(enum.StrEnum):
    """
    Extent of residence in the home
    """

    FULL_TIME = "FULL_TIME"
    HALF_TIME = "HALF_TIME"
    OTHER = "OTHER"

    def visit(
        self,
        full_time: typing.Callable[[], T_Result],
        half_time: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChildResidenceExtent.FULL_TIME:
            return full_time()
        if self is ChildResidenceExtent.HALF_TIME:
            return half_time()
        if self is ChildResidenceExtent.OTHER:
            return other()
