

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoPartialNameOptionsNamePartSpecTruncationIndicator(enum.StrEnum):
    """
    Which truncation indicator to use after the shortened piece of the name. Will be ignored for the `hide_all` or `show_all` options.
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
            is SocialGraphApiProtoPartialNameOptionsNamePartSpecTruncationIndicator.TRUNCATION_INDICATOR_UNSPECIFIED
        ):
            return truncation_indicator_unspecified()
        if self is SocialGraphApiProtoPartialNameOptionsNamePartSpecTruncationIndicator.ELLIPSIS:
            return ellipsis()
        if self is SocialGraphApiProtoPartialNameOptionsNamePartSpecTruncationIndicator.PERIOD:
            return period()
