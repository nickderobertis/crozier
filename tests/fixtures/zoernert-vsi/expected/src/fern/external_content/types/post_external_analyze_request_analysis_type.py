

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostExternalAnalyzeRequestAnalysisType(enum.StrEnum):
    """
    Type of analysis to perform
    """

    SUMMARY = "summary"
    COMPARISON = "comparison"
    TRENDS = "trends"
    FACTS = "facts"

    def visit(
        self,
        summary: typing.Callable[[], T_Result],
        comparison: typing.Callable[[], T_Result],
        trends: typing.Callable[[], T_Result],
        facts: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostExternalAnalyzeRequestAnalysisType.SUMMARY:
            return summary()
        if self is PostExternalAnalyzeRequestAnalysisType.COMPARISON:
            return comparison()
        if self is PostExternalAnalyzeRequestAnalysisType.TRENDS:
            return trends()
        if self is PostExternalAnalyzeRequestAnalysisType.FACTS:
            return facts()
