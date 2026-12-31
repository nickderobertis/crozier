

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PortObservedState(enum.StrEnum):
    """
    Observed state reported by automated scanning.
    """

    OPEN = "open"
    CLOSED = "closed"
    FILTERED = "filtered"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        closed: typing.Callable[[], T_Result],
        filtered: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PortObservedState.OPEN:
            return open()
        if self is PortObservedState.CLOSED:
            return closed()
        if self is PortObservedState.FILTERED:
            return filtered()
