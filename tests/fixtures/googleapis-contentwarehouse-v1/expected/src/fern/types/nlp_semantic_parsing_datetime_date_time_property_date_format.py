

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeDateTimePropertyDateFormat(enum.StrEnum):
    DEFAULT_DATE_FORMAT = "DEFAULT_DATE_FORMAT"
    NUM_MONTH_DAY = "NUM_MONTH_DAY"
    NUM_DAY_MONTH = "NUM_DAY_MONTH"

    def visit(
        self,
        default_date_format: typing.Callable[[], T_Result],
        num_month_day: typing.Callable[[], T_Result],
        num_day_month: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeDateTimePropertyDateFormat.DEFAULT_DATE_FORMAT:
            return default_date_format()
        if self is NlpSemanticParsingDatetimeDateTimePropertyDateFormat.NUM_MONTH_DAY:
            return num_month_day()
        if self is NlpSemanticParsingDatetimeDateTimePropertyDateFormat.NUM_DAY_MONTH:
            return num_day_month()
