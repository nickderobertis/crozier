

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NwsForecastOfficeId(enum.StrEnum):
    """
    Three-letter identifier for a NWS office.
    """

    AKQ = "AKQ"
    ALY = "ALY"
    BGM = "BGM"
    BOX = "BOX"
    BTV = "BTV"
    BUF = "BUF"
    CAE = "CAE"
    CAR = "CAR"
    CHS = "CHS"
    CLE = "CLE"
    CTP = "CTP"
    GSP = "GSP"
    GYX = "GYX"
    ILM = "ILM"
    ILN = "ILN"
    LWX = "LWX"
    MHX = "MHX"
    OKX = "OKX"
    PBZ = "PBZ"
    PHI = "PHI"
    RAH = "RAH"
    RLX = "RLX"
    RNK = "RNK"
    ABQ = "ABQ"
    AMA = "AMA"
    BMX = "BMX"
    BRO = "BRO"
    CRP = "CRP"
    EPZ = "EPZ"
    EWX = "EWX"
    FFC = "FFC"
    FWD = "FWD"
    HGX = "HGX"
    HUN = "HUN"
    JAN = "JAN"
    JAX = "JAX"
    KEY = "KEY"
    LCH = "LCH"
    LIX = "LIX"
    LUB = "LUB"
    LZK = "LZK"
    MAF = "MAF"
    MEG = "MEG"
    MFL = "MFL"
    MLB = "MLB"
    MOB = "MOB"
    MRX = "MRX"
    OHX = "OHX"
    OUN = "OUN"
    SHV = "SHV"
    SJT = "SJT"
    SJU = "SJU"
    TAE = "TAE"
    TBW = "TBW"
    TSA = "TSA"
    ABR = "ABR"
    APX = "APX"
    ARX = "ARX"
    BIS = "BIS"
    BOU = "BOU"
    CYS = "CYS"
    DDC = "DDC"
    DLH = "DLH"
    DMX = "DMX"
    DTX = "DTX"
    DVN = "DVN"
    EAX = "EAX"
    FGF = "FGF"
    FSD = "FSD"
    GID = "GID"
    GJT = "GJT"
    GLD = "GLD"
    GRB = "GRB"
    GRR = "GRR"
    ICT = "ICT"
    ILX = "ILX"
    IND = "IND"
    IWX = "IWX"
    JKL = "JKL"
    LBF = "LBF"
    LMK = "LMK"
    LOT = "LOT"
    LSX = "LSX"
    MKX = "MKX"
    MPX = "MPX"
    MQT = "MQT"
    OAX = "OAX"
    PAH = "PAH"
    PUB = "PUB"
    RIW = "RIW"
    SGF = "SGF"
    TOP = "TOP"
    UNR = "UNR"
    BOI = "BOI"
    BYZ = "BYZ"
    EKA = "EKA"
    FGZ = "FGZ"
    GGW = "GGW"
    HNX = "HNX"
    LKN = "LKN"
    LOX = "LOX"
    MFR = "MFR"
    MSO = "MSO"
    MTR = "MTR"
    OTX = "OTX"
    PDT = "PDT"
    PIH = "PIH"
    PQR = "PQR"
    PSR = "PSR"
    REV = "REV"
    SEW = "SEW"
    SGX = "SGX"
    SLC = "SLC"
    STO = "STO"
    TFX = "TFX"
    TWC = "TWC"
    VEF = "VEF"
    AER = "AER"
    AFC = "AFC"
    AFG = "AFG"
    AJK = "AJK"
    ALU = "ALU"
    GUM = "GUM"
    HPA = "HPA"
    HFO = "HFO"
    PPG = "PPG"
    STU = "STU"
    NH1 = "NH1"
    NH2 = "NH2"
    ONA = "ONA"
    ONP = "ONP"

    def visit(
        self,
        akq: typing.Callable[[], T_Result],
        aly: typing.Callable[[], T_Result],
        bgm: typing.Callable[[], T_Result],
        box: typing.Callable[[], T_Result],
        btv: typing.Callable[[], T_Result],
        buf: typing.Callable[[], T_Result],
        cae: typing.Callable[[], T_Result],
        car: typing.Callable[[], T_Result],
        chs: typing.Callable[[], T_Result],
        cle: typing.Callable[[], T_Result],
        ctp: typing.Callable[[], T_Result],
        gsp: typing.Callable[[], T_Result],
        gyx: typing.Callable[[], T_Result],
        ilm: typing.Callable[[], T_Result],
        iln: typing.Callable[[], T_Result],
        lwx: typing.Callable[[], T_Result],
        mhx: typing.Callable[[], T_Result],
        okx: typing.Callable[[], T_Result],
        pbz: typing.Callable[[], T_Result],
        phi: typing.Callable[[], T_Result],
        rah: typing.Callable[[], T_Result],
        rlx: typing.Callable[[], T_Result],
        rnk: typing.Callable[[], T_Result],
        abq: typing.Callable[[], T_Result],
        ama: typing.Callable[[], T_Result],
        bmx: typing.Callable[[], T_Result],
        bro: typing.Callable[[], T_Result],
        crp: typing.Callable[[], T_Result],
        epz: typing.Callable[[], T_Result],
        ewx: typing.Callable[[], T_Result],
        ffc: typing.Callable[[], T_Result],
        fwd: typing.Callable[[], T_Result],
        hgx: typing.Callable[[], T_Result],
        hun: typing.Callable[[], T_Result],
        jan: typing.Callable[[], T_Result],
        jax: typing.Callable[[], T_Result],
        key: typing.Callable[[], T_Result],
        lch: typing.Callable[[], T_Result],
        lix: typing.Callable[[], T_Result],
        lub: typing.Callable[[], T_Result],
        lzk: typing.Callable[[], T_Result],
        maf: typing.Callable[[], T_Result],
        meg: typing.Callable[[], T_Result],
        mfl: typing.Callable[[], T_Result],
        mlb: typing.Callable[[], T_Result],
        mob: typing.Callable[[], T_Result],
        mrx: typing.Callable[[], T_Result],
        ohx: typing.Callable[[], T_Result],
        oun: typing.Callable[[], T_Result],
        shv: typing.Callable[[], T_Result],
        sjt: typing.Callable[[], T_Result],
        sju: typing.Callable[[], T_Result],
        tae: typing.Callable[[], T_Result],
        tbw: typing.Callable[[], T_Result],
        tsa: typing.Callable[[], T_Result],
        abr: typing.Callable[[], T_Result],
        apx: typing.Callable[[], T_Result],
        arx: typing.Callable[[], T_Result],
        bis: typing.Callable[[], T_Result],
        bou: typing.Callable[[], T_Result],
        cys: typing.Callable[[], T_Result],
        ddc: typing.Callable[[], T_Result],
        dlh: typing.Callable[[], T_Result],
        dmx: typing.Callable[[], T_Result],
        dtx: typing.Callable[[], T_Result],
        dvn: typing.Callable[[], T_Result],
        eax: typing.Callable[[], T_Result],
        fgf: typing.Callable[[], T_Result],
        fsd: typing.Callable[[], T_Result],
        gid: typing.Callable[[], T_Result],
        gjt: typing.Callable[[], T_Result],
        gld: typing.Callable[[], T_Result],
        grb: typing.Callable[[], T_Result],
        grr: typing.Callable[[], T_Result],
        ict: typing.Callable[[], T_Result],
        ilx: typing.Callable[[], T_Result],
        ind: typing.Callable[[], T_Result],
        iwx: typing.Callable[[], T_Result],
        jkl: typing.Callable[[], T_Result],
        lbf: typing.Callable[[], T_Result],
        lmk: typing.Callable[[], T_Result],
        lot: typing.Callable[[], T_Result],
        lsx: typing.Callable[[], T_Result],
        mkx: typing.Callable[[], T_Result],
        mpx: typing.Callable[[], T_Result],
        mqt: typing.Callable[[], T_Result],
        oax: typing.Callable[[], T_Result],
        pah: typing.Callable[[], T_Result],
        pub: typing.Callable[[], T_Result],
        riw: typing.Callable[[], T_Result],
        sgf: typing.Callable[[], T_Result],
        top: typing.Callable[[], T_Result],
        unr: typing.Callable[[], T_Result],
        boi: typing.Callable[[], T_Result],
        byz: typing.Callable[[], T_Result],
        eka: typing.Callable[[], T_Result],
        fgz: typing.Callable[[], T_Result],
        ggw: typing.Callable[[], T_Result],
        hnx: typing.Callable[[], T_Result],
        lkn: typing.Callable[[], T_Result],
        lox: typing.Callable[[], T_Result],
        mfr: typing.Callable[[], T_Result],
        mso: typing.Callable[[], T_Result],
        mtr: typing.Callable[[], T_Result],
        otx: typing.Callable[[], T_Result],
        pdt: typing.Callable[[], T_Result],
        pih: typing.Callable[[], T_Result],
        pqr: typing.Callable[[], T_Result],
        psr: typing.Callable[[], T_Result],
        rev: typing.Callable[[], T_Result],
        sew: typing.Callable[[], T_Result],
        sgx: typing.Callable[[], T_Result],
        slc: typing.Callable[[], T_Result],
        sto: typing.Callable[[], T_Result],
        tfx: typing.Callable[[], T_Result],
        twc: typing.Callable[[], T_Result],
        vef: typing.Callable[[], T_Result],
        aer: typing.Callable[[], T_Result],
        afc: typing.Callable[[], T_Result],
        afg: typing.Callable[[], T_Result],
        ajk: typing.Callable[[], T_Result],
        alu: typing.Callable[[], T_Result],
        gum: typing.Callable[[], T_Result],
        hpa: typing.Callable[[], T_Result],
        hfo: typing.Callable[[], T_Result],
        ppg: typing.Callable[[], T_Result],
        stu: typing.Callable[[], T_Result],
        nh1: typing.Callable[[], T_Result],
        nh2: typing.Callable[[], T_Result],
        ona: typing.Callable[[], T_Result],
        onp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NwsForecastOfficeId.AKQ:
            return akq()
        if self is NwsForecastOfficeId.ALY:
            return aly()
        if self is NwsForecastOfficeId.BGM:
            return bgm()
        if self is NwsForecastOfficeId.BOX:
            return box()
        if self is NwsForecastOfficeId.BTV:
            return btv()
        if self is NwsForecastOfficeId.BUF:
            return buf()
        if self is NwsForecastOfficeId.CAE:
            return cae()
        if self is NwsForecastOfficeId.CAR:
            return car()
        if self is NwsForecastOfficeId.CHS:
            return chs()
        if self is NwsForecastOfficeId.CLE:
            return cle()
        if self is NwsForecastOfficeId.CTP:
            return ctp()
        if self is NwsForecastOfficeId.GSP:
            return gsp()
        if self is NwsForecastOfficeId.GYX:
            return gyx()
        if self is NwsForecastOfficeId.ILM:
            return ilm()
        if self is NwsForecastOfficeId.ILN:
            return iln()
        if self is NwsForecastOfficeId.LWX:
            return lwx()
        if self is NwsForecastOfficeId.MHX:
            return mhx()
        if self is NwsForecastOfficeId.OKX:
            return okx()
        if self is NwsForecastOfficeId.PBZ:
            return pbz()
        if self is NwsForecastOfficeId.PHI:
            return phi()
        if self is NwsForecastOfficeId.RAH:
            return rah()
        if self is NwsForecastOfficeId.RLX:
            return rlx()
        if self is NwsForecastOfficeId.RNK:
            return rnk()
        if self is NwsForecastOfficeId.ABQ:
            return abq()
        if self is NwsForecastOfficeId.AMA:
            return ama()
        if self is NwsForecastOfficeId.BMX:
            return bmx()
        if self is NwsForecastOfficeId.BRO:
            return bro()
        if self is NwsForecastOfficeId.CRP:
            return crp()
        if self is NwsForecastOfficeId.EPZ:
            return epz()
        if self is NwsForecastOfficeId.EWX:
            return ewx()
        if self is NwsForecastOfficeId.FFC:
            return ffc()
        if self is NwsForecastOfficeId.FWD:
            return fwd()
        if self is NwsForecastOfficeId.HGX:
            return hgx()
        if self is NwsForecastOfficeId.HUN:
            return hun()
        if self is NwsForecastOfficeId.JAN:
            return jan()
        if self is NwsForecastOfficeId.JAX:
            return jax()
        if self is NwsForecastOfficeId.KEY:
            return key()
        if self is NwsForecastOfficeId.LCH:
            return lch()
        if self is NwsForecastOfficeId.LIX:
            return lix()
        if self is NwsForecastOfficeId.LUB:
            return lub()
        if self is NwsForecastOfficeId.LZK:
            return lzk()
        if self is NwsForecastOfficeId.MAF:
            return maf()
        if self is NwsForecastOfficeId.MEG:
            return meg()
        if self is NwsForecastOfficeId.MFL:
            return mfl()
        if self is NwsForecastOfficeId.MLB:
            return mlb()
        if self is NwsForecastOfficeId.MOB:
            return mob()
        if self is NwsForecastOfficeId.MRX:
            return mrx()
        if self is NwsForecastOfficeId.OHX:
            return ohx()
        if self is NwsForecastOfficeId.OUN:
            return oun()
        if self is NwsForecastOfficeId.SHV:
            return shv()
        if self is NwsForecastOfficeId.SJT:
            return sjt()
        if self is NwsForecastOfficeId.SJU:
            return sju()
        if self is NwsForecastOfficeId.TAE:
            return tae()
        if self is NwsForecastOfficeId.TBW:
            return tbw()
        if self is NwsForecastOfficeId.TSA:
            return tsa()
        if self is NwsForecastOfficeId.ABR:
            return abr()
        if self is NwsForecastOfficeId.APX:
            return apx()
        if self is NwsForecastOfficeId.ARX:
            return arx()
        if self is NwsForecastOfficeId.BIS:
            return bis()
        if self is NwsForecastOfficeId.BOU:
            return bou()
        if self is NwsForecastOfficeId.CYS:
            return cys()
        if self is NwsForecastOfficeId.DDC:
            return ddc()
        if self is NwsForecastOfficeId.DLH:
            return dlh()
        if self is NwsForecastOfficeId.DMX:
            return dmx()
        if self is NwsForecastOfficeId.DTX:
            return dtx()
        if self is NwsForecastOfficeId.DVN:
            return dvn()
        if self is NwsForecastOfficeId.EAX:
            return eax()
        if self is NwsForecastOfficeId.FGF:
            return fgf()
        if self is NwsForecastOfficeId.FSD:
            return fsd()
        if self is NwsForecastOfficeId.GID:
            return gid()
        if self is NwsForecastOfficeId.GJT:
            return gjt()
        if self is NwsForecastOfficeId.GLD:
            return gld()
        if self is NwsForecastOfficeId.GRB:
            return grb()
        if self is NwsForecastOfficeId.GRR:
            return grr()
        if self is NwsForecastOfficeId.ICT:
            return ict()
        if self is NwsForecastOfficeId.ILX:
            return ilx()
        if self is NwsForecastOfficeId.IND:
            return ind()
        if self is NwsForecastOfficeId.IWX:
            return iwx()
        if self is NwsForecastOfficeId.JKL:
            return jkl()
        if self is NwsForecastOfficeId.LBF:
            return lbf()
        if self is NwsForecastOfficeId.LMK:
            return lmk()
        if self is NwsForecastOfficeId.LOT:
            return lot()
        if self is NwsForecastOfficeId.LSX:
            return lsx()
        if self is NwsForecastOfficeId.MKX:
            return mkx()
        if self is NwsForecastOfficeId.MPX:
            return mpx()
        if self is NwsForecastOfficeId.MQT:
            return mqt()
        if self is NwsForecastOfficeId.OAX:
            return oax()
        if self is NwsForecastOfficeId.PAH:
            return pah()
        if self is NwsForecastOfficeId.PUB:
            return pub()
        if self is NwsForecastOfficeId.RIW:
            return riw()
        if self is NwsForecastOfficeId.SGF:
            return sgf()
        if self is NwsForecastOfficeId.TOP:
            return top()
        if self is NwsForecastOfficeId.UNR:
            return unr()
        if self is NwsForecastOfficeId.BOI:
            return boi()
        if self is NwsForecastOfficeId.BYZ:
            return byz()
        if self is NwsForecastOfficeId.EKA:
            return eka()
        if self is NwsForecastOfficeId.FGZ:
            return fgz()
        if self is NwsForecastOfficeId.GGW:
            return ggw()
        if self is NwsForecastOfficeId.HNX:
            return hnx()
        if self is NwsForecastOfficeId.LKN:
            return lkn()
        if self is NwsForecastOfficeId.LOX:
            return lox()
        if self is NwsForecastOfficeId.MFR:
            return mfr()
        if self is NwsForecastOfficeId.MSO:
            return mso()
        if self is NwsForecastOfficeId.MTR:
            return mtr()
        if self is NwsForecastOfficeId.OTX:
            return otx()
        if self is NwsForecastOfficeId.PDT:
            return pdt()
        if self is NwsForecastOfficeId.PIH:
            return pih()
        if self is NwsForecastOfficeId.PQR:
            return pqr()
        if self is NwsForecastOfficeId.PSR:
            return psr()
        if self is NwsForecastOfficeId.REV:
            return rev()
        if self is NwsForecastOfficeId.SEW:
            return sew()
        if self is NwsForecastOfficeId.SGX:
            return sgx()
        if self is NwsForecastOfficeId.SLC:
            return slc()
        if self is NwsForecastOfficeId.STO:
            return sto()
        if self is NwsForecastOfficeId.TFX:
            return tfx()
        if self is NwsForecastOfficeId.TWC:
            return twc()
        if self is NwsForecastOfficeId.VEF:
            return vef()
        if self is NwsForecastOfficeId.AER:
            return aer()
        if self is NwsForecastOfficeId.AFC:
            return afc()
        if self is NwsForecastOfficeId.AFG:
            return afg()
        if self is NwsForecastOfficeId.AJK:
            return ajk()
        if self is NwsForecastOfficeId.ALU:
            return alu()
        if self is NwsForecastOfficeId.GUM:
            return gum()
        if self is NwsForecastOfficeId.HPA:
            return hpa()
        if self is NwsForecastOfficeId.HFO:
            return hfo()
        if self is NwsForecastOfficeId.PPG:
            return ppg()
        if self is NwsForecastOfficeId.STU:
            return stu()
        if self is NwsForecastOfficeId.NH1:
            return nh1()
        if self is NwsForecastOfficeId.NH2:
            return nh2()
        if self is NwsForecastOfficeId.ONA:
            return ona()
        if self is NwsForecastOfficeId.ONP:
            return onp()
