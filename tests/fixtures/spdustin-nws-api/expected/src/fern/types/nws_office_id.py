

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NwsOfficeId(enum.StrEnum):
    ARH = "ARH"
    CRH = "CRH"
    ERH = "ERH"
    PRH = "PRH"
    SRH = "SRH"
    WRH = "WRH"
    NWS = "NWS"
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
        arh: typing.Callable[[], T_Result],
        crh: typing.Callable[[], T_Result],
        erh: typing.Callable[[], T_Result],
        prh: typing.Callable[[], T_Result],
        srh: typing.Callable[[], T_Result],
        wrh: typing.Callable[[], T_Result],
        nws: typing.Callable[[], T_Result],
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
        if self is NwsOfficeId.ARH:
            return arh()
        if self is NwsOfficeId.CRH:
            return crh()
        if self is NwsOfficeId.ERH:
            return erh()
        if self is NwsOfficeId.PRH:
            return prh()
        if self is NwsOfficeId.SRH:
            return srh()
        if self is NwsOfficeId.WRH:
            return wrh()
        if self is NwsOfficeId.NWS:
            return nws()
        if self is NwsOfficeId.AKQ:
            return akq()
        if self is NwsOfficeId.ALY:
            return aly()
        if self is NwsOfficeId.BGM:
            return bgm()
        if self is NwsOfficeId.BOX:
            return box()
        if self is NwsOfficeId.BTV:
            return btv()
        if self is NwsOfficeId.BUF:
            return buf()
        if self is NwsOfficeId.CAE:
            return cae()
        if self is NwsOfficeId.CAR:
            return car()
        if self is NwsOfficeId.CHS:
            return chs()
        if self is NwsOfficeId.CLE:
            return cle()
        if self is NwsOfficeId.CTP:
            return ctp()
        if self is NwsOfficeId.GSP:
            return gsp()
        if self is NwsOfficeId.GYX:
            return gyx()
        if self is NwsOfficeId.ILM:
            return ilm()
        if self is NwsOfficeId.ILN:
            return iln()
        if self is NwsOfficeId.LWX:
            return lwx()
        if self is NwsOfficeId.MHX:
            return mhx()
        if self is NwsOfficeId.OKX:
            return okx()
        if self is NwsOfficeId.PBZ:
            return pbz()
        if self is NwsOfficeId.PHI:
            return phi()
        if self is NwsOfficeId.RAH:
            return rah()
        if self is NwsOfficeId.RLX:
            return rlx()
        if self is NwsOfficeId.RNK:
            return rnk()
        if self is NwsOfficeId.ABQ:
            return abq()
        if self is NwsOfficeId.AMA:
            return ama()
        if self is NwsOfficeId.BMX:
            return bmx()
        if self is NwsOfficeId.BRO:
            return bro()
        if self is NwsOfficeId.CRP:
            return crp()
        if self is NwsOfficeId.EPZ:
            return epz()
        if self is NwsOfficeId.EWX:
            return ewx()
        if self is NwsOfficeId.FFC:
            return ffc()
        if self is NwsOfficeId.FWD:
            return fwd()
        if self is NwsOfficeId.HGX:
            return hgx()
        if self is NwsOfficeId.HUN:
            return hun()
        if self is NwsOfficeId.JAN:
            return jan()
        if self is NwsOfficeId.JAX:
            return jax()
        if self is NwsOfficeId.KEY:
            return key()
        if self is NwsOfficeId.LCH:
            return lch()
        if self is NwsOfficeId.LIX:
            return lix()
        if self is NwsOfficeId.LUB:
            return lub()
        if self is NwsOfficeId.LZK:
            return lzk()
        if self is NwsOfficeId.MAF:
            return maf()
        if self is NwsOfficeId.MEG:
            return meg()
        if self is NwsOfficeId.MFL:
            return mfl()
        if self is NwsOfficeId.MLB:
            return mlb()
        if self is NwsOfficeId.MOB:
            return mob()
        if self is NwsOfficeId.MRX:
            return mrx()
        if self is NwsOfficeId.OHX:
            return ohx()
        if self is NwsOfficeId.OUN:
            return oun()
        if self is NwsOfficeId.SHV:
            return shv()
        if self is NwsOfficeId.SJT:
            return sjt()
        if self is NwsOfficeId.SJU:
            return sju()
        if self is NwsOfficeId.TAE:
            return tae()
        if self is NwsOfficeId.TBW:
            return tbw()
        if self is NwsOfficeId.TSA:
            return tsa()
        if self is NwsOfficeId.ABR:
            return abr()
        if self is NwsOfficeId.APX:
            return apx()
        if self is NwsOfficeId.ARX:
            return arx()
        if self is NwsOfficeId.BIS:
            return bis()
        if self is NwsOfficeId.BOU:
            return bou()
        if self is NwsOfficeId.CYS:
            return cys()
        if self is NwsOfficeId.DDC:
            return ddc()
        if self is NwsOfficeId.DLH:
            return dlh()
        if self is NwsOfficeId.DMX:
            return dmx()
        if self is NwsOfficeId.DTX:
            return dtx()
        if self is NwsOfficeId.DVN:
            return dvn()
        if self is NwsOfficeId.EAX:
            return eax()
        if self is NwsOfficeId.FGF:
            return fgf()
        if self is NwsOfficeId.FSD:
            return fsd()
        if self is NwsOfficeId.GID:
            return gid()
        if self is NwsOfficeId.GJT:
            return gjt()
        if self is NwsOfficeId.GLD:
            return gld()
        if self is NwsOfficeId.GRB:
            return grb()
        if self is NwsOfficeId.GRR:
            return grr()
        if self is NwsOfficeId.ICT:
            return ict()
        if self is NwsOfficeId.ILX:
            return ilx()
        if self is NwsOfficeId.IND:
            return ind()
        if self is NwsOfficeId.IWX:
            return iwx()
        if self is NwsOfficeId.JKL:
            return jkl()
        if self is NwsOfficeId.LBF:
            return lbf()
        if self is NwsOfficeId.LMK:
            return lmk()
        if self is NwsOfficeId.LOT:
            return lot()
        if self is NwsOfficeId.LSX:
            return lsx()
        if self is NwsOfficeId.MKX:
            return mkx()
        if self is NwsOfficeId.MPX:
            return mpx()
        if self is NwsOfficeId.MQT:
            return mqt()
        if self is NwsOfficeId.OAX:
            return oax()
        if self is NwsOfficeId.PAH:
            return pah()
        if self is NwsOfficeId.PUB:
            return pub()
        if self is NwsOfficeId.RIW:
            return riw()
        if self is NwsOfficeId.SGF:
            return sgf()
        if self is NwsOfficeId.TOP:
            return top()
        if self is NwsOfficeId.UNR:
            return unr()
        if self is NwsOfficeId.BOI:
            return boi()
        if self is NwsOfficeId.BYZ:
            return byz()
        if self is NwsOfficeId.EKA:
            return eka()
        if self is NwsOfficeId.FGZ:
            return fgz()
        if self is NwsOfficeId.GGW:
            return ggw()
        if self is NwsOfficeId.HNX:
            return hnx()
        if self is NwsOfficeId.LKN:
            return lkn()
        if self is NwsOfficeId.LOX:
            return lox()
        if self is NwsOfficeId.MFR:
            return mfr()
        if self is NwsOfficeId.MSO:
            return mso()
        if self is NwsOfficeId.MTR:
            return mtr()
        if self is NwsOfficeId.OTX:
            return otx()
        if self is NwsOfficeId.PDT:
            return pdt()
        if self is NwsOfficeId.PIH:
            return pih()
        if self is NwsOfficeId.PQR:
            return pqr()
        if self is NwsOfficeId.PSR:
            return psr()
        if self is NwsOfficeId.REV:
            return rev()
        if self is NwsOfficeId.SEW:
            return sew()
        if self is NwsOfficeId.SGX:
            return sgx()
        if self is NwsOfficeId.SLC:
            return slc()
        if self is NwsOfficeId.STO:
            return sto()
        if self is NwsOfficeId.TFX:
            return tfx()
        if self is NwsOfficeId.TWC:
            return twc()
        if self is NwsOfficeId.VEF:
            return vef()
        if self is NwsOfficeId.AER:
            return aer()
        if self is NwsOfficeId.AFC:
            return afc()
        if self is NwsOfficeId.AFG:
            return afg()
        if self is NwsOfficeId.AJK:
            return ajk()
        if self is NwsOfficeId.ALU:
            return alu()
        if self is NwsOfficeId.GUM:
            return gum()
        if self is NwsOfficeId.HPA:
            return hpa()
        if self is NwsOfficeId.HFO:
            return hfo()
        if self is NwsOfficeId.PPG:
            return ppg()
        if self is NwsOfficeId.STU:
            return stu()
        if self is NwsOfficeId.NH1:
            return nh1()
        if self is NwsOfficeId.NH2:
            return nh2()
        if self is NwsOfficeId.ONA:
            return ona()
        if self is NwsOfficeId.ONP:
            return onp()
