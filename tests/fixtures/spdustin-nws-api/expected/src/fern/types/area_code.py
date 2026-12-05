

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AreaCode(enum.StrEnum):
    """
    State/territory codes and marine area codes
    """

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
    AM = "AM"
    AN = "AN"
    GM = "GM"
    LC = "LC"
    LE = "LE"
    LH = "LH"
    LM = "LM"
    LO = "LO"
    LS = "LS"
    PH = "PH"
    PK = "PK"
    PM = "PM"
    PS = "PS"
    PZ = "PZ"
    SL = "SL"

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
        am: typing.Callable[[], T_Result],
        an: typing.Callable[[], T_Result],
        gm: typing.Callable[[], T_Result],
        lc: typing.Callable[[], T_Result],
        le: typing.Callable[[], T_Result],
        lh: typing.Callable[[], T_Result],
        lm: typing.Callable[[], T_Result],
        lo: typing.Callable[[], T_Result],
        ls: typing.Callable[[], T_Result],
        ph: typing.Callable[[], T_Result],
        pk: typing.Callable[[], T_Result],
        pm: typing.Callable[[], T_Result],
        ps: typing.Callable[[], T_Result],
        pz: typing.Callable[[], T_Result],
        sl: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AreaCode.AL:
            return al()
        if self is AreaCode.AK:
            return ak()
        if self is AreaCode.AS:
            return as_()
        if self is AreaCode.AR:
            return ar()
        if self is AreaCode.AZ:
            return az()
        if self is AreaCode.CA:
            return ca()
        if self is AreaCode.CO:
            return co()
        if self is AreaCode.CT:
            return ct()
        if self is AreaCode.DE:
            return de()
        if self is AreaCode.DC:
            return dc()
        if self is AreaCode.FL:
            return fl()
        if self is AreaCode.GA:
            return ga()
        if self is AreaCode.GU:
            return gu()
        if self is AreaCode.HI:
            return hi()
        if self is AreaCode.ID:
            return id()
        if self is AreaCode.IL:
            return il()
        if self is AreaCode.IN:
            return in_()
        if self is AreaCode.IA:
            return ia()
        if self is AreaCode.KS:
            return ks()
        if self is AreaCode.KY:
            return ky()
        if self is AreaCode.LA:
            return la()
        if self is AreaCode.ME:
            return me()
        if self is AreaCode.MD:
            return md()
        if self is AreaCode.MA:
            return ma()
        if self is AreaCode.MI:
            return mi()
        if self is AreaCode.MN:
            return mn()
        if self is AreaCode.MS:
            return ms()
        if self is AreaCode.MO:
            return mo()
        if self is AreaCode.MT:
            return mt()
        if self is AreaCode.NE:
            return ne()
        if self is AreaCode.NV:
            return nv()
        if self is AreaCode.NH:
            return nh()
        if self is AreaCode.NJ:
            return nj()
        if self is AreaCode.NM:
            return nm()
        if self is AreaCode.NY:
            return ny()
        if self is AreaCode.NC:
            return nc()
        if self is AreaCode.ND:
            return nd()
        if self is AreaCode.OH:
            return oh()
        if self is AreaCode.OK:
            return ok()
        if self is AreaCode.OR:
            return or_()
        if self is AreaCode.PA:
            return pa()
        if self is AreaCode.PR:
            return pr()
        if self is AreaCode.RI:
            return ri()
        if self is AreaCode.SC:
            return sc()
        if self is AreaCode.SD:
            return sd()
        if self is AreaCode.TN:
            return tn()
        if self is AreaCode.TX:
            return tx()
        if self is AreaCode.UT:
            return ut()
        if self is AreaCode.VT:
            return vt()
        if self is AreaCode.VI:
            return vi()
        if self is AreaCode.VA:
            return va()
        if self is AreaCode.WA:
            return wa()
        if self is AreaCode.WV:
            return wv()
        if self is AreaCode.WI:
            return wi()
        if self is AreaCode.WY:
            return wy()
        if self is AreaCode.MP:
            return mp()
        if self is AreaCode.PW:
            return pw()
        if self is AreaCode.FM:
            return fm()
        if self is AreaCode.MH:
            return mh()
        if self is AreaCode.AM:
            return am()
        if self is AreaCode.AN:
            return an()
        if self is AreaCode.GM:
            return gm()
        if self is AreaCode.LC:
            return lc()
        if self is AreaCode.LE:
            return le()
        if self is AreaCode.LH:
            return lh()
        if self is AreaCode.LM:
            return lm()
        if self is AreaCode.LO:
            return lo()
        if self is AreaCode.LS:
            return ls()
        if self is AreaCode.PH:
            return ph()
        if self is AreaCode.PK:
            return pk()
        if self is AreaCode.PM:
            return pm()
        if self is AreaCode.PS:
            return ps()
        if self is AreaCode.PZ:
            return pz()
        if self is AreaCode.SL:
            return sl()
