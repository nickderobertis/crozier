

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextScoreKind(enum.StrEnum):
    CONTEXT_METRIC = "context_metric"
    RRF = "rrf"
    WEIGHTED_RRF = "weighted_rrf"
    JOINT_WEIGHTED_RRF = "joint_weighted_rrf"

    def visit(
        self,
        context_metric: typing.Callable[[], T_Result],
        rrf: typing.Callable[[], T_Result],
        weighted_rrf: typing.Callable[[], T_Result],
        joint_weighted_rrf: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextScoreKind.CONTEXT_METRIC:
            return context_metric()
        if self is ContextScoreKind.RRF:
            return rrf()
        if self is ContextScoreKind.WEIGHTED_RRF:
            return weighted_rrf()
        if self is ContextScoreKind.JOINT_WEIGHTED_RRF:
            return joint_weighted_rrf()
