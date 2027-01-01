

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose(enum.StrEnum):
    TOPOLOGY = "topology"
    METRICS = "metrics"

    def visit(self, topology: typing.Callable[[], T_Result], metrics: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose.TOPOLOGY:
            return topology()
        if self is PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose.METRICS:
            return metrics()
