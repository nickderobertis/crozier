

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Action(enum.StrEnum):
    """
    Transaction type.
    """

    PURCHASE = "PURCHASE"

    def visit(self, purchase: typing.Callable[[], T_Result]) -> T_Result:
        if self is Action.PURCHASE:
            return purchase()
