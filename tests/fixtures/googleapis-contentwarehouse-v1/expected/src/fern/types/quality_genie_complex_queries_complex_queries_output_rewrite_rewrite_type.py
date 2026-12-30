

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityGenieComplexQueriesComplexQueriesOutputRewriteRewriteType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    SIMPLE_SPLIT_LOW_CONFIDENCE = "SIMPLE_SPLIT_LOW_CONFIDENCE"
    SIMPLE_SPLIT = "SIMPLE_SPLIT"
    COMPLEX_SPLIT_LOW_CONFIDENCE = "COMPLEX_SPLIT_LOW_CONFIDENCE"
    COMPLEX_SPLIT_HIGH_CONFIDENCE = "COMPLEX_SPLIT_HIGH_CONFIDENCE"
    COMPARATIVE = "COMPARATIVE"
    HARDCODED_SPLIT_BY_REGEX = "HARDCODED_SPLIT_BY_REGEX"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        simple_split_low_confidence: typing.Callable[[], T_Result],
        simple_split: typing.Callable[[], T_Result],
        complex_split_low_confidence: typing.Callable[[], T_Result],
        complex_split_high_confidence: typing.Callable[[], T_Result],
        comparative: typing.Callable[[], T_Result],
        hardcoded_split_by_regex: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityGenieComplexQueriesComplexQueriesOutputRewriteRewriteType.UNKNOWN:
            return unknown()
        if self is QualityGenieComplexQueriesComplexQueriesOutputRewriteRewriteType.SIMPLE_SPLIT_LOW_CONFIDENCE:
            return simple_split_low_confidence()
        if self is QualityGenieComplexQueriesComplexQueriesOutputRewriteRewriteType.SIMPLE_SPLIT:
            return simple_split()
        if self is QualityGenieComplexQueriesComplexQueriesOutputRewriteRewriteType.COMPLEX_SPLIT_LOW_CONFIDENCE:
            return complex_split_low_confidence()
        if self is QualityGenieComplexQueriesComplexQueriesOutputRewriteRewriteType.COMPLEX_SPLIT_HIGH_CONFIDENCE:
            return complex_split_high_confidence()
        if self is QualityGenieComplexQueriesComplexQueriesOutputRewriteRewriteType.COMPARATIVE:
            return comparative()
        if self is QualityGenieComplexQueriesComplexQueriesOutputRewriteRewriteType.HARDCODED_SPLIT_BY_REGEX:
            return hardcoded_split_by_regex()
