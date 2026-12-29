

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompositeRetrievalMode(enum.StrEnum):
    """
    Enum for the mode of composite retrieval.
    """

    ROUTING = "routing"
    FULL = "full"

    def visit(self, routing: typing.Callable[[], T_Result], full: typing.Callable[[], T_Result]) -> T_Result:
        if self is CompositeRetrievalMode.ROUTING:
            return routing()
        if self is CompositeRetrievalMode.FULL:
            return full()
