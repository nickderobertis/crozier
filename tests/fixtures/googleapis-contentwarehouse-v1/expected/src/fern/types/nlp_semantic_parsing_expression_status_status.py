

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingExpressionStatusStatus(enum.StrEnum):
    EXPRESSION_STATUS_UNSPECIFIED = "EXPRESSION_STATUS_UNSPECIFIED"
    PARTIAL = "PARTIAL"
    COMPLETE = "COMPLETE"
    LIKELY_COMPLETE = "LIKELY_COMPLETE"

    def visit(
        self,
        expression_status_unspecified: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        complete: typing.Callable[[], T_Result],
        likely_complete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingExpressionStatusStatus.EXPRESSION_STATUS_UNSPECIFIED:
            return expression_status_unspecified()
        if self is NlpSemanticParsingExpressionStatusStatus.PARTIAL:
            return partial()
        if self is NlpSemanticParsingExpressionStatusStatus.COMPLETE:
            return complete()
        if self is NlpSemanticParsingExpressionStatusStatus.LIKELY_COMPLETE:
            return likely_complete()
