

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UploadCallRequestLanguage(enum.StrEnum):
    """
    language of the call. defaults to english
    """

    BG = "bg"
    CA = "ca"
    ZH = "zh"
    ZH_CN = "zh-CN"
    ZH_HANS = "zh-Hans"
    ZH_TW = "zh-TW"
    ZH_HANT = "zh-Hant"
    ZH_HK = "zh-HK"
    CS = "cs"
    DA = "da"
    DA_DK = "da-DK"
    NL = "nl"
    EN = "en"
    EN_US = "en-US"
    EN_AU = "en-AU"
    EN_GB = "en-GB"
    EN_NZ = "en-NZ"
    EN_IN = "en-IN"
    ET = "et"
    FI = "fi"
    NL_BE = "nl-BE"
    FR = "fr"
    FR_CA = "fr-CA"
    DE = "de"
    DE_CH = "de-CH"
    EL = "el"
    HI = "hi"
    HU = "hu"
    ID = "id"
    IT = "it"
    JA = "ja"
    KO = "ko"
    KO_KR = "ko-KR"
    LV = "lv"
    LT = "lt"
    MS = "ms"
    NO = "no"
    PL = "pl"
    PT = "pt"
    PT_BR = "pt-BR"
    PT_PT = "pt-PT"
    RO = "ro"
    RU = "ru"
    SK = "sk"
    ES = "es"
    ES419 = "es-419"
    SV = "sv"
    SV_SE = "sv-SE"
    TH = "th"
    TH_TH = "th-TH"
    TR = "tr"
    UK = "uk"
    VI = "vi"

    def visit(
        self,
        bg: typing.Callable[[], T_Result],
        ca: typing.Callable[[], T_Result],
        zh: typing.Callable[[], T_Result],
        zh_cn: typing.Callable[[], T_Result],
        zh_hans: typing.Callable[[], T_Result],
        zh_tw: typing.Callable[[], T_Result],
        zh_hant: typing.Callable[[], T_Result],
        zh_hk: typing.Callable[[], T_Result],
        cs: typing.Callable[[], T_Result],
        da: typing.Callable[[], T_Result],
        da_dk: typing.Callable[[], T_Result],
        nl: typing.Callable[[], T_Result],
        en: typing.Callable[[], T_Result],
        en_us: typing.Callable[[], T_Result],
        en_au: typing.Callable[[], T_Result],
        en_gb: typing.Callable[[], T_Result],
        en_nz: typing.Callable[[], T_Result],
        en_in: typing.Callable[[], T_Result],
        et: typing.Callable[[], T_Result],
        fi: typing.Callable[[], T_Result],
        nl_be: typing.Callable[[], T_Result],
        fr: typing.Callable[[], T_Result],
        fr_ca: typing.Callable[[], T_Result],
        de: typing.Callable[[], T_Result],
        de_ch: typing.Callable[[], T_Result],
        el: typing.Callable[[], T_Result],
        hi: typing.Callable[[], T_Result],
        hu: typing.Callable[[], T_Result],
        id: typing.Callable[[], T_Result],
        it: typing.Callable[[], T_Result],
        ja: typing.Callable[[], T_Result],
        ko: typing.Callable[[], T_Result],
        ko_kr: typing.Callable[[], T_Result],
        lv: typing.Callable[[], T_Result],
        lt: typing.Callable[[], T_Result],
        ms: typing.Callable[[], T_Result],
        no: typing.Callable[[], T_Result],
        pl: typing.Callable[[], T_Result],
        pt: typing.Callable[[], T_Result],
        pt_br: typing.Callable[[], T_Result],
        pt_pt: typing.Callable[[], T_Result],
        ro: typing.Callable[[], T_Result],
        ru: typing.Callable[[], T_Result],
        sk: typing.Callable[[], T_Result],
        es: typing.Callable[[], T_Result],
        es419: typing.Callable[[], T_Result],
        sv: typing.Callable[[], T_Result],
        sv_se: typing.Callable[[], T_Result],
        th: typing.Callable[[], T_Result],
        th_th: typing.Callable[[], T_Result],
        tr: typing.Callable[[], T_Result],
        uk: typing.Callable[[], T_Result],
        vi: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UploadCallRequestLanguage.BG:
            return bg()
        if self is UploadCallRequestLanguage.CA:
            return ca()
        if self is UploadCallRequestLanguage.ZH:
            return zh()
        if self is UploadCallRequestLanguage.ZH_CN:
            return zh_cn()
        if self is UploadCallRequestLanguage.ZH_HANS:
            return zh_hans()
        if self is UploadCallRequestLanguage.ZH_TW:
            return zh_tw()
        if self is UploadCallRequestLanguage.ZH_HANT:
            return zh_hant()
        if self is UploadCallRequestLanguage.ZH_HK:
            return zh_hk()
        if self is UploadCallRequestLanguage.CS:
            return cs()
        if self is UploadCallRequestLanguage.DA:
            return da()
        if self is UploadCallRequestLanguage.DA_DK:
            return da_dk()
        if self is UploadCallRequestLanguage.NL:
            return nl()
        if self is UploadCallRequestLanguage.EN:
            return en()
        if self is UploadCallRequestLanguage.EN_US:
            return en_us()
        if self is UploadCallRequestLanguage.EN_AU:
            return en_au()
        if self is UploadCallRequestLanguage.EN_GB:
            return en_gb()
        if self is UploadCallRequestLanguage.EN_NZ:
            return en_nz()
        if self is UploadCallRequestLanguage.EN_IN:
            return en_in()
        if self is UploadCallRequestLanguage.ET:
            return et()
        if self is UploadCallRequestLanguage.FI:
            return fi()
        if self is UploadCallRequestLanguage.NL_BE:
            return nl_be()
        if self is UploadCallRequestLanguage.FR:
            return fr()
        if self is UploadCallRequestLanguage.FR_CA:
            return fr_ca()
        if self is UploadCallRequestLanguage.DE:
            return de()
        if self is UploadCallRequestLanguage.DE_CH:
            return de_ch()
        if self is UploadCallRequestLanguage.EL:
            return el()
        if self is UploadCallRequestLanguage.HI:
            return hi()
        if self is UploadCallRequestLanguage.HU:
            return hu()
        if self is UploadCallRequestLanguage.ID:
            return id()
        if self is UploadCallRequestLanguage.IT:
            return it()
        if self is UploadCallRequestLanguage.JA:
            return ja()
        if self is UploadCallRequestLanguage.KO:
            return ko()
        if self is UploadCallRequestLanguage.KO_KR:
            return ko_kr()
        if self is UploadCallRequestLanguage.LV:
            return lv()
        if self is UploadCallRequestLanguage.LT:
            return lt()
        if self is UploadCallRequestLanguage.MS:
            return ms()
        if self is UploadCallRequestLanguage.NO:
            return no()
        if self is UploadCallRequestLanguage.PL:
            return pl()
        if self is UploadCallRequestLanguage.PT:
            return pt()
        if self is UploadCallRequestLanguage.PT_BR:
            return pt_br()
        if self is UploadCallRequestLanguage.PT_PT:
            return pt_pt()
        if self is UploadCallRequestLanguage.RO:
            return ro()
        if self is UploadCallRequestLanguage.RU:
            return ru()
        if self is UploadCallRequestLanguage.SK:
            return sk()
        if self is UploadCallRequestLanguage.ES:
            return es()
        if self is UploadCallRequestLanguage.ES419:
            return es419()
        if self is UploadCallRequestLanguage.SV:
            return sv()
        if self is UploadCallRequestLanguage.SV_SE:
            return sv_se()
        if self is UploadCallRequestLanguage.TH:
            return th()
        if self is UploadCallRequestLanguage.TH_TH:
            return th_th()
        if self is UploadCallRequestLanguage.TR:
            return tr()
        if self is UploadCallRequestLanguage.UK:
            return uk()
        if self is UploadCallRequestLanguage.VI:
            return vi()
