

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentLanguage(enum.StrEnum):
    DE = "de"
    EN = "en"
    FR = "fr"
    HR = "hr"
    HU = "hu"
    IT = "it"
    RO = "ro"
    SK = "sk"
    US = "us"

    def visit(
        self,
        de: typing.Callable[[], T_Result],
        en: typing.Callable[[], T_Result],
        fr: typing.Callable[[], T_Result],
        hr: typing.Callable[[], T_Result],
        hu: typing.Callable[[], T_Result],
        it: typing.Callable[[], T_Result],
        ro: typing.Callable[[], T_Result],
        sk: typing.Callable[[], T_Result],
        us: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentLanguage.DE:
            return de()
        if self is DocumentLanguage.EN:
            return en()
        if self is DocumentLanguage.FR:
            return fr()
        if self is DocumentLanguage.HR:
            return hr()
        if self is DocumentLanguage.HU:
            return hu()
        if self is DocumentLanguage.IT:
            return it()
        if self is DocumentLanguage.RO:
            return ro()
        if self is DocumentLanguage.SK:
            return sk()
        if self is DocumentLanguage.US:
            return us()
