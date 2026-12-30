

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchListAnchorSetFeaturesListAnchorSource(enum.StrEnum):
    """
    The source of anchors extracted from the video descriptions.
    """

    UNKNOWN_SOURCE = "UNKNOWN_SOURCE"
    ORDERED_LIST_PARSER = "ORDERED_LIST_PARSER"
    DESCRIPTION_SPANS = "DESCRIPTION_SPANS"
    STEPS_PARSER = "STEPS_PARSER"
    DESCRIPTION_LIST_EXTRACTION = "DESCRIPTION_LIST_EXTRACTION"

    def visit(
        self,
        unknown_source: typing.Callable[[], T_Result],
        ordered_list_parser: typing.Callable[[], T_Result],
        description_spans: typing.Callable[[], T_Result],
        steps_parser: typing.Callable[[], T_Result],
        description_list_extraction: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchListAnchorSetFeaturesListAnchorSource.UNKNOWN_SOURCE:
            return unknown_source()
        if self is VideoContentSearchListAnchorSetFeaturesListAnchorSource.ORDERED_LIST_PARSER:
            return ordered_list_parser()
        if self is VideoContentSearchListAnchorSetFeaturesListAnchorSource.DESCRIPTION_SPANS:
            return description_spans()
        if self is VideoContentSearchListAnchorSetFeaturesListAnchorSource.STEPS_PARSER:
            return steps_parser()
        if self is VideoContentSearchListAnchorSetFeaturesListAnchorSource.DESCRIPTION_LIST_EXTRACTION:
            return description_list_extraction()
