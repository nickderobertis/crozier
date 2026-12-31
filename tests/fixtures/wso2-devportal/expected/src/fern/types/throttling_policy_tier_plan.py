

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThrottlingPolicyTierPlan(enum.StrEnum):
    """
    This attribute declares whether this tier is available under commercial or free
    """

    FREE = "FREE"
    COMMERCIAL = "COMMERCIAL"

    def visit(self, free: typing.Callable[[], T_Result], commercial: typing.Callable[[], T_Result]) -> T_Result:
        if self is ThrottlingPolicyTierPlan.FREE:
            return free()
        if self is ThrottlingPolicyTierPlan.COMMERCIAL:
            return commercial()
