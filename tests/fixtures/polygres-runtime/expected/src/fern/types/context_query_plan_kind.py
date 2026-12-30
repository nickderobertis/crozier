

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextQueryPlanKind(enum.StrEnum):
    NEAREST = "nearest"
    SPARSE_NEAREST = "sparse_nearest"
    FULL_TEXT = "full_text"
    LATE_INTERACTION = "late_interaction"
    RECOMMEND = "recommend"
    DISCOVER = "discover"
    LOOKUP = "lookup"
    PREFETCH = "prefetch"
    WEIGHT = "weight"
    SCORE_THRESHOLD = "score_threshold"
    FORMULA = "formula"
    RERANK = "rerank"

    def visit(
        self,
        nearest: typing.Callable[[], T_Result],
        sparse_nearest: typing.Callable[[], T_Result],
        full_text: typing.Callable[[], T_Result],
        late_interaction: typing.Callable[[], T_Result],
        recommend: typing.Callable[[], T_Result],
        discover: typing.Callable[[], T_Result],
        lookup: typing.Callable[[], T_Result],
        prefetch: typing.Callable[[], T_Result],
        weight: typing.Callable[[], T_Result],
        score_threshold: typing.Callable[[], T_Result],
        formula: typing.Callable[[], T_Result],
        rerank: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextQueryPlanKind.NEAREST:
            return nearest()
        if self is ContextQueryPlanKind.SPARSE_NEAREST:
            return sparse_nearest()
        if self is ContextQueryPlanKind.FULL_TEXT:
            return full_text()
        if self is ContextQueryPlanKind.LATE_INTERACTION:
            return late_interaction()
        if self is ContextQueryPlanKind.RECOMMEND:
            return recommend()
        if self is ContextQueryPlanKind.DISCOVER:
            return discover()
        if self is ContextQueryPlanKind.LOOKUP:
            return lookup()
        if self is ContextQueryPlanKind.PREFETCH:
            return prefetch()
        if self is ContextQueryPlanKind.WEIGHT:
            return weight()
        if self is ContextQueryPlanKind.SCORE_THRESHOLD:
            return score_threshold()
        if self is ContextQueryPlanKind.FORMULA:
            return formula()
        if self is ContextQueryPlanKind.RERANK:
            return rerank()
