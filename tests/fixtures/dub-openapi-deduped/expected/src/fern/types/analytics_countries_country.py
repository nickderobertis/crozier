

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalyticsCountriesCountry(enum.StrEnum):
    """
    The 2-letter ISO 3166-1 country code for the country associated with the location of the user. Learn more: https://d.to/geo
    """

    AF = "AF"
    AL = "AL"
    DZ = "DZ"
    AS = "AS"
    AD = "AD"
    AO = "AO"
    AI = "AI"
    AQ = "AQ"
    AG = "AG"
    AR = "AR"
    AM = "AM"
    AW = "AW"
    AU = "AU"
    AT = "AT"
    AZ = "AZ"
    BS = "BS"
    BH = "BH"
    BD = "BD"
    BB = "BB"
    BY = "BY"
    BE = "BE"
    BZ = "BZ"
    BJ = "BJ"
    BM = "BM"
    BT = "BT"
    BO = "BO"
    BA = "BA"
    BW = "BW"
    BV = "BV"
    BR = "BR"
    IO = "IO"
    BN = "BN"
    BG = "BG"
    BF = "BF"
    BI = "BI"
    KH = "KH"
    CM = "CM"
    CA = "CA"
    CV = "CV"
    KY = "KY"
    CF = "CF"
    TD = "TD"
    CL = "CL"
    CN = "CN"
    CX = "CX"
    CC = "CC"
    CO = "CO"
    KM = "KM"
    CG = "CG"
    CD = "CD"
    CK = "CK"
    CR = "CR"
    CI = "CI"
    HR = "HR"
    CU = "CU"
    CY = "CY"
    CZ = "CZ"
    DK = "DK"
    DJ = "DJ"
    DM = "DM"
    DO = "DO"
    EC = "EC"
    EG = "EG"
    SV = "SV"
    GQ = "GQ"
    ER = "ER"
    EE = "EE"
    ET = "ET"
    FK = "FK"
    FO = "FO"
    FJ = "FJ"
    FI = "FI"
    FR = "FR"
    GF = "GF"
    PF = "PF"
    TF = "TF"
    GA = "GA"
    GM = "GM"
    GE = "GE"
    DE = "DE"
    GH = "GH"
    GI = "GI"
    GR = "GR"
    GL = "GL"
    GD = "GD"
    GP = "GP"
    GU = "GU"
    GT = "GT"
    GN = "GN"
    GW = "GW"
    GY = "GY"
    HT = "HT"
    HM = "HM"
    VA = "VA"
    HN = "HN"
    HK = "HK"
    HU = "HU"
    IS = "IS"
    IN = "IN"
    ID = "ID"
    IR = "IR"
    IQ = "IQ"
    IE = "IE"
    IL = "IL"
    IT = "IT"
    JM = "JM"
    JP = "JP"
    JO = "JO"
    KZ = "KZ"
    KE = "KE"
    KI = "KI"
    KP = "KP"
    KR = "KR"
    KW = "KW"
    KG = "KG"
    LA = "LA"
    LV = "LV"
    LB = "LB"
    LS = "LS"
    LR = "LR"
    LY = "LY"
    LI = "LI"
    LT = "LT"
    LU = "LU"
    MO = "MO"
    MG = "MG"
    MW = "MW"
    MY = "MY"
    MV = "MV"
    ML = "ML"
    MT = "MT"
    MH = "MH"
    MQ = "MQ"
    MR = "MR"
    MU = "MU"
    YT = "YT"
    MX = "MX"
    FM = "FM"
    MD = "MD"
    MC = "MC"
    MN = "MN"
    MS = "MS"
    MA = "MA"
    MZ = "MZ"
    MM = "MM"
    NA = "NA"
    NR = "NR"
    NP = "NP"
    NL = "NL"
    NC = "NC"
    NZ = "NZ"
    NI = "NI"
    NE = "NE"
    NG = "NG"
    NU = "NU"
    NF = "NF"
    MK = "MK"
    MP = "MP"
    NO = "NO"
    OM = "OM"
    PK = "PK"
    PW = "PW"
    PS = "PS"
    PA = "PA"
    PG = "PG"
    PY = "PY"
    PE = "PE"
    PH = "PH"
    PN = "PN"
    PL = "PL"
    PT = "PT"
    PR = "PR"
    QA = "QA"
    RE = "RE"
    RO = "RO"
    RU = "RU"
    RW = "RW"
    SH = "SH"
    KN = "KN"
    LC = "LC"
    PM = "PM"
    VC = "VC"
    WS = "WS"
    SM = "SM"
    ST = "ST"
    SA = "SA"
    SN = "SN"
    SC = "SC"
    SL = "SL"
    SG = "SG"
    SK = "SK"
    SI = "SI"
    SB = "SB"
    SO = "SO"
    ZA = "ZA"
    GS = "GS"
    ES = "ES"
    LK = "LK"
    SD = "SD"
    SR = "SR"
    SJ = "SJ"
    SZ = "SZ"
    SE = "SE"
    CH = "CH"
    SY = "SY"
    TW = "TW"
    TJ = "TJ"
    TZ = "TZ"
    TH = "TH"
    TL = "TL"
    TG = "TG"
    TK = "TK"
    TO = "TO"
    TT = "TT"
    TN = "TN"
    TR = "TR"
    TM = "TM"
    TC = "TC"
    TV = "TV"
    UG = "UG"
    UA = "UA"
    AE = "AE"
    GB = "GB"
    US = "US"
    UM = "UM"
    UY = "UY"
    UZ = "UZ"
    VU = "VU"
    VE = "VE"
    VN = "VN"
    VG = "VG"
    VI = "VI"
    WF = "WF"
    EH = "EH"
    YE = "YE"
    ZM = "ZM"
    ZW = "ZW"
    AX = "AX"
    BQ = "BQ"
    CW = "CW"
    GG = "GG"
    IM = "IM"
    JE = "JE"
    ME = "ME"
    BL = "BL"
    MF = "MF"
    RS = "RS"
    SX = "SX"
    SS = "SS"
    XK = "XK"

    def visit(
        self,
        af: typing.Callable[[], T_Result],
        al: typing.Callable[[], T_Result],
        dz: typing.Callable[[], T_Result],
        as_: typing.Callable[[], T_Result],
        ad: typing.Callable[[], T_Result],
        ao: typing.Callable[[], T_Result],
        ai: typing.Callable[[], T_Result],
        aq: typing.Callable[[], T_Result],
        ag: typing.Callable[[], T_Result],
        ar: typing.Callable[[], T_Result],
        am: typing.Callable[[], T_Result],
        aw: typing.Callable[[], T_Result],
        au: typing.Callable[[], T_Result],
        at: typing.Callable[[], T_Result],
        az: typing.Callable[[], T_Result],
        bs: typing.Callable[[], T_Result],
        bh: typing.Callable[[], T_Result],
        bd: typing.Callable[[], T_Result],
        bb: typing.Callable[[], T_Result],
        by: typing.Callable[[], T_Result],
        be: typing.Callable[[], T_Result],
        bz: typing.Callable[[], T_Result],
        bj: typing.Callable[[], T_Result],
        bm: typing.Callable[[], T_Result],
        bt: typing.Callable[[], T_Result],
        bo: typing.Callable[[], T_Result],
        ba: typing.Callable[[], T_Result],
        bw: typing.Callable[[], T_Result],
        bv: typing.Callable[[], T_Result],
        br: typing.Callable[[], T_Result],
        io: typing.Callable[[], T_Result],
        bn: typing.Callable[[], T_Result],
        bg: typing.Callable[[], T_Result],
        bf: typing.Callable[[], T_Result],
        bi: typing.Callable[[], T_Result],
        kh: typing.Callable[[], T_Result],
        cm: typing.Callable[[], T_Result],
        ca: typing.Callable[[], T_Result],
        cv: typing.Callable[[], T_Result],
        ky: typing.Callable[[], T_Result],
        cf: typing.Callable[[], T_Result],
        td: typing.Callable[[], T_Result],
        cl: typing.Callable[[], T_Result],
        cn: typing.Callable[[], T_Result],
        cx: typing.Callable[[], T_Result],
        cc: typing.Callable[[], T_Result],
        co: typing.Callable[[], T_Result],
        km: typing.Callable[[], T_Result],
        cg: typing.Callable[[], T_Result],
        cd: typing.Callable[[], T_Result],
        ck: typing.Callable[[], T_Result],
        cr: typing.Callable[[], T_Result],
        ci: typing.Callable[[], T_Result],
        hr: typing.Callable[[], T_Result],
        cu: typing.Callable[[], T_Result],
        cy: typing.Callable[[], T_Result],
        cz: typing.Callable[[], T_Result],
        dk: typing.Callable[[], T_Result],
        dj: typing.Callable[[], T_Result],
        dm: typing.Callable[[], T_Result],
        do: typing.Callable[[], T_Result],
        ec: typing.Callable[[], T_Result],
        eg: typing.Callable[[], T_Result],
        sv: typing.Callable[[], T_Result],
        gq: typing.Callable[[], T_Result],
        er: typing.Callable[[], T_Result],
        ee: typing.Callable[[], T_Result],
        et: typing.Callable[[], T_Result],
        fk: typing.Callable[[], T_Result],
        fo: typing.Callable[[], T_Result],
        fj: typing.Callable[[], T_Result],
        fi: typing.Callable[[], T_Result],
        fr: typing.Callable[[], T_Result],
        gf: typing.Callable[[], T_Result],
        pf: typing.Callable[[], T_Result],
        tf: typing.Callable[[], T_Result],
        ga: typing.Callable[[], T_Result],
        gm: typing.Callable[[], T_Result],
        ge: typing.Callable[[], T_Result],
        de: typing.Callable[[], T_Result],
        gh: typing.Callable[[], T_Result],
        gi: typing.Callable[[], T_Result],
        gr: typing.Callable[[], T_Result],
        gl: typing.Callable[[], T_Result],
        gd: typing.Callable[[], T_Result],
        gp: typing.Callable[[], T_Result],
        gu: typing.Callable[[], T_Result],
        gt: typing.Callable[[], T_Result],
        gn: typing.Callable[[], T_Result],
        gw: typing.Callable[[], T_Result],
        gy: typing.Callable[[], T_Result],
        ht: typing.Callable[[], T_Result],
        hm: typing.Callable[[], T_Result],
        va: typing.Callable[[], T_Result],
        hn: typing.Callable[[], T_Result],
        hk: typing.Callable[[], T_Result],
        hu: typing.Callable[[], T_Result],
        is_: typing.Callable[[], T_Result],
        in_: typing.Callable[[], T_Result],
        id: typing.Callable[[], T_Result],
        ir: typing.Callable[[], T_Result],
        iq: typing.Callable[[], T_Result],
        ie: typing.Callable[[], T_Result],
        il: typing.Callable[[], T_Result],
        it: typing.Callable[[], T_Result],
        jm: typing.Callable[[], T_Result],
        jp: typing.Callable[[], T_Result],
        jo: typing.Callable[[], T_Result],
        kz: typing.Callable[[], T_Result],
        ke: typing.Callable[[], T_Result],
        ki: typing.Callable[[], T_Result],
        kp: typing.Callable[[], T_Result],
        kr: typing.Callable[[], T_Result],
        kw: typing.Callable[[], T_Result],
        kg: typing.Callable[[], T_Result],
        la: typing.Callable[[], T_Result],
        lv: typing.Callable[[], T_Result],
        lb: typing.Callable[[], T_Result],
        ls: typing.Callable[[], T_Result],
        lr: typing.Callable[[], T_Result],
        ly: typing.Callable[[], T_Result],
        li: typing.Callable[[], T_Result],
        lt: typing.Callable[[], T_Result],
        lu: typing.Callable[[], T_Result],
        mo: typing.Callable[[], T_Result],
        mg: typing.Callable[[], T_Result],
        mw: typing.Callable[[], T_Result],
        my: typing.Callable[[], T_Result],
        mv: typing.Callable[[], T_Result],
        ml: typing.Callable[[], T_Result],
        mt: typing.Callable[[], T_Result],
        mh: typing.Callable[[], T_Result],
        mq: typing.Callable[[], T_Result],
        mr: typing.Callable[[], T_Result],
        mu: typing.Callable[[], T_Result],
        yt: typing.Callable[[], T_Result],
        mx: typing.Callable[[], T_Result],
        fm: typing.Callable[[], T_Result],
        md: typing.Callable[[], T_Result],
        mc: typing.Callable[[], T_Result],
        mn: typing.Callable[[], T_Result],
        ms: typing.Callable[[], T_Result],
        ma: typing.Callable[[], T_Result],
        mz: typing.Callable[[], T_Result],
        mm: typing.Callable[[], T_Result],
        na: typing.Callable[[], T_Result],
        nr: typing.Callable[[], T_Result],
        np: typing.Callable[[], T_Result],
        nl: typing.Callable[[], T_Result],
        nc: typing.Callable[[], T_Result],
        nz: typing.Callable[[], T_Result],
        ni: typing.Callable[[], T_Result],
        ne: typing.Callable[[], T_Result],
        ng: typing.Callable[[], T_Result],
        nu: typing.Callable[[], T_Result],
        nf: typing.Callable[[], T_Result],
        mk: typing.Callable[[], T_Result],
        mp: typing.Callable[[], T_Result],
        no: typing.Callable[[], T_Result],
        om: typing.Callable[[], T_Result],
        pk: typing.Callable[[], T_Result],
        pw: typing.Callable[[], T_Result],
        ps: typing.Callable[[], T_Result],
        pa: typing.Callable[[], T_Result],
        pg: typing.Callable[[], T_Result],
        py: typing.Callable[[], T_Result],
        pe: typing.Callable[[], T_Result],
        ph: typing.Callable[[], T_Result],
        pn: typing.Callable[[], T_Result],
        pl: typing.Callable[[], T_Result],
        pt: typing.Callable[[], T_Result],
        pr: typing.Callable[[], T_Result],
        qa: typing.Callable[[], T_Result],
        re: typing.Callable[[], T_Result],
        ro: typing.Callable[[], T_Result],
        ru: typing.Callable[[], T_Result],
        rw: typing.Callable[[], T_Result],
        sh: typing.Callable[[], T_Result],
        kn: typing.Callable[[], T_Result],
        lc: typing.Callable[[], T_Result],
        pm: typing.Callable[[], T_Result],
        vc: typing.Callable[[], T_Result],
        ws: typing.Callable[[], T_Result],
        sm: typing.Callable[[], T_Result],
        st: typing.Callable[[], T_Result],
        sa: typing.Callable[[], T_Result],
        sn: typing.Callable[[], T_Result],
        sc: typing.Callable[[], T_Result],
        sl: typing.Callable[[], T_Result],
        sg: typing.Callable[[], T_Result],
        sk: typing.Callable[[], T_Result],
        si: typing.Callable[[], T_Result],
        sb: typing.Callable[[], T_Result],
        so: typing.Callable[[], T_Result],
        za: typing.Callable[[], T_Result],
        gs: typing.Callable[[], T_Result],
        es: typing.Callable[[], T_Result],
        lk: typing.Callable[[], T_Result],
        sd: typing.Callable[[], T_Result],
        sr: typing.Callable[[], T_Result],
        sj: typing.Callable[[], T_Result],
        sz: typing.Callable[[], T_Result],
        se: typing.Callable[[], T_Result],
        ch: typing.Callable[[], T_Result],
        sy: typing.Callable[[], T_Result],
        tw: typing.Callable[[], T_Result],
        tj: typing.Callable[[], T_Result],
        tz: typing.Callable[[], T_Result],
        th: typing.Callable[[], T_Result],
        tl: typing.Callable[[], T_Result],
        tg: typing.Callable[[], T_Result],
        tk: typing.Callable[[], T_Result],
        to: typing.Callable[[], T_Result],
        tt: typing.Callable[[], T_Result],
        tn: typing.Callable[[], T_Result],
        tr: typing.Callable[[], T_Result],
        tm: typing.Callable[[], T_Result],
        tc: typing.Callable[[], T_Result],
        tv: typing.Callable[[], T_Result],
        ug: typing.Callable[[], T_Result],
        ua: typing.Callable[[], T_Result],
        ae: typing.Callable[[], T_Result],
        gb: typing.Callable[[], T_Result],
        us: typing.Callable[[], T_Result],
        um: typing.Callable[[], T_Result],
        uy: typing.Callable[[], T_Result],
        uz: typing.Callable[[], T_Result],
        vu: typing.Callable[[], T_Result],
        ve: typing.Callable[[], T_Result],
        vn: typing.Callable[[], T_Result],
        vg: typing.Callable[[], T_Result],
        vi: typing.Callable[[], T_Result],
        wf: typing.Callable[[], T_Result],
        eh: typing.Callable[[], T_Result],
        ye: typing.Callable[[], T_Result],
        zm: typing.Callable[[], T_Result],
        zw: typing.Callable[[], T_Result],
        ax: typing.Callable[[], T_Result],
        bq: typing.Callable[[], T_Result],
        cw: typing.Callable[[], T_Result],
        gg: typing.Callable[[], T_Result],
        im: typing.Callable[[], T_Result],
        je: typing.Callable[[], T_Result],
        me: typing.Callable[[], T_Result],
        bl: typing.Callable[[], T_Result],
        mf: typing.Callable[[], T_Result],
        rs: typing.Callable[[], T_Result],
        sx: typing.Callable[[], T_Result],
        ss: typing.Callable[[], T_Result],
        xk: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnalyticsCountriesCountry.AF:
            return af()
        if self is AnalyticsCountriesCountry.AL:
            return al()
        if self is AnalyticsCountriesCountry.DZ:
            return dz()
        if self is AnalyticsCountriesCountry.AS:
            return as_()
        if self is AnalyticsCountriesCountry.AD:
            return ad()
        if self is AnalyticsCountriesCountry.AO:
            return ao()
        if self is AnalyticsCountriesCountry.AI:
            return ai()
        if self is AnalyticsCountriesCountry.AQ:
            return aq()
        if self is AnalyticsCountriesCountry.AG:
            return ag()
        if self is AnalyticsCountriesCountry.AR:
            return ar()
        if self is AnalyticsCountriesCountry.AM:
            return am()
        if self is AnalyticsCountriesCountry.AW:
            return aw()
        if self is AnalyticsCountriesCountry.AU:
            return au()
        if self is AnalyticsCountriesCountry.AT:
            return at()
        if self is AnalyticsCountriesCountry.AZ:
            return az()
        if self is AnalyticsCountriesCountry.BS:
            return bs()
        if self is AnalyticsCountriesCountry.BH:
            return bh()
        if self is AnalyticsCountriesCountry.BD:
            return bd()
        if self is AnalyticsCountriesCountry.BB:
            return bb()
        if self is AnalyticsCountriesCountry.BY:
            return by()
        if self is AnalyticsCountriesCountry.BE:
            return be()
        if self is AnalyticsCountriesCountry.BZ:
            return bz()
        if self is AnalyticsCountriesCountry.BJ:
            return bj()
        if self is AnalyticsCountriesCountry.BM:
            return bm()
        if self is AnalyticsCountriesCountry.BT:
            return bt()
        if self is AnalyticsCountriesCountry.BO:
            return bo()
        if self is AnalyticsCountriesCountry.BA:
            return ba()
        if self is AnalyticsCountriesCountry.BW:
            return bw()
        if self is AnalyticsCountriesCountry.BV:
            return bv()
        if self is AnalyticsCountriesCountry.BR:
            return br()
        if self is AnalyticsCountriesCountry.IO:
            return io()
        if self is AnalyticsCountriesCountry.BN:
            return bn()
        if self is AnalyticsCountriesCountry.BG:
            return bg()
        if self is AnalyticsCountriesCountry.BF:
            return bf()
        if self is AnalyticsCountriesCountry.BI:
            return bi()
        if self is AnalyticsCountriesCountry.KH:
            return kh()
        if self is AnalyticsCountriesCountry.CM:
            return cm()
        if self is AnalyticsCountriesCountry.CA:
            return ca()
        if self is AnalyticsCountriesCountry.CV:
            return cv()
        if self is AnalyticsCountriesCountry.KY:
            return ky()
        if self is AnalyticsCountriesCountry.CF:
            return cf()
        if self is AnalyticsCountriesCountry.TD:
            return td()
        if self is AnalyticsCountriesCountry.CL:
            return cl()
        if self is AnalyticsCountriesCountry.CN:
            return cn()
        if self is AnalyticsCountriesCountry.CX:
            return cx()
        if self is AnalyticsCountriesCountry.CC:
            return cc()
        if self is AnalyticsCountriesCountry.CO:
            return co()
        if self is AnalyticsCountriesCountry.KM:
            return km()
        if self is AnalyticsCountriesCountry.CG:
            return cg()
        if self is AnalyticsCountriesCountry.CD:
            return cd()
        if self is AnalyticsCountriesCountry.CK:
            return ck()
        if self is AnalyticsCountriesCountry.CR:
            return cr()
        if self is AnalyticsCountriesCountry.CI:
            return ci()
        if self is AnalyticsCountriesCountry.HR:
            return hr()
        if self is AnalyticsCountriesCountry.CU:
            return cu()
        if self is AnalyticsCountriesCountry.CY:
            return cy()
        if self is AnalyticsCountriesCountry.CZ:
            return cz()
        if self is AnalyticsCountriesCountry.DK:
            return dk()
        if self is AnalyticsCountriesCountry.DJ:
            return dj()
        if self is AnalyticsCountriesCountry.DM:
            return dm()
        if self is AnalyticsCountriesCountry.DO:
            return do()
        if self is AnalyticsCountriesCountry.EC:
            return ec()
        if self is AnalyticsCountriesCountry.EG:
            return eg()
        if self is AnalyticsCountriesCountry.SV:
            return sv()
        if self is AnalyticsCountriesCountry.GQ:
            return gq()
        if self is AnalyticsCountriesCountry.ER:
            return er()
        if self is AnalyticsCountriesCountry.EE:
            return ee()
        if self is AnalyticsCountriesCountry.ET:
            return et()
        if self is AnalyticsCountriesCountry.FK:
            return fk()
        if self is AnalyticsCountriesCountry.FO:
            return fo()
        if self is AnalyticsCountriesCountry.FJ:
            return fj()
        if self is AnalyticsCountriesCountry.FI:
            return fi()
        if self is AnalyticsCountriesCountry.FR:
            return fr()
        if self is AnalyticsCountriesCountry.GF:
            return gf()
        if self is AnalyticsCountriesCountry.PF:
            return pf()
        if self is AnalyticsCountriesCountry.TF:
            return tf()
        if self is AnalyticsCountriesCountry.GA:
            return ga()
        if self is AnalyticsCountriesCountry.GM:
            return gm()
        if self is AnalyticsCountriesCountry.GE:
            return ge()
        if self is AnalyticsCountriesCountry.DE:
            return de()
        if self is AnalyticsCountriesCountry.GH:
            return gh()
        if self is AnalyticsCountriesCountry.GI:
            return gi()
        if self is AnalyticsCountriesCountry.GR:
            return gr()
        if self is AnalyticsCountriesCountry.GL:
            return gl()
        if self is AnalyticsCountriesCountry.GD:
            return gd()
        if self is AnalyticsCountriesCountry.GP:
            return gp()
        if self is AnalyticsCountriesCountry.GU:
            return gu()
        if self is AnalyticsCountriesCountry.GT:
            return gt()
        if self is AnalyticsCountriesCountry.GN:
            return gn()
        if self is AnalyticsCountriesCountry.GW:
            return gw()
        if self is AnalyticsCountriesCountry.GY:
            return gy()
        if self is AnalyticsCountriesCountry.HT:
            return ht()
        if self is AnalyticsCountriesCountry.HM:
            return hm()
        if self is AnalyticsCountriesCountry.VA:
            return va()
        if self is AnalyticsCountriesCountry.HN:
            return hn()
        if self is AnalyticsCountriesCountry.HK:
            return hk()
        if self is AnalyticsCountriesCountry.HU:
            return hu()
        if self is AnalyticsCountriesCountry.IS:
            return is_()
        if self is AnalyticsCountriesCountry.IN:
            return in_()
        if self is AnalyticsCountriesCountry.ID:
            return id()
        if self is AnalyticsCountriesCountry.IR:
            return ir()
        if self is AnalyticsCountriesCountry.IQ:
            return iq()
        if self is AnalyticsCountriesCountry.IE:
            return ie()
        if self is AnalyticsCountriesCountry.IL:
            return il()
        if self is AnalyticsCountriesCountry.IT:
            return it()
        if self is AnalyticsCountriesCountry.JM:
            return jm()
        if self is AnalyticsCountriesCountry.JP:
            return jp()
        if self is AnalyticsCountriesCountry.JO:
            return jo()
        if self is AnalyticsCountriesCountry.KZ:
            return kz()
        if self is AnalyticsCountriesCountry.KE:
            return ke()
        if self is AnalyticsCountriesCountry.KI:
            return ki()
        if self is AnalyticsCountriesCountry.KP:
            return kp()
        if self is AnalyticsCountriesCountry.KR:
            return kr()
        if self is AnalyticsCountriesCountry.KW:
            return kw()
        if self is AnalyticsCountriesCountry.KG:
            return kg()
        if self is AnalyticsCountriesCountry.LA:
            return la()
        if self is AnalyticsCountriesCountry.LV:
            return lv()
        if self is AnalyticsCountriesCountry.LB:
            return lb()
        if self is AnalyticsCountriesCountry.LS:
            return ls()
        if self is AnalyticsCountriesCountry.LR:
            return lr()
        if self is AnalyticsCountriesCountry.LY:
            return ly()
        if self is AnalyticsCountriesCountry.LI:
            return li()
        if self is AnalyticsCountriesCountry.LT:
            return lt()
        if self is AnalyticsCountriesCountry.LU:
            return lu()
        if self is AnalyticsCountriesCountry.MO:
            return mo()
        if self is AnalyticsCountriesCountry.MG:
            return mg()
        if self is AnalyticsCountriesCountry.MW:
            return mw()
        if self is AnalyticsCountriesCountry.MY:
            return my()
        if self is AnalyticsCountriesCountry.MV:
            return mv()
        if self is AnalyticsCountriesCountry.ML:
            return ml()
        if self is AnalyticsCountriesCountry.MT:
            return mt()
        if self is AnalyticsCountriesCountry.MH:
            return mh()
        if self is AnalyticsCountriesCountry.MQ:
            return mq()
        if self is AnalyticsCountriesCountry.MR:
            return mr()
        if self is AnalyticsCountriesCountry.MU:
            return mu()
        if self is AnalyticsCountriesCountry.YT:
            return yt()
        if self is AnalyticsCountriesCountry.MX:
            return mx()
        if self is AnalyticsCountriesCountry.FM:
            return fm()
        if self is AnalyticsCountriesCountry.MD:
            return md()
        if self is AnalyticsCountriesCountry.MC:
            return mc()
        if self is AnalyticsCountriesCountry.MN:
            return mn()
        if self is AnalyticsCountriesCountry.MS:
            return ms()
        if self is AnalyticsCountriesCountry.MA:
            return ma()
        if self is AnalyticsCountriesCountry.MZ:
            return mz()
        if self is AnalyticsCountriesCountry.MM:
            return mm()
        if self is AnalyticsCountriesCountry.NA:
            return na()
        if self is AnalyticsCountriesCountry.NR:
            return nr()
        if self is AnalyticsCountriesCountry.NP:
            return np()
        if self is AnalyticsCountriesCountry.NL:
            return nl()
        if self is AnalyticsCountriesCountry.NC:
            return nc()
        if self is AnalyticsCountriesCountry.NZ:
            return nz()
        if self is AnalyticsCountriesCountry.NI:
            return ni()
        if self is AnalyticsCountriesCountry.NE:
            return ne()
        if self is AnalyticsCountriesCountry.NG:
            return ng()
        if self is AnalyticsCountriesCountry.NU:
            return nu()
        if self is AnalyticsCountriesCountry.NF:
            return nf()
        if self is AnalyticsCountriesCountry.MK:
            return mk()
        if self is AnalyticsCountriesCountry.MP:
            return mp()
        if self is AnalyticsCountriesCountry.NO:
            return no()
        if self is AnalyticsCountriesCountry.OM:
            return om()
        if self is AnalyticsCountriesCountry.PK:
            return pk()
        if self is AnalyticsCountriesCountry.PW:
            return pw()
        if self is AnalyticsCountriesCountry.PS:
            return ps()
        if self is AnalyticsCountriesCountry.PA:
            return pa()
        if self is AnalyticsCountriesCountry.PG:
            return pg()
        if self is AnalyticsCountriesCountry.PY:
            return py()
        if self is AnalyticsCountriesCountry.PE:
            return pe()
        if self is AnalyticsCountriesCountry.PH:
            return ph()
        if self is AnalyticsCountriesCountry.PN:
            return pn()
        if self is AnalyticsCountriesCountry.PL:
            return pl()
        if self is AnalyticsCountriesCountry.PT:
            return pt()
        if self is AnalyticsCountriesCountry.PR:
            return pr()
        if self is AnalyticsCountriesCountry.QA:
            return qa()
        if self is AnalyticsCountriesCountry.RE:
            return re()
        if self is AnalyticsCountriesCountry.RO:
            return ro()
        if self is AnalyticsCountriesCountry.RU:
            return ru()
        if self is AnalyticsCountriesCountry.RW:
            return rw()
        if self is AnalyticsCountriesCountry.SH:
            return sh()
        if self is AnalyticsCountriesCountry.KN:
            return kn()
        if self is AnalyticsCountriesCountry.LC:
            return lc()
        if self is AnalyticsCountriesCountry.PM:
            return pm()
        if self is AnalyticsCountriesCountry.VC:
            return vc()
        if self is AnalyticsCountriesCountry.WS:
            return ws()
        if self is AnalyticsCountriesCountry.SM:
            return sm()
        if self is AnalyticsCountriesCountry.ST:
            return st()
        if self is AnalyticsCountriesCountry.SA:
            return sa()
        if self is AnalyticsCountriesCountry.SN:
            return sn()
        if self is AnalyticsCountriesCountry.SC:
            return sc()
        if self is AnalyticsCountriesCountry.SL:
            return sl()
        if self is AnalyticsCountriesCountry.SG:
            return sg()
        if self is AnalyticsCountriesCountry.SK:
            return sk()
        if self is AnalyticsCountriesCountry.SI:
            return si()
        if self is AnalyticsCountriesCountry.SB:
            return sb()
        if self is AnalyticsCountriesCountry.SO:
            return so()
        if self is AnalyticsCountriesCountry.ZA:
            return za()
        if self is AnalyticsCountriesCountry.GS:
            return gs()
        if self is AnalyticsCountriesCountry.ES:
            return es()
        if self is AnalyticsCountriesCountry.LK:
            return lk()
        if self is AnalyticsCountriesCountry.SD:
            return sd()
        if self is AnalyticsCountriesCountry.SR:
            return sr()
        if self is AnalyticsCountriesCountry.SJ:
            return sj()
        if self is AnalyticsCountriesCountry.SZ:
            return sz()
        if self is AnalyticsCountriesCountry.SE:
            return se()
        if self is AnalyticsCountriesCountry.CH:
            return ch()
        if self is AnalyticsCountriesCountry.SY:
            return sy()
        if self is AnalyticsCountriesCountry.TW:
            return tw()
        if self is AnalyticsCountriesCountry.TJ:
            return tj()
        if self is AnalyticsCountriesCountry.TZ:
            return tz()
        if self is AnalyticsCountriesCountry.TH:
            return th()
        if self is AnalyticsCountriesCountry.TL:
            return tl()
        if self is AnalyticsCountriesCountry.TG:
            return tg()
        if self is AnalyticsCountriesCountry.TK:
            return tk()
        if self is AnalyticsCountriesCountry.TO:
            return to()
        if self is AnalyticsCountriesCountry.TT:
            return tt()
        if self is AnalyticsCountriesCountry.TN:
            return tn()
        if self is AnalyticsCountriesCountry.TR:
            return tr()
        if self is AnalyticsCountriesCountry.TM:
            return tm()
        if self is AnalyticsCountriesCountry.TC:
            return tc()
        if self is AnalyticsCountriesCountry.TV:
            return tv()
        if self is AnalyticsCountriesCountry.UG:
            return ug()
        if self is AnalyticsCountriesCountry.UA:
            return ua()
        if self is AnalyticsCountriesCountry.AE:
            return ae()
        if self is AnalyticsCountriesCountry.GB:
            return gb()
        if self is AnalyticsCountriesCountry.US:
            return us()
        if self is AnalyticsCountriesCountry.UM:
            return um()
        if self is AnalyticsCountriesCountry.UY:
            return uy()
        if self is AnalyticsCountriesCountry.UZ:
            return uz()
        if self is AnalyticsCountriesCountry.VU:
            return vu()
        if self is AnalyticsCountriesCountry.VE:
            return ve()
        if self is AnalyticsCountriesCountry.VN:
            return vn()
        if self is AnalyticsCountriesCountry.VG:
            return vg()
        if self is AnalyticsCountriesCountry.VI:
            return vi()
        if self is AnalyticsCountriesCountry.WF:
            return wf()
        if self is AnalyticsCountriesCountry.EH:
            return eh()
        if self is AnalyticsCountriesCountry.YE:
            return ye()
        if self is AnalyticsCountriesCountry.ZM:
            return zm()
        if self is AnalyticsCountriesCountry.ZW:
            return zw()
        if self is AnalyticsCountriesCountry.AX:
            return ax()
        if self is AnalyticsCountriesCountry.BQ:
            return bq()
        if self is AnalyticsCountriesCountry.CW:
            return cw()
        if self is AnalyticsCountriesCountry.GG:
            return gg()
        if self is AnalyticsCountriesCountry.IM:
            return im()
        if self is AnalyticsCountriesCountry.JE:
            return je()
        if self is AnalyticsCountriesCountry.ME:
            return me()
        if self is AnalyticsCountriesCountry.BL:
            return bl()
        if self is AnalyticsCountriesCountry.MF:
            return mf()
        if self is AnalyticsCountriesCountry.RS:
            return rs()
        if self is AnalyticsCountriesCountry.SX:
            return sx()
        if self is AnalyticsCountriesCountry.SS:
            return ss()
        if self is AnalyticsCountriesCountry.XK:
            return xk()
