

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefMentionRatingsSingleMentionRatingRatingSource(enum.StrEnum):
    """
    The source of the rating, possibly a golden set external to EWOK.
    """

    RATING_SOURCE_UNKNOWN = "RATING_SOURCE_UNKNOWN"
    RATING_SOURCE_EWOK = "RATING_SOURCE_EWOK"
    RATING_SOURCE_SAFT_GOLDEN = "RATING_SOURCE_SAFT_GOLDEN"
    RATING_SOURCE_CROWDCOMPUTE = "RATING_SOURCE_CROWDCOMPUTE"

    def visit(
        self,
        rating_source_unknown: typing.Callable[[], T_Result],
        rating_source_ewok: typing.Callable[[], T_Result],
        rating_source_saft_golden: typing.Callable[[], T_Result],
        rating_source_crowdcompute: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingRatingSource.RATING_SOURCE_UNKNOWN:
            return rating_source_unknown()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingRatingSource.RATING_SOURCE_EWOK:
            return rating_source_ewok()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingRatingSource.RATING_SOURCE_SAFT_GOLDEN:
            return rating_source_saft_golden()
        if self is RepositoryWebrefMentionRatingsSingleMentionRatingRatingSource.RATING_SOURCE_CROWDCOMPUTE:
            return rating_source_crowdcompute()
