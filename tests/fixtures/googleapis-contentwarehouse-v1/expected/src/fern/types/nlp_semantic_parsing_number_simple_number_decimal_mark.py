

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingNumberSimpleNumberDecimalMark(enum.StrEnum):
    """
    The type of decimal mark that was present before normalization. Note: different locales may use different decimal marks.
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
        if self is NlpSemanticParsingNumberSimpleNumberDecimalMark.NO_DELIMITER:
            return no_delimiter()
        if self is NlpSemanticParsingNumberSimpleNumberDecimalMark.DOT:
            return dot()
        if self is NlpSemanticParsingNumberSimpleNumberDecimalMark.COMMA:
            return comma()
        if self is NlpSemanticParsingNumberSimpleNumberDecimalMark.SPACE:
            return space()
