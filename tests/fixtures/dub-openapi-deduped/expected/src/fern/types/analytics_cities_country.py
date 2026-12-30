

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnalyticsCitiesCountry(enum.StrEnum):
    """
    The 2-letter country code of the city: https://d.to/geo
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
        if self is AnalyticsCitiesCountry.AF:
            return af()
        if self is AnalyticsCitiesCountry.AL:
            return al()
        if self is AnalyticsCitiesCountry.DZ:
            return dz()
        if self is AnalyticsCitiesCountry.AS:
            return as_()
        if self is AnalyticsCitiesCountry.AD:
            return ad()
        if self is AnalyticsCitiesCountry.AO:
            return ao()
        if self is AnalyticsCitiesCountry.AI:
            return ai()
        if self is AnalyticsCitiesCountry.AQ:
            return aq()
        if self is AnalyticsCitiesCountry.AG:
            return ag()
        if self is AnalyticsCitiesCountry.AR:
            return ar()
        if self is AnalyticsCitiesCountry.AM:
            return am()
        if self is AnalyticsCitiesCountry.AW:
            return aw()
        if self is AnalyticsCitiesCountry.AU:
            return au()
        if self is AnalyticsCitiesCountry.AT:
            return at()
        if self is AnalyticsCitiesCountry.AZ:
            return az()
        if self is AnalyticsCitiesCountry.BS:
            return bs()
        if self is AnalyticsCitiesCountry.BH:
            return bh()
        if self is AnalyticsCitiesCountry.BD:
            return bd()
        if self is AnalyticsCitiesCountry.BB:
            return bb()
        if self is AnalyticsCitiesCountry.BY:
            return by()
        if self is AnalyticsCitiesCountry.BE:
            return be()
        if self is AnalyticsCitiesCountry.BZ:
            return bz()
        if self is AnalyticsCitiesCountry.BJ:
            return bj()
        if self is AnalyticsCitiesCountry.BM:
            return bm()
        if self is AnalyticsCitiesCountry.BT:
            return bt()
        if self is AnalyticsCitiesCountry.BO:
            return bo()
        if self is AnalyticsCitiesCountry.BA:
            return ba()
        if self is AnalyticsCitiesCountry.BW:
            return bw()
        if self is AnalyticsCitiesCountry.BV:
            return bv()
        if self is AnalyticsCitiesCountry.BR:
            return br()
        if self is AnalyticsCitiesCountry.IO:
            return io()
        if self is AnalyticsCitiesCountry.BN:
            return bn()
        if self is AnalyticsCitiesCountry.BG:
            return bg()
        if self is AnalyticsCitiesCountry.BF:
            return bf()
        if self is AnalyticsCitiesCountry.BI:
            return bi()
        if self is AnalyticsCitiesCountry.KH:
            return kh()
        if self is AnalyticsCitiesCountry.CM:
            return cm()
        if self is AnalyticsCitiesCountry.CA:
            return ca()
        if self is AnalyticsCitiesCountry.CV:
            return cv()
        if self is AnalyticsCitiesCountry.KY:
            return ky()
        if self is AnalyticsCitiesCountry.CF:
            return cf()
        if self is AnalyticsCitiesCountry.TD:
            return td()
        if self is AnalyticsCitiesCountry.CL:
            return cl()
        if self is AnalyticsCitiesCountry.CN:
            return cn()
        if self is AnalyticsCitiesCountry.CX:
            return cx()
        if self is AnalyticsCitiesCountry.CC:
            return cc()
        if self is AnalyticsCitiesCountry.CO:
            return co()
        if self is AnalyticsCitiesCountry.KM:
            return km()
        if self is AnalyticsCitiesCountry.CG:
            return cg()
        if self is AnalyticsCitiesCountry.CD:
            return cd()
        if self is AnalyticsCitiesCountry.CK:
            return ck()
        if self is AnalyticsCitiesCountry.CR:
            return cr()
        if self is AnalyticsCitiesCountry.CI:
            return ci()
        if self is AnalyticsCitiesCountry.HR:
            return hr()
        if self is AnalyticsCitiesCountry.CU:
            return cu()
        if self is AnalyticsCitiesCountry.CY:
            return cy()
        if self is AnalyticsCitiesCountry.CZ:
            return cz()
        if self is AnalyticsCitiesCountry.DK:
            return dk()
        if self is AnalyticsCitiesCountry.DJ:
            return dj()
        if self is AnalyticsCitiesCountry.DM:
            return dm()
        if self is AnalyticsCitiesCountry.DO:
            return do()
        if self is AnalyticsCitiesCountry.EC:
            return ec()
        if self is AnalyticsCitiesCountry.EG:
            return eg()
        if self is AnalyticsCitiesCountry.SV:
            return sv()
        if self is AnalyticsCitiesCountry.GQ:
            return gq()
        if self is AnalyticsCitiesCountry.ER:
            return er()
        if self is AnalyticsCitiesCountry.EE:
            return ee()
        if self is AnalyticsCitiesCountry.ET:
            return et()
        if self is AnalyticsCitiesCountry.FK:
            return fk()
        if self is AnalyticsCitiesCountry.FO:
            return fo()
        if self is AnalyticsCitiesCountry.FJ:
            return fj()
        if self is AnalyticsCitiesCountry.FI:
            return fi()
        if self is AnalyticsCitiesCountry.FR:
            return fr()
        if self is AnalyticsCitiesCountry.GF:
            return gf()
        if self is AnalyticsCitiesCountry.PF:
            return pf()
        if self is AnalyticsCitiesCountry.TF:
            return tf()
        if self is AnalyticsCitiesCountry.GA:
            return ga()
        if self is AnalyticsCitiesCountry.GM:
            return gm()
        if self is AnalyticsCitiesCountry.GE:
            return ge()
        if self is AnalyticsCitiesCountry.DE:
            return de()
        if self is AnalyticsCitiesCountry.GH:
            return gh()
        if self is AnalyticsCitiesCountry.GI:
            return gi()
        if self is AnalyticsCitiesCountry.GR:
            return gr()
        if self is AnalyticsCitiesCountry.GL:
            return gl()
        if self is AnalyticsCitiesCountry.GD:
            return gd()
        if self is AnalyticsCitiesCountry.GP:
            return gp()
        if self is AnalyticsCitiesCountry.GU:
            return gu()
        if self is AnalyticsCitiesCountry.GT:
            return gt()
        if self is AnalyticsCitiesCountry.GN:
            return gn()
        if self is AnalyticsCitiesCountry.GW:
            return gw()
        if self is AnalyticsCitiesCountry.GY:
            return gy()
        if self is AnalyticsCitiesCountry.HT:
            return ht()
        if self is AnalyticsCitiesCountry.HM:
            return hm()
        if self is AnalyticsCitiesCountry.VA:
            return va()
        if self is AnalyticsCitiesCountry.HN:
            return hn()
        if self is AnalyticsCitiesCountry.HK:
            return hk()
        if self is AnalyticsCitiesCountry.HU:
            return hu()
        if self is AnalyticsCitiesCountry.IS:
            return is_()
        if self is AnalyticsCitiesCountry.IN:
            return in_()
        if self is AnalyticsCitiesCountry.ID:
            return id()
        if self is AnalyticsCitiesCountry.IR:
            return ir()
        if self is AnalyticsCitiesCountry.IQ:
            return iq()
        if self is AnalyticsCitiesCountry.IE:
            return ie()
        if self is AnalyticsCitiesCountry.IL:
            return il()
        if self is AnalyticsCitiesCountry.IT:
            return it()
        if self is AnalyticsCitiesCountry.JM:
            return jm()
        if self is AnalyticsCitiesCountry.JP:
            return jp()
        if self is AnalyticsCitiesCountry.JO:
            return jo()
        if self is AnalyticsCitiesCountry.KZ:
            return kz()
        if self is AnalyticsCitiesCountry.KE:
            return ke()
        if self is AnalyticsCitiesCountry.KI:
            return ki()
        if self is AnalyticsCitiesCountry.KP:
            return kp()
        if self is AnalyticsCitiesCountry.KR:
            return kr()
        if self is AnalyticsCitiesCountry.KW:
            return kw()
        if self is AnalyticsCitiesCountry.KG:
            return kg()
        if self is AnalyticsCitiesCountry.LA:
            return la()
        if self is AnalyticsCitiesCountry.LV:
            return lv()
        if self is AnalyticsCitiesCountry.LB:
            return lb()
        if self is AnalyticsCitiesCountry.LS:
            return ls()
        if self is AnalyticsCitiesCountry.LR:
            return lr()
        if self is AnalyticsCitiesCountry.LY:
            return ly()
        if self is AnalyticsCitiesCountry.LI:
            return li()
        if self is AnalyticsCitiesCountry.LT:
            return lt()
        if self is AnalyticsCitiesCountry.LU:
            return lu()
        if self is AnalyticsCitiesCountry.MO:
            return mo()
        if self is AnalyticsCitiesCountry.MG:
            return mg()
        if self is AnalyticsCitiesCountry.MW:
            return mw()
        if self is AnalyticsCitiesCountry.MY:
            return my()
        if self is AnalyticsCitiesCountry.MV:
            return mv()
        if self is AnalyticsCitiesCountry.ML:
            return ml()
        if self is AnalyticsCitiesCountry.MT:
            return mt()
        if self is AnalyticsCitiesCountry.MH:
            return mh()
        if self is AnalyticsCitiesCountry.MQ:
            return mq()
        if self is AnalyticsCitiesCountry.MR:
            return mr()
        if self is AnalyticsCitiesCountry.MU:
            return mu()
        if self is AnalyticsCitiesCountry.YT:
            return yt()
        if self is AnalyticsCitiesCountry.MX:
            return mx()
        if self is AnalyticsCitiesCountry.FM:
            return fm()
        if self is AnalyticsCitiesCountry.MD:
            return md()
        if self is AnalyticsCitiesCountry.MC:
            return mc()
        if self is AnalyticsCitiesCountry.MN:
            return mn()
        if self is AnalyticsCitiesCountry.MS:
            return ms()
        if self is AnalyticsCitiesCountry.MA:
            return ma()
        if self is AnalyticsCitiesCountry.MZ:
            return mz()
        if self is AnalyticsCitiesCountry.MM:
            return mm()
        if self is AnalyticsCitiesCountry.NA:
            return na()
        if self is AnalyticsCitiesCountry.NR:
            return nr()
        if self is AnalyticsCitiesCountry.NP:
            return np()
        if self is AnalyticsCitiesCountry.NL:
            return nl()
        if self is AnalyticsCitiesCountry.NC:
            return nc()
        if self is AnalyticsCitiesCountry.NZ:
            return nz()
        if self is AnalyticsCitiesCountry.NI:
            return ni()
        if self is AnalyticsCitiesCountry.NE:
            return ne()
        if self is AnalyticsCitiesCountry.NG:
            return ng()
        if self is AnalyticsCitiesCountry.NU:
            return nu()
        if self is AnalyticsCitiesCountry.NF:
            return nf()
        if self is AnalyticsCitiesCountry.MK:
            return mk()
        if self is AnalyticsCitiesCountry.MP:
            return mp()
        if self is AnalyticsCitiesCountry.NO:
            return no()
        if self is AnalyticsCitiesCountry.OM:
            return om()
        if self is AnalyticsCitiesCountry.PK:
            return pk()
        if self is AnalyticsCitiesCountry.PW:
            return pw()
        if self is AnalyticsCitiesCountry.PS:
            return ps()
        if self is AnalyticsCitiesCountry.PA:
            return pa()
        if self is AnalyticsCitiesCountry.PG:
            return pg()
        if self is AnalyticsCitiesCountry.PY:
            return py()
        if self is AnalyticsCitiesCountry.PE:
            return pe()
        if self is AnalyticsCitiesCountry.PH:
            return ph()
        if self is AnalyticsCitiesCountry.PN:
            return pn()
        if self is AnalyticsCitiesCountry.PL:
            return pl()
        if self is AnalyticsCitiesCountry.PT:
            return pt()
        if self is AnalyticsCitiesCountry.PR:
            return pr()
        if self is AnalyticsCitiesCountry.QA:
            return qa()
        if self is AnalyticsCitiesCountry.RE:
            return re()
        if self is AnalyticsCitiesCountry.RO:
            return ro()
        if self is AnalyticsCitiesCountry.RU:
            return ru()
        if self is AnalyticsCitiesCountry.RW:
            return rw()
        if self is AnalyticsCitiesCountry.SH:
            return sh()
        if self is AnalyticsCitiesCountry.KN:
            return kn()
        if self is AnalyticsCitiesCountry.LC:
            return lc()
        if self is AnalyticsCitiesCountry.PM:
            return pm()
        if self is AnalyticsCitiesCountry.VC:
            return vc()
        if self is AnalyticsCitiesCountry.WS:
            return ws()
        if self is AnalyticsCitiesCountry.SM:
            return sm()
        if self is AnalyticsCitiesCountry.ST:
            return st()
        if self is AnalyticsCitiesCountry.SA:
            return sa()
        if self is AnalyticsCitiesCountry.SN:
            return sn()
        if self is AnalyticsCitiesCountry.SC:
            return sc()
        if self is AnalyticsCitiesCountry.SL:
            return sl()
        if self is AnalyticsCitiesCountry.SG:
            return sg()
        if self is AnalyticsCitiesCountry.SK:
            return sk()
        if self is AnalyticsCitiesCountry.SI:
            return si()
        if self is AnalyticsCitiesCountry.SB:
            return sb()
        if self is AnalyticsCitiesCountry.SO:
            return so()
        if self is AnalyticsCitiesCountry.ZA:
            return za()
        if self is AnalyticsCitiesCountry.GS:
            return gs()
        if self is AnalyticsCitiesCountry.ES:
            return es()
        if self is AnalyticsCitiesCountry.LK:
            return lk()
        if self is AnalyticsCitiesCountry.SD:
            return sd()
        if self is AnalyticsCitiesCountry.SR:
            return sr()
        if self is AnalyticsCitiesCountry.SJ:
            return sj()
        if self is AnalyticsCitiesCountry.SZ:
            return sz()
        if self is AnalyticsCitiesCountry.SE:
            return se()
        if self is AnalyticsCitiesCountry.CH:
            return ch()
        if self is AnalyticsCitiesCountry.SY:
            return sy()
        if self is AnalyticsCitiesCountry.TW:
            return tw()
        if self is AnalyticsCitiesCountry.TJ:
            return tj()
        if self is AnalyticsCitiesCountry.TZ:
            return tz()
        if self is AnalyticsCitiesCountry.TH:
            return th()
        if self is AnalyticsCitiesCountry.TL:
            return tl()
        if self is AnalyticsCitiesCountry.TG:
            return tg()
        if self is AnalyticsCitiesCountry.TK:
            return tk()
        if self is AnalyticsCitiesCountry.TO:
            return to()
        if self is AnalyticsCitiesCountry.TT:
            return tt()
        if self is AnalyticsCitiesCountry.TN:
            return tn()
        if self is AnalyticsCitiesCountry.TR:
            return tr()
        if self is AnalyticsCitiesCountry.TM:
            return tm()
        if self is AnalyticsCitiesCountry.TC:
            return tc()
        if self is AnalyticsCitiesCountry.TV:
            return tv()
        if self is AnalyticsCitiesCountry.UG:
            return ug()
        if self is AnalyticsCitiesCountry.UA:
            return ua()
        if self is AnalyticsCitiesCountry.AE:
            return ae()
        if self is AnalyticsCitiesCountry.GB:
            return gb()
        if self is AnalyticsCitiesCountry.US:
            return us()
        if self is AnalyticsCitiesCountry.UM:
            return um()
        if self is AnalyticsCitiesCountry.UY:
            return uy()
        if self is AnalyticsCitiesCountry.UZ:
            return uz()
        if self is AnalyticsCitiesCountry.VU:
            return vu()
        if self is AnalyticsCitiesCountry.VE:
            return ve()
        if self is AnalyticsCitiesCountry.VN:
            return vn()
        if self is AnalyticsCitiesCountry.VG:
            return vg()
        if self is AnalyticsCitiesCountry.VI:
            return vi()
        if self is AnalyticsCitiesCountry.WF:
            return wf()
        if self is AnalyticsCitiesCountry.EH:
            return eh()
        if self is AnalyticsCitiesCountry.YE:
            return ye()
        if self is AnalyticsCitiesCountry.ZM:
            return zm()
        if self is AnalyticsCitiesCountry.ZW:
            return zw()
        if self is AnalyticsCitiesCountry.AX:
            return ax()
        if self is AnalyticsCitiesCountry.BQ:
            return bq()
        if self is AnalyticsCitiesCountry.CW:
            return cw()
        if self is AnalyticsCitiesCountry.GG:
            return gg()
        if self is AnalyticsCitiesCountry.IM:
            return im()
        if self is AnalyticsCitiesCountry.JE:
            return je()
        if self is AnalyticsCitiesCountry.ME:
            return me()
        if self is AnalyticsCitiesCountry.BL:
            return bl()
        if self is AnalyticsCitiesCountry.MF:
            return mf()
        if self is AnalyticsCitiesCountry.RS:
            return rs()
        if self is AnalyticsCitiesCountry.SX:
            return sx()
        if self is AnalyticsCitiesCountry.SS:
            return ss()
        if self is AnalyticsCitiesCountry.XK:
            return xk()
