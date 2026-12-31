

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutTopologiesByIdCompositionRequestCompositionMode(enum.StrEnum):
    ADDITIVE = "additive"
    ENRICHMENT = "enrichment"

    def visit(self, additive: typing.Callable[[], T_Result], enrichment: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutTopologiesByIdCompositionRequestCompositionMode.ADDITIVE:
            return additive()
        if self is PutTopologiesByIdCompositionRequestCompositionMode.ENRICHMENT:
            return enrichment()
