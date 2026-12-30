

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryFunctionCallSignalsRole(enum.StrEnum):
    UNKNOWN_ROLE = "UNKNOWN_ROLE"
    QUERY_INTERPRETATION = "QUERY_INTERPRETATION"
    DERIVED_INTENT = "DERIVED_INTENT"

    def visit(
        self,
        unknown_role: typing.Callable[[], T_Result],
        query_interpretation: typing.Callable[[], T_Result],
        derived_intent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsRole.UNKNOWN_ROLE:
            return unknown_role()
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsRole.QUERY_INTERPRETATION:
            return query_interpretation()
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsRole.DERIVED_INTENT:
            return derived_intent()
