

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeAbsoluteDateTimeQuarter(enum.StrEnum):
    INVALID_QUARTER = "INVALID_QUARTER"
    FIRST_QUARTER = "FIRST_QUARTER"
    SECOND_QUARTER = "SECOND_QUARTER"
    THIRD_QUARTER = "THIRD_QUARTER"
    FOURTH_QUARTER = "FOURTH_QUARTER"

    def visit(
        self,
        invalid_quarter: typing.Callable[[], T_Result],
        first_quarter: typing.Callable[[], T_Result],
        second_quarter: typing.Callable[[], T_Result],
        third_quarter: typing.Callable[[], T_Result],
        fourth_quarter: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeQuarter.INVALID_QUARTER:
            return invalid_quarter()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeQuarter.FIRST_QUARTER:
            return first_quarter()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeQuarter.SECOND_QUARTER:
            return second_quarter()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeQuarter.THIRD_QUARTER:
            return third_quarter()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeQuarter.FOURTH_QUARTER:
            return fourth_quarter()
