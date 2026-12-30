

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ResultsReportApiV1ResultsRunIdReportGetRequestLanguage(enum.StrEnum):
    EN = "en"
    NL = "nl"
    ZH = "zh"
    FR = "fr"
    DE = "de"
    IT = "it"
    JA = "ja"
    KO = "ko"
    ES = "es"

    def visit(
        self,
        en: typing.Callable[[], T_Result],
        nl: typing.Callable[[], T_Result],
        zh: typing.Callable[[], T_Result],
        fr: typing.Callable[[], T_Result],
        de: typing.Callable[[], T_Result],
        it: typing.Callable[[], T_Result],
        ja: typing.Callable[[], T_Result],
        ko: typing.Callable[[], T_Result],
        es: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestLanguage.EN:
            return en()
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestLanguage.NL:
            return nl()
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestLanguage.ZH:
            return zh()
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestLanguage.FR:
            return fr()
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestLanguage.DE:
            return de()
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestLanguage.IT:
            return it()
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestLanguage.JA:
            return ja()
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestLanguage.KO:
            return ko()
        if self is ResultsReportApiV1ResultsRunIdReportGetRequestLanguage.ES:
            return es()
