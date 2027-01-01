

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyDataSourcePurpose(enum.StrEnum):
    TOPOLOGY = "topology"
    METRICS = "metrics"

    def visit(self, topology: typing.Callable[[], T_Result], metrics: typing.Callable[[], T_Result]) -> T_Result:
        if self is TopologyDataSourcePurpose.TOPOLOGY:
            return topology()
        if self is TopologyDataSourcePurpose.METRICS:
            return metrics()
