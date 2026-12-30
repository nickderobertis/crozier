

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkspaceSettingsLanguage(enum.StrEnum):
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
        if self is WorkspaceSettingsLanguage.EN:
            return en()
        if self is WorkspaceSettingsLanguage.NL:
            return nl()
        if self is WorkspaceSettingsLanguage.ZH:
            return zh()
        if self is WorkspaceSettingsLanguage.FR:
            return fr()
        if self is WorkspaceSettingsLanguage.DE:
            return de()
        if self is WorkspaceSettingsLanguage.IT:
            return it()
        if self is WorkspaceSettingsLanguage.JA:
            return ja()
        if self is WorkspaceSettingsLanguage.KO:
            return ko()
        if self is WorkspaceSettingsLanguage.ES:
            return es()
