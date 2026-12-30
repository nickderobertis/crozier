

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryAnnotationsMustangSentimentSnippetAnnotationsPhraseType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    POSITIVE = "POSITIVE"
    NEGATIVE = "NEGATIVE"
    MIXED = "MIXED"
    NEUTRAL = "NEUTRAL"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        positive: typing.Callable[[], T_Result],
        negative: typing.Callable[[], T_Result],
        mixed: typing.Callable[[], T_Result],
        neutral: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryAnnotationsMustangSentimentSnippetAnnotationsPhraseType.UNKNOWN:
            return unknown()
        if self is RepositoryAnnotationsMustangSentimentSnippetAnnotationsPhraseType.POSITIVE:
            return positive()
        if self is RepositoryAnnotationsMustangSentimentSnippetAnnotationsPhraseType.NEGATIVE:
            return negative()
        if self is RepositoryAnnotationsMustangSentimentSnippetAnnotationsPhraseType.MIXED:
            return mixed()
        if self is RepositoryAnnotationsMustangSentimentSnippetAnnotationsPhraseType.NEUTRAL:
            return neutral()
