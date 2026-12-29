

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NextTurnCharge(enum.StrEnum):
    """
    `none` when the turn runs a free model, which costs the caller nothing; `credit` when it runs a model with a price, charged to the wallet of the caller's context.
    """

    NONE = "none"
    CREDIT = "credit"

    def visit(self, none: typing.Callable[[], T_Result], credit: typing.Callable[[], T_Result]) -> T_Result:
        if self is NextTurnCharge.NONE:
            return none()
        if self is NextTurnCharge.CREDIT:
            return credit()
