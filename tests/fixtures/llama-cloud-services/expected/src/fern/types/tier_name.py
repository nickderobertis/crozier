

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TierName(enum.StrEnum):
    """
    Enum for representing the tier names
    """

    FAST = "fast"
    COST_EFFECTIVE = "cost_effective"
    AGENTIC = "agentic"
    AGENTIC_PLUS = "agentic_plus"

    def visit(
        self,
        fast: typing.Callable[[], T_Result],
        cost_effective: typing.Callable[[], T_Result],
        agentic: typing.Callable[[], T_Result],
        agentic_plus: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TierName.FAST:
            return fast()
        if self is TierName.COST_EFFECTIVE:
            return cost_effective()
        if self is TierName.AGENTIC:
            return agentic()
        if self is TierName.AGENTIC_PLUS:
            return agentic_plus()
