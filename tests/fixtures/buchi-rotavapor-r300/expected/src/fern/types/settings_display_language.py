

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettingsDisplayLanguage(enum.StrEnum):
    """
    Choice of language used for Interface display.
    """

    EN = "en"
    DE = "de"
    FR = "fr"
    IT = "it"
    ES = "es"
    RU = "ru"
    PT = "pt"
    JA = "ja"
    ZH = "zh"
    KO = "ko"
    ID = "id"

    def visit(
        self,
        en: typing.Callable[[], T_Result],
        de: typing.Callable[[], T_Result],
        fr: typing.Callable[[], T_Result],
        it: typing.Callable[[], T_Result],
        es: typing.Callable[[], T_Result],
        ru: typing.Callable[[], T_Result],
        pt: typing.Callable[[], T_Result],
        ja: typing.Callable[[], T_Result],
        zh: typing.Callable[[], T_Result],
        ko: typing.Callable[[], T_Result],
        id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SettingsDisplayLanguage.EN:
            return en()
        if self is SettingsDisplayLanguage.DE:
            return de()
        if self is SettingsDisplayLanguage.FR:
            return fr()
        if self is SettingsDisplayLanguage.IT:
            return it()
        if self is SettingsDisplayLanguage.ES:
            return es()
        if self is SettingsDisplayLanguage.RU:
            return ru()
        if self is SettingsDisplayLanguage.PT:
            return pt()
        if self is SettingsDisplayLanguage.JA:
            return ja()
        if self is SettingsDisplayLanguage.ZH:
            return zh()
        if self is SettingsDisplayLanguage.KO:
            return ko()
        if self is SettingsDisplayLanguage.ID:
            return id()
