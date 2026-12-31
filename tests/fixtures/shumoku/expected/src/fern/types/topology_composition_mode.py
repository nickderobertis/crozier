

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyCompositionMode(enum.StrEnum):
    ADDITIVE = "additive"
    ENRICHMENT = "enrichment"

    def visit(self, additive: typing.Callable[[], T_Result], enrichment: typing.Callable[[], T_Result]) -> T_Result:
        if self is TopologyCompositionMode.ADDITIVE:
            return additive()
        if self is TopologyCompositionMode.ENRICHMENT:
            return enrichment()
