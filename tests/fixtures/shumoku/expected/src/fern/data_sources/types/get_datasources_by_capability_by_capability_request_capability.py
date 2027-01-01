

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetDatasourcesByCapabilityByCapabilityRequestCapability(enum.StrEnum):
    TOPOLOGY = "topology"
    METRICS = "metrics"
    ALERTS = "alerts"

    def visit(
        self,
        topology: typing.Callable[[], T_Result],
        metrics: typing.Callable[[], T_Result],
        alerts: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetDatasourcesByCapabilityByCapabilityRequestCapability.TOPOLOGY:
            return topology()
        if self is GetDatasourcesByCapabilityByCapabilityRequestCapability.METRICS:
            return metrics()
        if self is GetDatasourcesByCapabilityByCapabilityRequestCapability.ALERTS:
            return alerts()
