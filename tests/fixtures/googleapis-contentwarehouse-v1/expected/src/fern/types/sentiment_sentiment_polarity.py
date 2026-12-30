

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SentimentSentimentPolarity(enum.StrEnum):
    """
    Polarity represents the sentiment towards the subject.
    """

    UNKNOWN = "UNKNOWN"
    VERY_POSITIVE = "VERY_POSITIVE"
    POSITIVE = "POSITIVE"
    NEUTRAL = "NEUTRAL"
    NEGATIVE = "NEGATIVE"
    VERY_NEGATIVE = "VERY_NEGATIVE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        very_positive: typing.Callable[[], T_Result],
        positive: typing.Callable[[], T_Result],
        neutral: typing.Callable[[], T_Result],
        negative: typing.Callable[[], T_Result],
        very_negative: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SentimentSentimentPolarity.UNKNOWN:
            return unknown()
        if self is SentimentSentimentPolarity.VERY_POSITIVE:
            return very_positive()
        if self is SentimentSentimentPolarity.POSITIVE:
            return positive()
        if self is SentimentSentimentPolarity.NEUTRAL:
            return neutral()
        if self is SentimentSentimentPolarity.NEGATIVE:
            return negative()
        if self is SentimentSentimentPolarity.VERY_NEGATIVE:
            return very_negative()
