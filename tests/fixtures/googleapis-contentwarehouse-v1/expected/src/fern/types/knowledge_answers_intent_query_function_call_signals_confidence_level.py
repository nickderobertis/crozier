

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryFunctionCallSignalsConfidenceLevel(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    ALWAYS_TRIGGER = "ALWAYS_TRIGGER"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        always_trigger: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsConfidenceLevel.UNKNOWN:
            return unknown()
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsConfidenceLevel.LOW:
            return low()
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsConfidenceLevel.MEDIUM:
            return medium()
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsConfidenceLevel.HIGH:
            return high()
        if self is KnowledgeAnswersIntentQueryFunctionCallSignalsConfidenceLevel.ALWAYS_TRIGGER:
            return always_trigger()
