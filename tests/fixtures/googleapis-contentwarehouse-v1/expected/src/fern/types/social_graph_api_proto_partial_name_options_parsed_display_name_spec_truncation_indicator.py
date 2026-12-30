

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoPartialNameOptionsParsedDisplayNameSpecTruncationIndicator(enum.StrEnum):
    """
    Which truncation indicator to use after each shortened part of the name. Will be ignored for the `knowledge_graph_name_shortening` option.
    """

    TRUNCATION_INDICATOR_UNSPECIFIED = "TRUNCATION_INDICATOR_UNSPECIFIED"
    ELLIPSIS = "ELLIPSIS"
    PERIOD = "PERIOD"

    def visit(
        self,
        truncation_indicator_unspecified: typing.Callable[[], T_Result],
        ellipsis: typing.Callable[[], T_Result],
        period: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is SocialGraphApiProtoPartialNameOptionsParsedDisplayNameSpecTruncationIndicator.TRUNCATION_INDICATOR_UNSPECIFIED
        ):
            return truncation_indicator_unspecified()
        if self is SocialGraphApiProtoPartialNameOptionsParsedDisplayNameSpecTruncationIndicator.ELLIPSIS:
            return ellipsis()
        if self is SocialGraphApiProtoPartialNameOptionsParsedDisplayNameSpecTruncationIndicator.PERIOD:
            return period()
