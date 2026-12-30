

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickRankingParamsPriority(enum.StrEnum):
    """
    The priority to determine between objects that have the same start_time_ms The lower-value of priority == ranked higher. Max-priority = 0. Expected to be set for all types.
    """

    UNKNOWN = "UNKNOWN"
    CRITICAL = "CRITICAL"
    IMPORTANT = "IMPORTANT"
    HIGH = "HIGH"
    NORMAL = "NORMAL"
    BEST_EFFORT = "BEST_EFFORT"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        critical: typing.Callable[[], T_Result],
        important: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        normal: typing.Callable[[], T_Result],
        best_effort: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickRankingParamsPriority.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickRankingParamsPriority.CRITICAL:
            return critical()
        if self is EnterpriseTopazSidekickRankingParamsPriority.IMPORTANT:
            return important()
        if self is EnterpriseTopazSidekickRankingParamsPriority.HIGH:
            return high()
        if self is EnterpriseTopazSidekickRankingParamsPriority.NORMAL:
            return normal()
        if self is EnterpriseTopazSidekickRankingParamsPriority.BEST_EFFORT:
            return best_effort()
