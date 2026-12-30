

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ExportsCreateApiV1ExportsPostRequestLanguage(enum.StrEnum):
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
        if self is ExportsCreateApiV1ExportsPostRequestLanguage.EN:
            return en()
        if self is ExportsCreateApiV1ExportsPostRequestLanguage.NL:
            return nl()
        if self is ExportsCreateApiV1ExportsPostRequestLanguage.ZH:
            return zh()
        if self is ExportsCreateApiV1ExportsPostRequestLanguage.FR:
            return fr()
        if self is ExportsCreateApiV1ExportsPostRequestLanguage.DE:
            return de()
        if self is ExportsCreateApiV1ExportsPostRequestLanguage.IT:
            return it()
        if self is ExportsCreateApiV1ExportsPostRequestLanguage.JA:
            return ja()
        if self is ExportsCreateApiV1ExportsPostRequestLanguage.KO:
            return ko()
        if self is ExportsCreateApiV1ExportsPostRequestLanguage.ES:
            return es()
