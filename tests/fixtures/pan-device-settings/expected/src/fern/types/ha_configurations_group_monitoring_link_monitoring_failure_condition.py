

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsGroupMonitoringLinkMonitoringFailureCondition(enum.StrEnum):
    """
    Failure condition
    """

    ANY = "any"
    ALL = "all"

    def visit(self, any: typing.Callable[[], T_Result], all_: typing.Callable[[], T_Result]) -> T_Result:
        if self is HaConfigurationsGroupMonitoringLinkMonitoringFailureCondition.ANY:
            return any()
        if self is HaConfigurationsGroupMonitoringLinkMonitoringFailureCondition.ALL:
            return all_()
