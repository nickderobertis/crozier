

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EffortModelCharge(enum.StrEnum):
    """
    `none` for a free model, whose turns count against the level's free turns; `credit` for a model with a price, charged to the wallet of the caller's context.
    """

    NONE = "none"
    CREDIT = "credit"

    def visit(self, none: typing.Callable[[], T_Result], credit: typing.Callable[[], T_Result]) -> T_Result:
        if self is EffortModelCharge.NONE:
            return none()
        if self is EffortModelCharge.CREDIT:
            return credit()
