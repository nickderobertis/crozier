

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchNavboostAnchorFeaturesSource(enum.StrEnum):
    """
    How the navboost-anchor query was constructed.
    """

    UNKNOWN_NAVBOOST_ANCHOR_SOURCE = "UNKNOWN_NAVBOOST_ANCHOR_SOURCE"
    ANCHOR_TEXT = "ANCHOR_TEXT"
    NAVBOOST_AND_ANCHOR_TEXT = "NAVBOOST_AND_ANCHOR_TEXT"
    ANCHOR_SIMILAR_QUERY = "ANCHOR_SIMILAR_QUERY"
    NAVBOOST_AND_ANCHOR_SIMILAR_QUERY = "NAVBOOST_AND_ANCHOR_SIMILAR_QUERY"

    def visit(
        self,
        unknown_navboost_anchor_source: typing.Callable[[], T_Result],
        anchor_text: typing.Callable[[], T_Result],
        navboost_and_anchor_text: typing.Callable[[], T_Result],
        anchor_similar_query: typing.Callable[[], T_Result],
        navboost_and_anchor_similar_query: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchNavboostAnchorFeaturesSource.UNKNOWN_NAVBOOST_ANCHOR_SOURCE:
            return unknown_navboost_anchor_source()
        if self is VideoContentSearchNavboostAnchorFeaturesSource.ANCHOR_TEXT:
            return anchor_text()
        if self is VideoContentSearchNavboostAnchorFeaturesSource.NAVBOOST_AND_ANCHOR_TEXT:
            return navboost_and_anchor_text()
        if self is VideoContentSearchNavboostAnchorFeaturesSource.ANCHOR_SIMILAR_QUERY:
            return anchor_similar_query()
        if self is VideoContentSearchNavboostAnchorFeaturesSource.NAVBOOST_AND_ANCHOR_SIMILAR_QUERY:
            return navboost_and_anchor_similar_query()
