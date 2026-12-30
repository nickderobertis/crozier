

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponseAvailableStatisticsItem(enum.StrEnum):
    COUNT = "count"
    TIME = "time"
    AREA = "area"

    def visit(
        self,
        count: typing.Callable[[], T_Result],
        time: typing.Callable[[], T_Result],
        area: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponseAvailableStatisticsItem.COUNT:
            return count()
        if self is GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponseAvailableStatisticsItem.TIME:
            return time()
        if self is GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponseAvailableStatisticsItem.AREA:
            return area()
