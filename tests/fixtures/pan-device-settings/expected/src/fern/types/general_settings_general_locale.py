

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeneralSettingsGeneralLocale(enum.StrEnum):
    """
    Locale
    """

    EN = "en"
    ES = "es"
    JA = "ja"
    FR = "fr"
    ZH_CN = "zh_CN"
    ZH_TW = "zh_TW"

    def visit(
        self,
        en: typing.Callable[[], T_Result],
        es: typing.Callable[[], T_Result],
        ja: typing.Callable[[], T_Result],
        fr: typing.Callable[[], T_Result],
        zh_cn: typing.Callable[[], T_Result],
        zh_tw: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeneralSettingsGeneralLocale.EN:
            return en()
        if self is GeneralSettingsGeneralLocale.ES:
            return es()
        if self is GeneralSettingsGeneralLocale.JA:
            return ja()
        if self is GeneralSettingsGeneralLocale.FR:
            return fr()
        if self is GeneralSettingsGeneralLocale.ZH_CN:
            return zh_cn()
        if self is GeneralSettingsGeneralLocale.ZH_TW:
            return zh_tw()
