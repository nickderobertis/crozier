

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrafficType(enum.StrEnum):
    """
    Output only.

    The traffic type for this request. This enum is not supported in Gemini API.
    """

    TRAFFIC_TYPE_UNSPECIFIED = "TRAFFIC_TYPE_UNSPECIFIED"
    ON_DEMAND = "ON_DEMAND"
    ON_DEMAND_PRIORITY = "ON_DEMAND_PRIORITY"
    ON_DEMAND_FLEX = "ON_DEMAND_FLEX"
    PROVISIONED_THROUGHPUT = "PROVISIONED_THROUGHPUT"

    def visit(
        self,
        traffic_type_unspecified: typing.Callable[[], T_Result],
        on_demand: typing.Callable[[], T_Result],
        on_demand_priority: typing.Callable[[], T_Result],
        on_demand_flex: typing.Callable[[], T_Result],
        provisioned_throughput: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrafficType.TRAFFIC_TYPE_UNSPECIFIED:
            return traffic_type_unspecified()
        if self is TrafficType.ON_DEMAND:
            return on_demand()
        if self is TrafficType.ON_DEMAND_PRIORITY:
            return on_demand_priority()
        if self is TrafficType.ON_DEMAND_FLEX:
            return on_demand_flex()
        if self is TrafficType.PROVISIONED_THROUGHPUT:
            return provisioned_throughput()
