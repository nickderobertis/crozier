

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeDateTimePropertyTimeFormatItem(enum.StrEnum):
    DEFAULT = "DEFAULT"
    SEPARATED_HMS = "SEPARATED_HMS"
    AM_PM_TOKEN = "AM_PM_TOKEN"
    WITH_TIMEWORD = "WITH_TIMEWORD"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        separated_hms: typing.Callable[[], T_Result],
        am_pm_token: typing.Callable[[], T_Result],
        with_timeword: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeDateTimePropertyTimeFormatItem.DEFAULT:
            return default()
        if self is NlpSemanticParsingDatetimeDateTimePropertyTimeFormatItem.SEPARATED_HMS:
            return separated_hms()
        if self is NlpSemanticParsingDatetimeDateTimePropertyTimeFormatItem.AM_PM_TOKEN:
            return am_pm_token()
        if self is NlpSemanticParsingDatetimeDateTimePropertyTimeFormatItem.WITH_TIMEWORD:
            return with_timeword()
