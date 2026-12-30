

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeDateTimePropertyInferredDateValue(enum.StrEnum):
    NONE = "NONE"
    YEAR = "YEAR"
    YEAR_MONTH = "YEAR_MONTH"
    YEAR_MONTH_DAY = "YEAR_MONTH_DAY"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        year: typing.Callable[[], T_Result],
        year_month: typing.Callable[[], T_Result],
        year_month_day: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeDateTimePropertyInferredDateValue.NONE:
            return none()
        if self is NlpSemanticParsingDatetimeDateTimePropertyInferredDateValue.YEAR:
            return year()
        if self is NlpSemanticParsingDatetimeDateTimePropertyInferredDateValue.YEAR_MONTH:
            return year_month()
        if self is NlpSemanticParsingDatetimeDateTimePropertyInferredDateValue.YEAR_MONTH_DAY:
            return year_month_day()
