

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScienceCitationFundingExtractionInfoClearedFunding(enum.StrEnum):
    """
    Set when we clear all extracted funding from this citation in the parser.
    """

    UNSPECIFIED_REASON = "UNSPECIFIED_REASON"
    SHORT_ARTICLE = "SHORT_ARTICLE"

    def visit(
        self, unspecified_reason: typing.Callable[[], T_Result], short_article: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ScienceCitationFundingExtractionInfoClearedFunding.UNSPECIFIED_REASON:
            return unspecified_reason()
        if self is ScienceCitationFundingExtractionInfoClearedFunding.SHORT_ARTICLE:
            return short_article()
