

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryAnnotationsGeoTopicalityScoreType(enum.StrEnum):
    TITLE_SCORE = "TITLE_SCORE"
    LEADING_MENTIONS_SCORE = "LEADING_MENTIONS_SCORE"
    QUALIFIER_BOOST = "QUALIFIER_BOOST"
    TAG_BOOST = "TAG_BOOST"
    FREQUENCY_SCORE = "FREQUENCY_SCORE"
    AVERAGE_PARENT_BOOST = "AVERAGE_PARENT_BOOST"
    OVERALL_SCORE = "OVERALL_SCORE"
    ON_PAGE_NORMALIZED_SCORE = "ON_PAGE_NORMALIZED_SCORE"
    OFF_PAGE_NORMALIZED_SCORE = "OFF_PAGE_NORMALIZED_SCORE"
    ANCHOR_COUNT = "ANCHOR_COUNT"
    ENDMARKER_FOR_SCORES = "ENDMARKER_FOR_SCORES"

    def visit(
        self,
        title_score: typing.Callable[[], T_Result],
        leading_mentions_score: typing.Callable[[], T_Result],
        qualifier_boost: typing.Callable[[], T_Result],
        tag_boost: typing.Callable[[], T_Result],
        frequency_score: typing.Callable[[], T_Result],
        average_parent_boost: typing.Callable[[], T_Result],
        overall_score: typing.Callable[[], T_Result],
        on_page_normalized_score: typing.Callable[[], T_Result],
        off_page_normalized_score: typing.Callable[[], T_Result],
        anchor_count: typing.Callable[[], T_Result],
        endmarker_for_scores: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryAnnotationsGeoTopicalityScoreType.TITLE_SCORE:
            return title_score()
        if self is RepositoryAnnotationsGeoTopicalityScoreType.LEADING_MENTIONS_SCORE:
            return leading_mentions_score()
        if self is RepositoryAnnotationsGeoTopicalityScoreType.QUALIFIER_BOOST:
            return qualifier_boost()
        if self is RepositoryAnnotationsGeoTopicalityScoreType.TAG_BOOST:
            return tag_boost()
        if self is RepositoryAnnotationsGeoTopicalityScoreType.FREQUENCY_SCORE:
            return frequency_score()
        if self is RepositoryAnnotationsGeoTopicalityScoreType.AVERAGE_PARENT_BOOST:
            return average_parent_boost()
        if self is RepositoryAnnotationsGeoTopicalityScoreType.OVERALL_SCORE:
            return overall_score()
        if self is RepositoryAnnotationsGeoTopicalityScoreType.ON_PAGE_NORMALIZED_SCORE:
            return on_page_normalized_score()
        if self is RepositoryAnnotationsGeoTopicalityScoreType.OFF_PAGE_NORMALIZED_SCORE:
            return off_page_normalized_score()
        if self is RepositoryAnnotationsGeoTopicalityScoreType.ANCHOR_COUNT:
            return anchor_count()
        if self is RepositoryAnnotationsGeoTopicalityScoreType.ENDMARKER_FOR_SCORES:
            return endmarker_for_scores()
