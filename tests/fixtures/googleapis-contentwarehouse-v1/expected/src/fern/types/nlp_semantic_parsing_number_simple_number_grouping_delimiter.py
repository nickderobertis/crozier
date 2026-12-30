

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingNumberSimpleNumberGroupingDelimiter(enum.StrEnum):
    """
    The type of digit grouping delimiter that was present before normalization. Note: different locales may use different digit grouping delimiters.
    """

    NO_DELIMITER = "NO_DELIMITER"
    DOT = "DOT"
    COMMA = "COMMA"
    SPACE = "SPACE"

    def visit(
        self,
        no_delimiter: typing.Callable[[], T_Result],
        dot: typing.Callable[[], T_Result],
        comma: typing.Callable[[], T_Result],
        space: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingNumberSimpleNumberGroupingDelimiter.NO_DELIMITER:
            return no_delimiter()
        if self is NlpSemanticParsingNumberSimpleNumberGroupingDelimiter.DOT:
            return dot()
        if self is NlpSemanticParsingNumberSimpleNumberGroupingDelimiter.COMMA:
            return comma()
        if self is NlpSemanticParsingNumberSimpleNumberGroupingDelimiter.SPACE:
            return space()
