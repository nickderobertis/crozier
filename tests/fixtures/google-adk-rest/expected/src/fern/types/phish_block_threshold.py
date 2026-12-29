

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PhishBlockThreshold(enum.StrEnum):
    """
    Sites with confidence level chosen & above this value will be blocked from the search results.

    This enum is not supported in Gemini API.
    """

    PHISH_BLOCK_THRESHOLD_UNSPECIFIED = "PHISH_BLOCK_THRESHOLD_UNSPECIFIED"
    BLOCK_LOW_AND_ABOVE = "BLOCK_LOW_AND_ABOVE"
    BLOCK_MEDIUM_AND_ABOVE = "BLOCK_MEDIUM_AND_ABOVE"
    BLOCK_HIGH_AND_ABOVE = "BLOCK_HIGH_AND_ABOVE"
    BLOCK_HIGHER_AND_ABOVE = "BLOCK_HIGHER_AND_ABOVE"
    BLOCK_VERY_HIGH_AND_ABOVE = "BLOCK_VERY_HIGH_AND_ABOVE"
    BLOCK_ONLY_EXTREMELY_HIGH = "BLOCK_ONLY_EXTREMELY_HIGH"

    def visit(
        self,
        phish_block_threshold_unspecified: typing.Callable[[], T_Result],
        block_low_and_above: typing.Callable[[], T_Result],
        block_medium_and_above: typing.Callable[[], T_Result],
        block_high_and_above: typing.Callable[[], T_Result],
        block_higher_and_above: typing.Callable[[], T_Result],
        block_very_high_and_above: typing.Callable[[], T_Result],
        block_only_extremely_high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PhishBlockThreshold.PHISH_BLOCK_THRESHOLD_UNSPECIFIED:
            return phish_block_threshold_unspecified()
        if self is PhishBlockThreshold.BLOCK_LOW_AND_ABOVE:
            return block_low_and_above()
        if self is PhishBlockThreshold.BLOCK_MEDIUM_AND_ABOVE:
            return block_medium_and_above()
        if self is PhishBlockThreshold.BLOCK_HIGH_AND_ABOVE:
            return block_high_and_above()
        if self is PhishBlockThreshold.BLOCK_HIGHER_AND_ABOVE:
            return block_higher_and_above()
        if self is PhishBlockThreshold.BLOCK_VERY_HIGH_AND_ABOVE:
            return block_very_high_and_above()
        if self is PhishBlockThreshold.BLOCK_ONLY_EXTREMELY_HIGH:
            return block_only_extremely_high()
