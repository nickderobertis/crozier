

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualitySnippetsTruncationSnippetBoldedRangeType(enum.StrEnum):
    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"
    QUERY_TERM_MATCH = "QUERY_TERM_MATCH"
    RADISH = "RADISH"
    BRAIN = "BRAIN"
    QUOTED_TERM = "QUOTED_TERM"

    def visit(
        self,
        type_unspecified: typing.Callable[[], T_Result],
        query_term_match: typing.Callable[[], T_Result],
        radish: typing.Callable[[], T_Result],
        brain: typing.Callable[[], T_Result],
        quoted_term: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualitySnippetsTruncationSnippetBoldedRangeType.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is QualitySnippetsTruncationSnippetBoldedRangeType.QUERY_TERM_MATCH:
            return query_term_match()
        if self is QualitySnippetsTruncationSnippetBoldedRangeType.RADISH:
            return radish()
        if self is QualitySnippetsTruncationSnippetBoldedRangeType.BRAIN:
            return brain()
        if self is QualitySnippetsTruncationSnippetBoldedRangeType.QUOTED_TERM:
            return quoted_term()
