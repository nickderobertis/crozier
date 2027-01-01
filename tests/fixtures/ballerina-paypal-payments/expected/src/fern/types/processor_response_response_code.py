

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProcessorResponseResponseCode(enum.StrEnum):
    """
    Processor response code for the non-PayPal payment processor errors.
    """

    ZERO = "0000"
    ZERO_N7 = "00N7"
    ONE_HUNDRED = "0100"
    THREE_HUNDRED_NINETY = "0390"
    FIVE_HUNDRED = "0500"
    FIVE_HUNDRED_EIGHTY = "0580"
    EIGHT_HUNDRED = "0800"
    EIGHT_HUNDRED_EIGHTY = "0880"
    EIGHT_HUNDRED_NINETY = "0890"
    NINE_HUNDRED_SIXTY = "0960"
    ZERO_R00 = "0R00"
    ONE_THOUSAND = "1000"
    TEN_BR = "10BR"
    ONE_THOUSAND_THREE_HUNDRED = "1300"
    ONE_THOUSAND_THREE_HUNDRED_TEN = "1310"
    ONE_THOUSAND_THREE_HUNDRED_TWELVE = "1312"
    ONE_THOUSAND_THREE_HUNDRED_SEVENTEEN = "1317"
    ONE_THOUSAND_THREE_HUNDRED_TWENTY = "1320"
    ONE_THOUSAND_THREE_HUNDRED_THIRTY = "1330"
    ONE_THOUSAND_THREE_HUNDRED_THIRTY_FIVE = "1335"
    ONE_THOUSAND_THREE_HUNDRED_FORTY = "1340"
    ONE_THOUSAND_THREE_HUNDRED_FIFTY = "1350"
    ONE_THOUSAND_THREE_HUNDRED_FIFTY_TWO = "1352"
    ONE_THOUSAND_THREE_HUNDRED_SIXTY = "1360"
    ONE_THOUSAND_THREE_HUNDRED_SEVENTY = "1370"
    ONE_THOUSAND_THREE_HUNDRED_EIGHTY = "1380"
    ONE_THOUSAND_THREE_HUNDRED_EIGHTY_TWO = "1382"
    ONE_THOUSAND_THREE_HUNDRED_EIGHTY_FOUR = "1384"
    ONE_THOUSAND_THREE_HUNDRED_NINETY = "1390"
    ONE_THOUSAND_THREE_HUNDRED_NINETY_THREE = "1393"
    FIVE_THOUSAND_ONE_HUNDRED = "5100"
    FIVE_THOUSAND_ONE_HUNDRED_TEN = "5110"
    FIVE_THOUSAND_ONE_HUNDRED_TWENTY = "5120"
    FIVE_THOUSAND_ONE_HUNDRED_THIRTY = "5130"
    FIVE_THOUSAND_ONE_HUNDRED_THIRTY_FIVE = "5135"
    FIVE_THOUSAND_ONE_HUNDRED_FORTY = "5140"
    FIVE_THOUSAND_ONE_HUNDRED_FIFTY = "5150"
    FIVE_THOUSAND_ONE_HUNDRED_SIXTY = "5160"
    FIVE_THOUSAND_ONE_HUNDRED_SEVENTY = "5170"
    FIVE_THOUSAND_ONE_HUNDRED_EIGHTY = "5180"
    FIVE_THOUSAND_ONE_HUNDRED_NINETY = "5190"
    FIVE_THOUSAND_TWO_HUNDRED = "5200"
    FIVE_THOUSAND_TWO_HUNDRED_TEN = "5210"
    FIVE_THOUSAND_FOUR_HUNDRED = "5400"
    FIVE_THOUSAND_FIVE_HUNDRED = "5500"
    FIVE_THOUSAND_SIX_HUNDRED_FIFTY = "5650"
    FIVE_THOUSAND_SEVEN_HUNDRED = "5700"
    FIVE_THOUSAND_SEVEN_HUNDRED_TEN = "5710"
    FIVE_THOUSAND_EIGHT_HUNDRED = "5800"
    FIVE_THOUSAND_NINE_HUNDRED = "5900"
    FIVE_THOUSAND_NINE_HUNDRED_TEN = "5910"
    FIVE_THOUSAND_NINE_HUNDRED_TWENTY = "5920"
    FIVE_THOUSAND_NINE_HUNDRED_THIRTY = "5930"
    FIVE_THOUSAND_NINE_HUNDRED_FIFTY = "5950"
    SIX_THOUSAND_THREE_HUNDRED = "6300"
    SEVEN_THOUSAND_SIX_HUNDRED = "7600"
    SEVEN_THOUSAND_SEVEN_HUNDRED = "7700"
    SEVEN_THOUSAND_SEVEN_HUNDRED_TEN = "7710"
    SEVEN_THOUSAND_EIGHT_HUNDRED = "7800"
    SEVEN_THOUSAND_NINE_HUNDRED = "7900"
    EIGHT_THOUSAND = "8000"
    EIGHT_THOUSAND_TEN = "8010"
    EIGHT_THOUSAND_TWENTY = "8020"
    EIGHT_THOUSAND_THIRTY = "8030"
    EIGHT_THOUSAND_ONE_HUNDRED = "8100"
    EIGHT_THOUSAND_ONE_HUNDRED_TEN = "8110"
    EIGHT_THOUSAND_TWO_HUNDRED_TWENTY = "8220"
    NINE_THOUSAND_ONE_HUNDRED = "9100"
    NINE_THOUSAND_FIVE_HUNDRED = "9500"
    NINE_THOUSAND_FIVE_HUNDRED_TEN = "9510"
    NINE_THOUSAND_FIVE_HUNDRED_TWENTY = "9520"
    NINE_THOUSAND_FIVE_HUNDRED_THIRTY = "9530"
    NINE_THOUSAND_FIVE_HUNDRED_FORTY = "9540"
    NINE_THOUSAND_SIX_HUNDRED = "9600"
    PCNR = "PCNR"
    PCVV = "PCVV"
    PP06 = "PP06"
    PPRN = "PPRN"
    PPAD = "PPAD"
    PPAB = "PPAB"
    PPAE = "PPAE"
    PPAG = "PPAG"
    PPAI = "PPAI"
    PPAR = "PPAR"
    PPAU = "PPAU"
    PPAV = "PPAV"
    PPAX = "PPAX"
    PPBG = "PPBG"
    PPC2 = "PPC2"
    PPCE = "PPCE"
    PPCO = "PPCO"
    PPCR = "PPCR"
    PPCT = "PPCT"
    PPCU = "PPCU"
    PPD3 = "PPD3"
    PPDC = "PPDC"
    PPDI = "PPDI"
    PPDV = "PPDV"
    PPDT = "PPDT"
    PPEF = "PPEF"
    PPEL = "PPEL"
    PPER = "PPER"
    PPEX = "PPEX"
    PPFE = "PPFE"
    PPFI = "PPFI"
    PPFR = "PPFR"
    PPFV = "PPFV"
    PPGR = "PPGR"
    PPH1 = "PPH1"
    PPIF = "PPIF"
    PPII = "PPII"
    PPIM = "PPIM"
    PPIT = "PPIT"
    PPLR = "PPLR"
    PPLS = "PPLS"
    PPMB = "PPMB"
    PPMC = "PPMC"
    PPMD = "PPMD"
    PPNC = "PPNC"
    PPNL = "PPNL"
    PPNM = "PPNM"
    PPNT = "PPNT"
    PPPH = "PPPH"
    PPPI = "PPPI"
    PPPM = "PPPM"
    PPQC = "PPQC"
    PPRE = "PPRE"
    PPRF = "PPRF"
    PPRR = "PPRR"
    PPS0 = "PPS0"
    PPS1 = "PPS1"
    PPS2 = "PPS2"
    PPS3 = "PPS3"
    PPS4 = "PPS4"
    PPS5 = "PPS5"
    PPS6 = "PPS6"
    PPSC = "PPSC"
    PPSD = "PPSD"
    PPSE = "PPSE"
    PPTE = "PPTE"
    PPTF = "PPTF"
    PPTI = "PPTI"
    PPTR = "PPTR"
    PPTT = "PPTT"
    PPTV = "PPTV"
    PPUA = "PPUA"
    PPUC = "PPUC"
    PPUE = "PPUE"
    PPUI = "PPUI"
    PPUP = "PPUP"
    PPUR = "PPUR"
    PPVC = "PPVC"
    PPVE = "PPVE"
    PPVT = "PPVT"

    def visit(
        self,
        zero: typing.Callable[[], T_Result],
        zero_n7: typing.Callable[[], T_Result],
        one_hundred: typing.Callable[[], T_Result],
        three_hundred_ninety: typing.Callable[[], T_Result],
        five_hundred: typing.Callable[[], T_Result],
        five_hundred_eighty: typing.Callable[[], T_Result],
        eight_hundred: typing.Callable[[], T_Result],
        eight_hundred_eighty: typing.Callable[[], T_Result],
        eight_hundred_ninety: typing.Callable[[], T_Result],
        nine_hundred_sixty: typing.Callable[[], T_Result],
        zero_r00: typing.Callable[[], T_Result],
        one_thousand: typing.Callable[[], T_Result],
        ten_br: typing.Callable[[], T_Result],
        one_thousand_three_hundred: typing.Callable[[], T_Result],
        one_thousand_three_hundred_ten: typing.Callable[[], T_Result],
        one_thousand_three_hundred_twelve: typing.Callable[[], T_Result],
        one_thousand_three_hundred_seventeen: typing.Callable[[], T_Result],
        one_thousand_three_hundred_twenty: typing.Callable[[], T_Result],
        one_thousand_three_hundred_thirty: typing.Callable[[], T_Result],
        one_thousand_three_hundred_thirty_five: typing.Callable[[], T_Result],
        one_thousand_three_hundred_forty: typing.Callable[[], T_Result],
        one_thousand_three_hundred_fifty: typing.Callable[[], T_Result],
        one_thousand_three_hundred_fifty_two: typing.Callable[[], T_Result],
        one_thousand_three_hundred_sixty: typing.Callable[[], T_Result],
        one_thousand_three_hundred_seventy: typing.Callable[[], T_Result],
        one_thousand_three_hundred_eighty: typing.Callable[[], T_Result],
        one_thousand_three_hundred_eighty_two: typing.Callable[[], T_Result],
        one_thousand_three_hundred_eighty_four: typing.Callable[[], T_Result],
        one_thousand_three_hundred_ninety: typing.Callable[[], T_Result],
        one_thousand_three_hundred_ninety_three: typing.Callable[[], T_Result],
        five_thousand_one_hundred: typing.Callable[[], T_Result],
        five_thousand_one_hundred_ten: typing.Callable[[], T_Result],
        five_thousand_one_hundred_twenty: typing.Callable[[], T_Result],
        five_thousand_one_hundred_thirty: typing.Callable[[], T_Result],
        five_thousand_one_hundred_thirty_five: typing.Callable[[], T_Result],
        five_thousand_one_hundred_forty: typing.Callable[[], T_Result],
        five_thousand_one_hundred_fifty: typing.Callable[[], T_Result],
        five_thousand_one_hundred_sixty: typing.Callable[[], T_Result],
        five_thousand_one_hundred_seventy: typing.Callable[[], T_Result],
        five_thousand_one_hundred_eighty: typing.Callable[[], T_Result],
        five_thousand_one_hundred_ninety: typing.Callable[[], T_Result],
        five_thousand_two_hundred: typing.Callable[[], T_Result],
        five_thousand_two_hundred_ten: typing.Callable[[], T_Result],
        five_thousand_four_hundred: typing.Callable[[], T_Result],
        five_thousand_five_hundred: typing.Callable[[], T_Result],
        five_thousand_six_hundred_fifty: typing.Callable[[], T_Result],
        five_thousand_seven_hundred: typing.Callable[[], T_Result],
        five_thousand_seven_hundred_ten: typing.Callable[[], T_Result],
        five_thousand_eight_hundred: typing.Callable[[], T_Result],
        five_thousand_nine_hundred: typing.Callable[[], T_Result],
        five_thousand_nine_hundred_ten: typing.Callable[[], T_Result],
        five_thousand_nine_hundred_twenty: typing.Callable[[], T_Result],
        five_thousand_nine_hundred_thirty: typing.Callable[[], T_Result],
        five_thousand_nine_hundred_fifty: typing.Callable[[], T_Result],
        six_thousand_three_hundred: typing.Callable[[], T_Result],
        seven_thousand_six_hundred: typing.Callable[[], T_Result],
        seven_thousand_seven_hundred: typing.Callable[[], T_Result],
        seven_thousand_seven_hundred_ten: typing.Callable[[], T_Result],
        seven_thousand_eight_hundred: typing.Callable[[], T_Result],
        seven_thousand_nine_hundred: typing.Callable[[], T_Result],
        eight_thousand: typing.Callable[[], T_Result],
        eight_thousand_ten: typing.Callable[[], T_Result],
        eight_thousand_twenty: typing.Callable[[], T_Result],
        eight_thousand_thirty: typing.Callable[[], T_Result],
        eight_thousand_one_hundred: typing.Callable[[], T_Result],
        eight_thousand_one_hundred_ten: typing.Callable[[], T_Result],
        eight_thousand_two_hundred_twenty: typing.Callable[[], T_Result],
        nine_thousand_one_hundred: typing.Callable[[], T_Result],
        nine_thousand_five_hundred: typing.Callable[[], T_Result],
        nine_thousand_five_hundred_ten: typing.Callable[[], T_Result],
        nine_thousand_five_hundred_twenty: typing.Callable[[], T_Result],
        nine_thousand_five_hundred_thirty: typing.Callable[[], T_Result],
        nine_thousand_five_hundred_forty: typing.Callable[[], T_Result],
        nine_thousand_six_hundred: typing.Callable[[], T_Result],
        pcnr: typing.Callable[[], T_Result],
        pcvv: typing.Callable[[], T_Result],
        pp06: typing.Callable[[], T_Result],
        pprn: typing.Callable[[], T_Result],
        ppad: typing.Callable[[], T_Result],
        ppab: typing.Callable[[], T_Result],
        ppae: typing.Callable[[], T_Result],
        ppag: typing.Callable[[], T_Result],
        ppai: typing.Callable[[], T_Result],
        ppar: typing.Callable[[], T_Result],
        ppau: typing.Callable[[], T_Result],
        ppav: typing.Callable[[], T_Result],
        ppax: typing.Callable[[], T_Result],
        ppbg: typing.Callable[[], T_Result],
        ppc2: typing.Callable[[], T_Result],
        ppce: typing.Callable[[], T_Result],
        ppco: typing.Callable[[], T_Result],
        ppcr: typing.Callable[[], T_Result],
        ppct: typing.Callable[[], T_Result],
        ppcu: typing.Callable[[], T_Result],
        ppd3: typing.Callable[[], T_Result],
        ppdc: typing.Callable[[], T_Result],
        ppdi: typing.Callable[[], T_Result],
        ppdv: typing.Callable[[], T_Result],
        ppdt: typing.Callable[[], T_Result],
        ppef: typing.Callable[[], T_Result],
        ppel: typing.Callable[[], T_Result],
        pper: typing.Callable[[], T_Result],
        ppex: typing.Callable[[], T_Result],
        ppfe: typing.Callable[[], T_Result],
        ppfi: typing.Callable[[], T_Result],
        ppfr: typing.Callable[[], T_Result],
        ppfv: typing.Callable[[], T_Result],
        ppgr: typing.Callable[[], T_Result],
        pph1: typing.Callable[[], T_Result],
        ppif: typing.Callable[[], T_Result],
        ppii: typing.Callable[[], T_Result],
        ppim: typing.Callable[[], T_Result],
        ppit: typing.Callable[[], T_Result],
        pplr: typing.Callable[[], T_Result],
        ppls: typing.Callable[[], T_Result],
        ppmb: typing.Callable[[], T_Result],
        ppmc: typing.Callable[[], T_Result],
        ppmd: typing.Callable[[], T_Result],
        ppnc: typing.Callable[[], T_Result],
        ppnl: typing.Callable[[], T_Result],
        ppnm: typing.Callable[[], T_Result],
        ppnt: typing.Callable[[], T_Result],
        ppph: typing.Callable[[], T_Result],
        pppi: typing.Callable[[], T_Result],
        pppm: typing.Callable[[], T_Result],
        ppqc: typing.Callable[[], T_Result],
        ppre: typing.Callable[[], T_Result],
        pprf: typing.Callable[[], T_Result],
        pprr: typing.Callable[[], T_Result],
        pps0: typing.Callable[[], T_Result],
        pps1: typing.Callable[[], T_Result],
        pps2: typing.Callable[[], T_Result],
        pps3: typing.Callable[[], T_Result],
        pps4: typing.Callable[[], T_Result],
        pps5: typing.Callable[[], T_Result],
        pps6: typing.Callable[[], T_Result],
        ppsc: typing.Callable[[], T_Result],
        ppsd: typing.Callable[[], T_Result],
        ppse: typing.Callable[[], T_Result],
        ppte: typing.Callable[[], T_Result],
        pptf: typing.Callable[[], T_Result],
        ppti: typing.Callable[[], T_Result],
        pptr: typing.Callable[[], T_Result],
        pptt: typing.Callable[[], T_Result],
        pptv: typing.Callable[[], T_Result],
        ppua: typing.Callable[[], T_Result],
        ppuc: typing.Callable[[], T_Result],
        ppue: typing.Callable[[], T_Result],
        ppui: typing.Callable[[], T_Result],
        ppup: typing.Callable[[], T_Result],
        ppur: typing.Callable[[], T_Result],
        ppvc: typing.Callable[[], T_Result],
        ppve: typing.Callable[[], T_Result],
        ppvt: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProcessorResponseResponseCode.ZERO:
            return zero()
        if self is ProcessorResponseResponseCode.ZERO_N7:
            return zero_n7()
        if self is ProcessorResponseResponseCode.ONE_HUNDRED:
            return one_hundred()
        if self is ProcessorResponseResponseCode.THREE_HUNDRED_NINETY:
            return three_hundred_ninety()
        if self is ProcessorResponseResponseCode.FIVE_HUNDRED:
            return five_hundred()
        if self is ProcessorResponseResponseCode.FIVE_HUNDRED_EIGHTY:
            return five_hundred_eighty()
        if self is ProcessorResponseResponseCode.EIGHT_HUNDRED:
            return eight_hundred()
        if self is ProcessorResponseResponseCode.EIGHT_HUNDRED_EIGHTY:
            return eight_hundred_eighty()
        if self is ProcessorResponseResponseCode.EIGHT_HUNDRED_NINETY:
            return eight_hundred_ninety()
        if self is ProcessorResponseResponseCode.NINE_HUNDRED_SIXTY:
            return nine_hundred_sixty()
        if self is ProcessorResponseResponseCode.ZERO_R00:
            return zero_r00()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND:
            return one_thousand()
        if self is ProcessorResponseResponseCode.TEN_BR:
            return ten_br()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED:
            return one_thousand_three_hundred()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_TEN:
            return one_thousand_three_hundred_ten()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_TWELVE:
            return one_thousand_three_hundred_twelve()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_SEVENTEEN:
            return one_thousand_three_hundred_seventeen()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_TWENTY:
            return one_thousand_three_hundred_twenty()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_THIRTY:
            return one_thousand_three_hundred_thirty()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_THIRTY_FIVE:
            return one_thousand_three_hundred_thirty_five()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_FORTY:
            return one_thousand_three_hundred_forty()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_FIFTY:
            return one_thousand_three_hundred_fifty()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_FIFTY_TWO:
            return one_thousand_three_hundred_fifty_two()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_SIXTY:
            return one_thousand_three_hundred_sixty()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_SEVENTY:
            return one_thousand_three_hundred_seventy()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_EIGHTY:
            return one_thousand_three_hundred_eighty()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_EIGHTY_TWO:
            return one_thousand_three_hundred_eighty_two()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_EIGHTY_FOUR:
            return one_thousand_three_hundred_eighty_four()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_NINETY:
            return one_thousand_three_hundred_ninety()
        if self is ProcessorResponseResponseCode.ONE_THOUSAND_THREE_HUNDRED_NINETY_THREE:
            return one_thousand_three_hundred_ninety_three()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED:
            return five_thousand_one_hundred()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED_TEN:
            return five_thousand_one_hundred_ten()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED_TWENTY:
            return five_thousand_one_hundred_twenty()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED_THIRTY:
            return five_thousand_one_hundred_thirty()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED_THIRTY_FIVE:
            return five_thousand_one_hundred_thirty_five()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED_FORTY:
            return five_thousand_one_hundred_forty()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED_FIFTY:
            return five_thousand_one_hundred_fifty()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED_SIXTY:
            return five_thousand_one_hundred_sixty()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED_SEVENTY:
            return five_thousand_one_hundred_seventy()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED_EIGHTY:
            return five_thousand_one_hundred_eighty()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_ONE_HUNDRED_NINETY:
            return five_thousand_one_hundred_ninety()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_TWO_HUNDRED:
            return five_thousand_two_hundred()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_TWO_HUNDRED_TEN:
            return five_thousand_two_hundred_ten()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_FOUR_HUNDRED:
            return five_thousand_four_hundred()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_FIVE_HUNDRED:
            return five_thousand_five_hundred()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_SIX_HUNDRED_FIFTY:
            return five_thousand_six_hundred_fifty()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_SEVEN_HUNDRED:
            return five_thousand_seven_hundred()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_SEVEN_HUNDRED_TEN:
            return five_thousand_seven_hundred_ten()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_EIGHT_HUNDRED:
            return five_thousand_eight_hundred()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_NINE_HUNDRED:
            return five_thousand_nine_hundred()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_NINE_HUNDRED_TEN:
            return five_thousand_nine_hundred_ten()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_NINE_HUNDRED_TWENTY:
            return five_thousand_nine_hundred_twenty()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_NINE_HUNDRED_THIRTY:
            return five_thousand_nine_hundred_thirty()
        if self is ProcessorResponseResponseCode.FIVE_THOUSAND_NINE_HUNDRED_FIFTY:
            return five_thousand_nine_hundred_fifty()
        if self is ProcessorResponseResponseCode.SIX_THOUSAND_THREE_HUNDRED:
            return six_thousand_three_hundred()
        if self is ProcessorResponseResponseCode.SEVEN_THOUSAND_SIX_HUNDRED:
            return seven_thousand_six_hundred()
        if self is ProcessorResponseResponseCode.SEVEN_THOUSAND_SEVEN_HUNDRED:
            return seven_thousand_seven_hundred()
        if self is ProcessorResponseResponseCode.SEVEN_THOUSAND_SEVEN_HUNDRED_TEN:
            return seven_thousand_seven_hundred_ten()
        if self is ProcessorResponseResponseCode.SEVEN_THOUSAND_EIGHT_HUNDRED:
            return seven_thousand_eight_hundred()
        if self is ProcessorResponseResponseCode.SEVEN_THOUSAND_NINE_HUNDRED:
            return seven_thousand_nine_hundred()
        if self is ProcessorResponseResponseCode.EIGHT_THOUSAND:
            return eight_thousand()
        if self is ProcessorResponseResponseCode.EIGHT_THOUSAND_TEN:
            return eight_thousand_ten()
        if self is ProcessorResponseResponseCode.EIGHT_THOUSAND_TWENTY:
            return eight_thousand_twenty()
        if self is ProcessorResponseResponseCode.EIGHT_THOUSAND_THIRTY:
            return eight_thousand_thirty()
        if self is ProcessorResponseResponseCode.EIGHT_THOUSAND_ONE_HUNDRED:
            return eight_thousand_one_hundred()
        if self is ProcessorResponseResponseCode.EIGHT_THOUSAND_ONE_HUNDRED_TEN:
            return eight_thousand_one_hundred_ten()
        if self is ProcessorResponseResponseCode.EIGHT_THOUSAND_TWO_HUNDRED_TWENTY:
            return eight_thousand_two_hundred_twenty()
        if self is ProcessorResponseResponseCode.NINE_THOUSAND_ONE_HUNDRED:
            return nine_thousand_one_hundred()
        if self is ProcessorResponseResponseCode.NINE_THOUSAND_FIVE_HUNDRED:
            return nine_thousand_five_hundred()
        if self is ProcessorResponseResponseCode.NINE_THOUSAND_FIVE_HUNDRED_TEN:
            return nine_thousand_five_hundred_ten()
        if self is ProcessorResponseResponseCode.NINE_THOUSAND_FIVE_HUNDRED_TWENTY:
            return nine_thousand_five_hundred_twenty()
        if self is ProcessorResponseResponseCode.NINE_THOUSAND_FIVE_HUNDRED_THIRTY:
            return nine_thousand_five_hundred_thirty()
        if self is ProcessorResponseResponseCode.NINE_THOUSAND_FIVE_HUNDRED_FORTY:
            return nine_thousand_five_hundred_forty()
        if self is ProcessorResponseResponseCode.NINE_THOUSAND_SIX_HUNDRED:
            return nine_thousand_six_hundred()
        if self is ProcessorResponseResponseCode.PCNR:
            return pcnr()
        if self is ProcessorResponseResponseCode.PCVV:
            return pcvv()
        if self is ProcessorResponseResponseCode.PP06:
            return pp06()
        if self is ProcessorResponseResponseCode.PPRN:
            return pprn()
        if self is ProcessorResponseResponseCode.PPAD:
            return ppad()
        if self is ProcessorResponseResponseCode.PPAB:
            return ppab()
        if self is ProcessorResponseResponseCode.PPAE:
            return ppae()
        if self is ProcessorResponseResponseCode.PPAG:
            return ppag()
        if self is ProcessorResponseResponseCode.PPAI:
            return ppai()
        if self is ProcessorResponseResponseCode.PPAR:
            return ppar()
        if self is ProcessorResponseResponseCode.PPAU:
            return ppau()
        if self is ProcessorResponseResponseCode.PPAV:
            return ppav()
        if self is ProcessorResponseResponseCode.PPAX:
            return ppax()
        if self is ProcessorResponseResponseCode.PPBG:
            return ppbg()
        if self is ProcessorResponseResponseCode.PPC2:
            return ppc2()
        if self is ProcessorResponseResponseCode.PPCE:
            return ppce()
        if self is ProcessorResponseResponseCode.PPCO:
            return ppco()
        if self is ProcessorResponseResponseCode.PPCR:
            return ppcr()
        if self is ProcessorResponseResponseCode.PPCT:
            return ppct()
        if self is ProcessorResponseResponseCode.PPCU:
            return ppcu()
        if self is ProcessorResponseResponseCode.PPD3:
            return ppd3()
        if self is ProcessorResponseResponseCode.PPDC:
            return ppdc()
        if self is ProcessorResponseResponseCode.PPDI:
            return ppdi()
        if self is ProcessorResponseResponseCode.PPDV:
            return ppdv()
        if self is ProcessorResponseResponseCode.PPDT:
            return ppdt()
        if self is ProcessorResponseResponseCode.PPEF:
            return ppef()
        if self is ProcessorResponseResponseCode.PPEL:
            return ppel()
        if self is ProcessorResponseResponseCode.PPER:
            return pper()
        if self is ProcessorResponseResponseCode.PPEX:
            return ppex()
        if self is ProcessorResponseResponseCode.PPFE:
            return ppfe()
        if self is ProcessorResponseResponseCode.PPFI:
            return ppfi()
        if self is ProcessorResponseResponseCode.PPFR:
            return ppfr()
        if self is ProcessorResponseResponseCode.PPFV:
            return ppfv()
        if self is ProcessorResponseResponseCode.PPGR:
            return ppgr()
        if self is ProcessorResponseResponseCode.PPH1:
            return pph1()
        if self is ProcessorResponseResponseCode.PPIF:
            return ppif()
        if self is ProcessorResponseResponseCode.PPII:
            return ppii()
        if self is ProcessorResponseResponseCode.PPIM:
            return ppim()
        if self is ProcessorResponseResponseCode.PPIT:
            return ppit()
        if self is ProcessorResponseResponseCode.PPLR:
            return pplr()
        if self is ProcessorResponseResponseCode.PPLS:
            return ppls()
        if self is ProcessorResponseResponseCode.PPMB:
            return ppmb()
        if self is ProcessorResponseResponseCode.PPMC:
            return ppmc()
        if self is ProcessorResponseResponseCode.PPMD:
            return ppmd()
        if self is ProcessorResponseResponseCode.PPNC:
            return ppnc()
        if self is ProcessorResponseResponseCode.PPNL:
            return ppnl()
        if self is ProcessorResponseResponseCode.PPNM:
            return ppnm()
        if self is ProcessorResponseResponseCode.PPNT:
            return ppnt()
        if self is ProcessorResponseResponseCode.PPPH:
            return ppph()
        if self is ProcessorResponseResponseCode.PPPI:
            return pppi()
        if self is ProcessorResponseResponseCode.PPPM:
            return pppm()
        if self is ProcessorResponseResponseCode.PPQC:
            return ppqc()
        if self is ProcessorResponseResponseCode.PPRE:
            return ppre()
        if self is ProcessorResponseResponseCode.PPRF:
            return pprf()
        if self is ProcessorResponseResponseCode.PPRR:
            return pprr()
        if self is ProcessorResponseResponseCode.PPS0:
            return pps0()
        if self is ProcessorResponseResponseCode.PPS1:
            return pps1()
        if self is ProcessorResponseResponseCode.PPS2:
            return pps2()
        if self is ProcessorResponseResponseCode.PPS3:
            return pps3()
        if self is ProcessorResponseResponseCode.PPS4:
            return pps4()
        if self is ProcessorResponseResponseCode.PPS5:
            return pps5()
        if self is ProcessorResponseResponseCode.PPS6:
            return pps6()
        if self is ProcessorResponseResponseCode.PPSC:
            return ppsc()
        if self is ProcessorResponseResponseCode.PPSD:
            return ppsd()
        if self is ProcessorResponseResponseCode.PPSE:
            return ppse()
        if self is ProcessorResponseResponseCode.PPTE:
            return ppte()
        if self is ProcessorResponseResponseCode.PPTF:
            return pptf()
        if self is ProcessorResponseResponseCode.PPTI:
            return ppti()
        if self is ProcessorResponseResponseCode.PPTR:
            return pptr()
        if self is ProcessorResponseResponseCode.PPTT:
            return pptt()
        if self is ProcessorResponseResponseCode.PPTV:
            return pptv()
        if self is ProcessorResponseResponseCode.PPUA:
            return ppua()
        if self is ProcessorResponseResponseCode.PPUC:
            return ppuc()
        if self is ProcessorResponseResponseCode.PPUE:
            return ppue()
        if self is ProcessorResponseResponseCode.PPUI:
            return ppui()
        if self is ProcessorResponseResponseCode.PPUP:
            return ppup()
        if self is ProcessorResponseResponseCode.PPUR:
            return ppur()
        if self is ProcessorResponseResponseCode.PPVC:
            return ppvc()
        if self is ProcessorResponseResponseCode.PPVE:
            return ppve()
        if self is ProcessorResponseResponseCode.PPVT:
            return ppvt()
