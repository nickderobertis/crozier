

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingNumberSimpleNumberType(enum.StrEnum):
    UNKNOWN_NUMBER_TYPE = "UNKNOWN_NUMBER_TYPE"
    INT = "INT"
    FLOAT = "FLOAT"
    ORDINAL = "ORDINAL"
    PERCENTAGE = "PERCENTAGE"

    def visit(
        self,
        unknown_number_type: typing.Callable[[], T_Result],
        int_: typing.Callable[[], T_Result],
        float_: typing.Callable[[], T_Result],
        ordinal: typing.Callable[[], T_Result],
        percentage: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingNumberSimpleNumberType.UNKNOWN_NUMBER_TYPE:
            return unknown_number_type()
        if self is NlpSemanticParsingNumberSimpleNumberType.INT:
            return int_()
        if self is NlpSemanticParsingNumberSimpleNumberType.FLOAT:
            return float_()
        if self is NlpSemanticParsingNumberSimpleNumberType.ORDINAL:
            return ordinal()
        if self is NlpSemanticParsingNumberSimpleNumberType.PERCENTAGE:
            return percentage()
