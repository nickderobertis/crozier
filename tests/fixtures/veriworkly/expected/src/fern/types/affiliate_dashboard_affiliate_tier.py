

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AffiliateDashboardAffiliateTier(enum.StrEnum):
    TIER1 = "TIER_1"
    TIER2 = "TIER_2"
    TIER3 = "TIER_3"

    def visit(
        self,
        tier1: typing.Callable[[], T_Result],
        tier2: typing.Callable[[], T_Result],
        tier3: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AffiliateDashboardAffiliateTier.TIER1:
            return tier1()
        if self is AffiliateDashboardAffiliateTier.TIER2:
            return tier2()
        if self is AffiliateDashboardAffiliateTier.TIER3:
            return tier3()
