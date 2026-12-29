

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AwsComprehendPiiDetectionSettingsLanguageCode(enum.StrEnum):
    """
    The language code of the input text for better PII detection, defaults to english.
    """

    EN = "en"
    ES = "es"
    FR = "fr"
    DE = "de"
    IT = "it"
    PT = "pt"
    AR = "ar"
    HI = "hi"
    JA = "ja"
    KO = "ko"
    ZH = "zh"
    ZH_TW = "zh-TW"

    def visit(
        self,
        en: typing.Callable[[], T_Result],
        es: typing.Callable[[], T_Result],
        fr: typing.Callable[[], T_Result],
        de: typing.Callable[[], T_Result],
        it: typing.Callable[[], T_Result],
        pt: typing.Callable[[], T_Result],
        ar: typing.Callable[[], T_Result],
        hi: typing.Callable[[], T_Result],
        ja: typing.Callable[[], T_Result],
        ko: typing.Callable[[], T_Result],
        zh: typing.Callable[[], T_Result],
        zh_tw: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.EN:
            return en()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.ES:
            return es()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.FR:
            return fr()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.DE:
            return de()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.IT:
            return it()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.PT:
            return pt()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.AR:
            return ar()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.HI:
            return hi()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.JA:
            return ja()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.KO:
            return ko()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.ZH:
            return zh()
        if self is AwsComprehendPiiDetectionSettingsLanguageCode.ZH_TW:
            return zh_tw()
