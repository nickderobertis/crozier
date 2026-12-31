

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RoutingStrategy(enum.StrEnum):
    """
    Queue routing strategy for a task type.
    """

    SINGLE = "single"
    WEIGHTED = "weighted"

    def visit(self, single: typing.Callable[[], T_Result], weighted: typing.Callable[[], T_Result]) -> T_Result:
        if self is RoutingStrategy.SINGLE:
            return single()
        if self is RoutingStrategy.WEIGHTED:
            return weighted()
