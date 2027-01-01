

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddTopologySourceTypePurpose(enum.StrEnum):
    TOPOLOGY = "topology"
    METRICS = "metrics"

    def visit(self, topology: typing.Callable[[], T_Result], metrics: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddTopologySourceTypePurpose.TOPOLOGY:
            return topology()
        if self is AddTopologySourceTypePurpose.METRICS:
            return metrics()
