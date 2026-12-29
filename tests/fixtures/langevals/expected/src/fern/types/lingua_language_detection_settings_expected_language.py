

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LinguaLanguageDetectionSettingsExpectedLanguage(enum.StrEnum):
    AF = "AF"
    AR = "AR"
    AZ = "AZ"
    BE = "BE"
    BG = "BG"
    BN = "BN"
    BS = "BS"
    CA = "CA"
    CS = "CS"
    CY = "CY"
    DA = "DA"
    DE = "DE"
    EL = "EL"
    EN = "EN"
    EO = "EO"
    ES = "ES"
    ET = "ET"
    EU = "EU"
    FA = "FA"
    FI = "FI"
    FR = "FR"
    GA = "GA"
    GU = "GU"
    HE = "HE"
    HI = "HI"
    HR = "HR"
    HU = "HU"
    HY = "HY"
    ID = "ID"
    IS = "IS"
    IT = "IT"
    JA = "JA"
    KA = "KA"
    KK = "KK"
    KO = "KO"
    LA = "LA"
    LG = "LG"
    LT = "LT"
    LV = "LV"
    MI = "MI"
    MK = "MK"
    MN = "MN"
    MR = "MR"
    MS = "MS"
    NB = "NB"
    NL = "NL"
    NN = "NN"
    PA = "PA"
    PL = "PL"
    PT = "PT"
    RO = "RO"
    RU = "RU"
    SK = "SK"
    SL = "SL"
    SN = "SN"
    SO = "SO"
    SQ = "SQ"
    SR = "SR"
    ST = "ST"
    SV = "SV"
    SW = "SW"
    TA = "TA"
    TE = "TE"
    TH = "TH"
    TL = "TL"
    TN = "TN"
    TR = "TR"
    TS = "TS"
    UK = "UK"
    UR = "UR"
    VI = "VI"
    XH = "XH"
    YO = "YO"
    ZH = "ZH"
    ZU = "ZU"

    def visit(
        self,
        af: typing.Callable[[], T_Result],
        ar: typing.Callable[[], T_Result],
        az: typing.Callable[[], T_Result],
        be: typing.Callable[[], T_Result],
        bg: typing.Callable[[], T_Result],
        bn: typing.Callable[[], T_Result],
        bs: typing.Callable[[], T_Result],
        ca: typing.Callable[[], T_Result],
        cs: typing.Callable[[], T_Result],
        cy: typing.Callable[[], T_Result],
        da: typing.Callable[[], T_Result],
        de: typing.Callable[[], T_Result],
        el: typing.Callable[[], T_Result],
        en: typing.Callable[[], T_Result],
        eo: typing.Callable[[], T_Result],
        es: typing.Callable[[], T_Result],
        et: typing.Callable[[], T_Result],
        eu: typing.Callable[[], T_Result],
        fa: typing.Callable[[], T_Result],
        fi: typing.Callable[[], T_Result],
        fr: typing.Callable[[], T_Result],
        ga: typing.Callable[[], T_Result],
        gu: typing.Callable[[], T_Result],
        he: typing.Callable[[], T_Result],
        hi: typing.Callable[[], T_Result],
        hr: typing.Callable[[], T_Result],
        hu: typing.Callable[[], T_Result],
        hy: typing.Callable[[], T_Result],
        id: typing.Callable[[], T_Result],
        is_: typing.Callable[[], T_Result],
        it: typing.Callable[[], T_Result],
        ja: typing.Callable[[], T_Result],
        ka: typing.Callable[[], T_Result],
        kk: typing.Callable[[], T_Result],
        ko: typing.Callable[[], T_Result],
        la: typing.Callable[[], T_Result],
        lg: typing.Callable[[], T_Result],
        lt: typing.Callable[[], T_Result],
        lv: typing.Callable[[], T_Result],
        mi: typing.Callable[[], T_Result],
        mk: typing.Callable[[], T_Result],
        mn: typing.Callable[[], T_Result],
        mr: typing.Callable[[], T_Result],
        ms: typing.Callable[[], T_Result],
        nb: typing.Callable[[], T_Result],
        nl: typing.Callable[[], T_Result],
        nn: typing.Callable[[], T_Result],
        pa: typing.Callable[[], T_Result],
        pl: typing.Callable[[], T_Result],
        pt: typing.Callable[[], T_Result],
        ro: typing.Callable[[], T_Result],
        ru: typing.Callable[[], T_Result],
        sk: typing.Callable[[], T_Result],
        sl: typing.Callable[[], T_Result],
        sn: typing.Callable[[], T_Result],
        so: typing.Callable[[], T_Result],
        sq: typing.Callable[[], T_Result],
        sr: typing.Callable[[], T_Result],
        st: typing.Callable[[], T_Result],
        sv: typing.Callable[[], T_Result],
        sw: typing.Callable[[], T_Result],
        ta: typing.Callable[[], T_Result],
        te: typing.Callable[[], T_Result],
        th: typing.Callable[[], T_Result],
        tl: typing.Callable[[], T_Result],
        tn: typing.Callable[[], T_Result],
        tr: typing.Callable[[], T_Result],
        ts: typing.Callable[[], T_Result],
        uk: typing.Callable[[], T_Result],
        ur: typing.Callable[[], T_Result],
        vi: typing.Callable[[], T_Result],
        xh: typing.Callable[[], T_Result],
        yo: typing.Callable[[], T_Result],
        zh: typing.Callable[[], T_Result],
        zu: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.AF:
            return af()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.AR:
            return ar()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.AZ:
            return az()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.BE:
            return be()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.BG:
            return bg()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.BN:
            return bn()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.BS:
            return bs()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.CA:
            return ca()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.CS:
            return cs()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.CY:
            return cy()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.DA:
            return da()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.DE:
            return de()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.EL:
            return el()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.EN:
            return en()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.EO:
            return eo()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.ES:
            return es()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.ET:
            return et()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.EU:
            return eu()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.FA:
            return fa()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.FI:
            return fi()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.FR:
            return fr()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.GA:
            return ga()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.GU:
            return gu()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.HE:
            return he()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.HI:
            return hi()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.HR:
            return hr()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.HU:
            return hu()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.HY:
            return hy()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.ID:
            return id()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.IS:
            return is_()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.IT:
            return it()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.JA:
            return ja()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.KA:
            return ka()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.KK:
            return kk()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.KO:
            return ko()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.LA:
            return la()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.LG:
            return lg()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.LT:
            return lt()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.LV:
            return lv()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.MI:
            return mi()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.MK:
            return mk()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.MN:
            return mn()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.MR:
            return mr()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.MS:
            return ms()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.NB:
            return nb()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.NL:
            return nl()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.NN:
            return nn()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.PA:
            return pa()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.PL:
            return pl()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.PT:
            return pt()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.RO:
            return ro()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.RU:
            return ru()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.SK:
            return sk()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.SL:
            return sl()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.SN:
            return sn()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.SO:
            return so()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.SQ:
            return sq()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.SR:
            return sr()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.ST:
            return st()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.SV:
            return sv()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.SW:
            return sw()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.TA:
            return ta()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.TE:
            return te()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.TH:
            return th()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.TL:
            return tl()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.TN:
            return tn()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.TR:
            return tr()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.TS:
            return ts()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.UK:
            return uk()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.UR:
            return ur()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.VI:
            return vi()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.XH:
            return xh()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.YO:
            return yo()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.ZH:
            return zh()
        if self is LinguaLanguageDetectionSettingsExpectedLanguage.ZU:
            return zu()
