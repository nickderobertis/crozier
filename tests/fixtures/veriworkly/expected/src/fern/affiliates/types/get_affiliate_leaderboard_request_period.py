

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAffiliateLeaderboardRequestPeriod(enum.StrEnum):
    MONTHLY = "monthly"
    ALL_TIME = "all_time"

    def visit(self, monthly: typing.Callable[[], T_Result], all_time: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetAffiliateLeaderboardRequestPeriod.MONTHLY:
            return monthly()
        if self is GetAffiliateLeaderboardRequestPeriod.ALL_TIME:
            return all_time()
