

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItemType(enum.StrEnum):
    TIME = "time"
    AREA = "area"
    COUNT = "count"

    def visit(
        self,
        time: typing.Callable[[], T_Result],
        area: typing.Callable[[], T_Result],
        count: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItemType.TIME:
            return time()
        if self is GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItemType.AREA:
            return area()
        if self is GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItemType.COUNT:
            return count()
