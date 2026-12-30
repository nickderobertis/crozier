

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeDateTimePropertySourceCalendar(enum.StrEnum):
    GREGORIAN = "GREGORIAN"
    BUDDHIST = "BUDDHIST"
    CHINESE = "CHINESE"
    COPTIC = "COPTIC"
    ETHIOPIC = "ETHIOPIC"
    HEBREW = "HEBREW"
    INDIAN_NATIONAL = "INDIAN_NATIONAL"
    ISLAMIC = "ISLAMIC"
    JAPANESE = "JAPANESE"
    PERSIAN = "PERSIAN"
    ISLAMIC_UMALQURA = "ISLAMIC_UMALQURA"

    def visit(
        self,
        gregorian: typing.Callable[[], T_Result],
        buddhist: typing.Callable[[], T_Result],
        chinese: typing.Callable[[], T_Result],
        coptic: typing.Callable[[], T_Result],
        ethiopic: typing.Callable[[], T_Result],
        hebrew: typing.Callable[[], T_Result],
        indian_national: typing.Callable[[], T_Result],
        islamic: typing.Callable[[], T_Result],
        japanese: typing.Callable[[], T_Result],
        persian: typing.Callable[[], T_Result],
        islamic_umalqura: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.GREGORIAN:
            return gregorian()
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.BUDDHIST:
            return buddhist()
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.CHINESE:
            return chinese()
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.COPTIC:
            return coptic()
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.ETHIOPIC:
            return ethiopic()
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.HEBREW:
            return hebrew()
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.INDIAN_NATIONAL:
            return indian_national()
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.ISLAMIC:
            return islamic()
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.JAPANESE:
            return japanese()
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.PERSIAN:
            return persian()
        if self is NlpSemanticParsingDatetimeDateTimePropertySourceCalendar.ISLAMIC_UMALQURA:
            return islamic_umalqura()
