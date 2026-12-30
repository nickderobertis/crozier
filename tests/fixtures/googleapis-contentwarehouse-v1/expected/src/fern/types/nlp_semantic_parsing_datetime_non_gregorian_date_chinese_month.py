

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeNonGregorianDateChineseMonth(enum.StrEnum):
    UNKNOWN_CHINESE_MONTH = "UNKNOWN_CHINESE_MONTH"
    FIRST_MONTH = "FIRST_MONTH"
    SECOND_MONTH = "SECOND_MONTH"
    THIRD_MONTH = "THIRD_MONTH"
    FOURTH_MONTH = "FOURTH_MONTH"
    FIFTH_MONTH = "FIFTH_MONTH"
    SIXTH_MONTH = "SIXTH_MONTH"
    SEVENTH_MONTH = "SEVENTH_MONTH"
    EIGHTH_MONTH = "EIGHTH_MONTH"
    NINTH_MONTH = "NINTH_MONTH"
    TENTH_MONTH = "TENTH_MONTH"
    ELEVENTH_MONTH = "ELEVENTH_MONTH"
    TWELFTH_MONTH = "TWELFTH_MONTH"

    def visit(
        self,
        unknown_chinese_month: typing.Callable[[], T_Result],
        first_month: typing.Callable[[], T_Result],
        second_month: typing.Callable[[], T_Result],
        third_month: typing.Callable[[], T_Result],
        fourth_month: typing.Callable[[], T_Result],
        fifth_month: typing.Callable[[], T_Result],
        sixth_month: typing.Callable[[], T_Result],
        seventh_month: typing.Callable[[], T_Result],
        eighth_month: typing.Callable[[], T_Result],
        ninth_month: typing.Callable[[], T_Result],
        tenth_month: typing.Callable[[], T_Result],
        eleventh_month: typing.Callable[[], T_Result],
        twelfth_month: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.UNKNOWN_CHINESE_MONTH:
            return unknown_chinese_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.FIRST_MONTH:
            return first_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.SECOND_MONTH:
            return second_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.THIRD_MONTH:
            return third_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.FOURTH_MONTH:
            return fourth_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.FIFTH_MONTH:
            return fifth_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.SIXTH_MONTH:
            return sixth_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.SEVENTH_MONTH:
            return seventh_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.EIGHTH_MONTH:
            return eighth_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.NINTH_MONTH:
            return ninth_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.TENTH_MONTH:
            return tenth_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.ELEVENTH_MONTH:
            return eleventh_month()
        if self is NlpSemanticParsingDatetimeNonGregorianDateChineseMonth.TWELFTH_MONTH:
            return twelfth_month()
