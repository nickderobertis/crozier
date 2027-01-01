

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlanningWorkExtent(enum.StrEnum):
    """
    Extent of work
    """

    FULL = "FULL"
    PART = "PART"

    def visit(self, full: typing.Callable[[], T_Result], part: typing.Callable[[], T_Result]) -> T_Result:
        if self is PlanningWorkExtent.FULL:
            return full()
        if self is PlanningWorkExtent.PART:
            return part()
