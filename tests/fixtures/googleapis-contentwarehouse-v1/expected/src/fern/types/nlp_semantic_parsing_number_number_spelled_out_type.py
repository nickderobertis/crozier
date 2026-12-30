

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingNumberNumberSpelledOutType(enum.StrEnum):
    """
    We expect this field to be set only when is_spelled_out is true.
    """

    UNKNOWN_SPELLED_OUT_TYPE = "UNKNOWN_SPELLED_OUT_TYPE"
    FULL_NUMBER = "FULL_NUMBER"
    LIST_OF_SINGLE_DIGITS = "LIST_OF_SINGLE_DIGITS"
    SHORTHAND = "SHORTHAND"
    COMBINED = "COMBINED"

    def visit(
        self,
        unknown_spelled_out_type: typing.Callable[[], T_Result],
        full_number: typing.Callable[[], T_Result],
        list_of_single_digits: typing.Callable[[], T_Result],
        shorthand: typing.Callable[[], T_Result],
        combined: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingNumberNumberSpelledOutType.UNKNOWN_SPELLED_OUT_TYPE:
            return unknown_spelled_out_type()
        if self is NlpSemanticParsingNumberNumberSpelledOutType.FULL_NUMBER:
            return full_number()
        if self is NlpSemanticParsingNumberNumberSpelledOutType.LIST_OF_SINGLE_DIGITS:
            return list_of_single_digits()
        if self is NlpSemanticParsingNumberNumberSpelledOutType.SHORTHAND:
            return shorthand()
        if self is NlpSemanticParsingNumberNumberSpelledOutType.COMBINED:
            return combined()
