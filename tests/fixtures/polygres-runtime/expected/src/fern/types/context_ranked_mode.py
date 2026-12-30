

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextRankedMode(enum.StrEnum):
    DENSE = "dense"
    TEXT_HYBRID = "text_hybrid"
    GRAPH_FIRST = "graph_first"
    VECTOR_FIRST = "vector_first"
    RANK_FUSION = "rank_fusion"
    JOINT = "joint"

    def visit(
        self,
        dense: typing.Callable[[], T_Result],
        text_hybrid: typing.Callable[[], T_Result],
        graph_first: typing.Callable[[], T_Result],
        vector_first: typing.Callable[[], T_Result],
        rank_fusion: typing.Callable[[], T_Result],
        joint: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextRankedMode.DENSE:
            return dense()
        if self is ContextRankedMode.TEXT_HYBRID:
            return text_hybrid()
        if self is ContextRankedMode.GRAPH_FIRST:
            return graph_first()
        if self is ContextRankedMode.VECTOR_FIRST:
            return vector_first()
        if self is ContextRankedMode.RANK_FUSION:
            return rank_fusion()
        if self is ContextRankedMode.JOINT:
            return joint()
