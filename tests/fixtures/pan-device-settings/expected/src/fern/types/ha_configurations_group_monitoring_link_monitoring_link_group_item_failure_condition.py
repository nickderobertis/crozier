

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItemFailureCondition(enum.StrEnum):
    """
    Failure condition
    """

    ANY = "any"
    ALL = "all"

    def visit(self, any: typing.Callable[[], T_Result], all_: typing.Callable[[], T_Result]) -> T_Result:
        if self is HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItemFailureCondition.ANY:
            return any()
        if self is HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItemFailureCondition.ALL:
            return all_()
