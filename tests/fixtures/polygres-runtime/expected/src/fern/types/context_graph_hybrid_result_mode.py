

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextGraphHybridResultMode(enum.StrEnum):
    GRAPH_FIRST = "graph_first"
    VECTOR_FIRST = "vector_first"
    RANK_FUSION = "rank_fusion"

    def visit(
        self,
        graph_first: typing.Callable[[], T_Result],
        vector_first: typing.Callable[[], T_Result],
        rank_fusion: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextGraphHybridResultMode.GRAPH_FIRST:
            return graph_first()
        if self is ContextGraphHybridResultMode.VECTOR_FIRST:
            return vector_first()
        if self is ContextGraphHybridResultMode.RANK_FUSION:
            return rank_fusion()
