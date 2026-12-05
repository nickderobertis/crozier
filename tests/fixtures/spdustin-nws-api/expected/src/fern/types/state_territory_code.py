

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StateTerritoryCode(enum.StrEnum):
    AL = "AL"
    AK = "AK"
    AS = "AS"
    AR = "AR"
    AZ = "AZ"
    CA = "CA"
    CO = "CO"
    CT = "CT"
    DE = "DE"
    DC = "DC"
    FL = "FL"
    GA = "GA"
    GU = "GU"
    HI = "HI"
    ID = "ID"
    IL = "IL"
    IN = "IN"
    IA = "IA"
    KS = "KS"
    KY = "KY"
    LA = "LA"
    ME = "ME"
    MD = "MD"
    MA = "MA"
    MI = "MI"
    MN = "MN"
    MS = "MS"
    MO = "MO"
    MT = "MT"
    NE = "NE"
    NV = "NV"
    NH = "NH"
    NJ = "NJ"
    NM = "NM"
    NY = "NY"
    NC = "NC"
    ND = "ND"
    OH = "OH"
    OK = "OK"
    OR = "OR"
    PA = "PA"
    PR = "PR"
    RI = "RI"
    SC = "SC"
    SD = "SD"
    TN = "TN"
    TX = "TX"
    UT = "UT"
    VT = "VT"
    VI = "VI"
    VA = "VA"
    WA = "WA"
    WV = "WV"
    WI = "WI"
    WY = "WY"
    MP = "MP"
    PW = "PW"
    FM = "FM"
    MH = "MH"

    def visit(
        self,
        al: typing.Callable[[], T_Result],
        ak: typing.Callable[[], T_Result],
        as_: typing.Callable[[], T_Result],
        ar: typing.Callable[[], T_Result],
        az: typing.Callable[[], T_Result],
        ca: typing.Callable[[], T_Result],
        co: typing.Callable[[], T_Result],
        ct: typing.Callable[[], T_Result],
        de: typing.Callable[[], T_Result],
        dc: typing.Callable[[], T_Result],
        fl: typing.Callable[[], T_Result],
        ga: typing.Callable[[], T_Result],
        gu: typing.Callable[[], T_Result],
        hi: typing.Callable[[], T_Result],
        id: typing.Callable[[], T_Result],
        il: typing.Callable[[], T_Result],
        in_: typing.Callable[[], T_Result],
        ia: typing.Callable[[], T_Result],
        ks: typing.Callable[[], T_Result],
        ky: typing.Callable[[], T_Result],
        la: typing.Callable[[], T_Result],
        me: typing.Callable[[], T_Result],
        md: typing.Callable[[], T_Result],
        ma: typing.Callable[[], T_Result],
        mi: typing.Callable[[], T_Result],
        mn: typing.Callable[[], T_Result],
        ms: typing.Callable[[], T_Result],
        mo: typing.Callable[[], T_Result],
        mt: typing.Callable[[], T_Result],
        ne: typing.Callable[[], T_Result],
        nv: typing.Callable[[], T_Result],
        nh: typing.Callable[[], T_Result],
        nj: typing.Callable[[], T_Result],
        nm: typing.Callable[[], T_Result],
        ny: typing.Callable[[], T_Result],
        nc: typing.Callable[[], T_Result],
        nd: typing.Callable[[], T_Result],
        oh: typing.Callable[[], T_Result],
        ok: typing.Callable[[], T_Result],
        or_: typing.Callable[[], T_Result],
        pa: typing.Callable[[], T_Result],
        pr: typing.Callable[[], T_Result],
        ri: typing.Callable[[], T_Result],
        sc: typing.Callable[[], T_Result],
        sd: typing.Callable[[], T_Result],
        tn: typing.Callable[[], T_Result],
        tx: typing.Callable[[], T_Result],
        ut: typing.Callable[[], T_Result],
        vt: typing.Callable[[], T_Result],
        vi: typing.Callable[[], T_Result],
        va: typing.Callable[[], T_Result],
        wa: typing.Callable[[], T_Result],
        wv: typing.Callable[[], T_Result],
        wi: typing.Callable[[], T_Result],
        wy: typing.Callable[[], T_Result],
        mp: typing.Callable[[], T_Result],
        pw: typing.Callable[[], T_Result],
        fm: typing.Callable[[], T_Result],
        mh: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StateTerritoryCode.AL:
            return al()
        if self is StateTerritoryCode.AK:
            return ak()
        if self is StateTerritoryCode.AS:
            return as_()
        if self is StateTerritoryCode.AR:
            return ar()
        if self is StateTerritoryCode.AZ:
            return az()
        if self is StateTerritoryCode.CA:
            return ca()
        if self is StateTerritoryCode.CO:
            return co()
        if self is StateTerritoryCode.CT:
            return ct()
        if self is StateTerritoryCode.DE:
            return de()
        if self is StateTerritoryCode.DC:
            return dc()
        if self is StateTerritoryCode.FL:
            return fl()
        if self is StateTerritoryCode.GA:
            return ga()
        if self is StateTerritoryCode.GU:
            return gu()
        if self is StateTerritoryCode.HI:
            return hi()
        if self is StateTerritoryCode.ID:
            return id()
        if self is StateTerritoryCode.IL:
            return il()
        if self is StateTerritoryCode.IN:
            return in_()
        if self is StateTerritoryCode.IA:
            return ia()
        if self is StateTerritoryCode.KS:
            return ks()
        if self is StateTerritoryCode.KY:
            return ky()
        if self is StateTerritoryCode.LA:
            return la()
        if self is StateTerritoryCode.ME:
            return me()
        if self is StateTerritoryCode.MD:
            return md()
        if self is StateTerritoryCode.MA:
            return ma()
        if self is StateTerritoryCode.MI:
            return mi()
        if self is StateTerritoryCode.MN:
            return mn()
        if self is StateTerritoryCode.MS:
            return ms()
        if self is StateTerritoryCode.MO:
            return mo()
        if self is StateTerritoryCode.MT:
            return mt()
        if self is StateTerritoryCode.NE:
            return ne()
        if self is StateTerritoryCode.NV:
            return nv()
        if self is StateTerritoryCode.NH:
            return nh()
        if self is StateTerritoryCode.NJ:
            return nj()
        if self is StateTerritoryCode.NM:
            return nm()
        if self is StateTerritoryCode.NY:
            return ny()
        if self is StateTerritoryCode.NC:
            return nc()
        if self is StateTerritoryCode.ND:
            return nd()
        if self is StateTerritoryCode.OH:
            return oh()
        if self is StateTerritoryCode.OK:
            return ok()
        if self is StateTerritoryCode.OR:
            return or_()
        if self is StateTerritoryCode.PA:
            return pa()
        if self is StateTerritoryCode.PR:
            return pr()
        if self is StateTerritoryCode.RI:
            return ri()
        if self is StateTerritoryCode.SC:
            return sc()
        if self is StateTerritoryCode.SD:
            return sd()
        if self is StateTerritoryCode.TN:
            return tn()
        if self is StateTerritoryCode.TX:
            return tx()
        if self is StateTerritoryCode.UT:
            return ut()
        if self is StateTerritoryCode.VT:
            return vt()
        if self is StateTerritoryCode.VI:
            return vi()
        if self is StateTerritoryCode.VA:
            return va()
        if self is StateTerritoryCode.WA:
            return wa()
        if self is StateTerritoryCode.WV:
            return wv()
        if self is StateTerritoryCode.WI:
            return wi()
        if self is StateTerritoryCode.WY:
            return wy()
        if self is StateTerritoryCode.MP:
            return mp()
        if self is StateTerritoryCode.PW:
            return pw()
        if self is StateTerritoryCode.FM:
            return fm()
        if self is StateTerritoryCode.MH:
            return mh()
