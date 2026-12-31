

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyCompositionCompositionMode(enum.StrEnum):
    ADDITIVE = "additive"
    ENRICHMENT = "enrichment"

    def visit(self, additive: typing.Callable[[], T_Result], enrichment: typing.Callable[[], T_Result]) -> T_Result:
        if self is TopologyCompositionCompositionMode.ADDITIVE:
            return additive()
        if self is TopologyCompositionCompositionMode.ENRICHMENT:
            return enrichment()
