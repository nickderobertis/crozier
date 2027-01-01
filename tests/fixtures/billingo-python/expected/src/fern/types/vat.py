

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Vat(enum.StrEnum):
    ZERO = "0%"
    ONE = "1%"
    TEN = "10%"
    ELEVEN = "11%"
    TWELVE = "12%"
    THIRTEEN = "13%"
    FOURTEEN = "14%"
    FIFTEEN = "15%"
    SIXTEEN = "16%"
    SEVENTEEN = "17%"
    EIGHTEEN = "18%"
    NINETEEN = "19%"
    TWO = "2%"
    TWENTY = "20%"
    TWENTY_ONE = "21%"
    TWENTY_TWO = "22%"
    TWENTY_THREE = "23%"
    TWENTY_FOUR = "24%"
    TWENTY_FIVE = "25%"
    TWENTY_SIX = "26%"
    TWENTY_SEVEN = "27%"
    THREE = "3%"
    FOUR = "4%"
    FIVE = "5%"
    FIVE5 = "5,5%"
    SIX = "6%"
    SEVEN = "7%"
    SEVEN7 = "7,7%"
    EIGHT = "8%"
    NINE = "9%"
    NINE5 = "9,5%"
    AAM = "AAM"
    AM = "AM"
    EU = "EU"
    EUK = "EUK"
    F_AFA = "F.AFA"
    FAD = "FAD"
    K_AFA = "K.AFA"
    MAA = "MAA"
    TAM = "TAM"
    AKK = "ÁKK"
    ATHK = "ÁTHK"

    def visit(
        self,
        zero: typing.Callable[[], T_Result],
        one: typing.Callable[[], T_Result],
        ten: typing.Callable[[], T_Result],
        eleven: typing.Callable[[], T_Result],
        twelve: typing.Callable[[], T_Result],
        thirteen: typing.Callable[[], T_Result],
        fourteen: typing.Callable[[], T_Result],
        fifteen: typing.Callable[[], T_Result],
        sixteen: typing.Callable[[], T_Result],
        seventeen: typing.Callable[[], T_Result],
        eighteen: typing.Callable[[], T_Result],
        nineteen: typing.Callable[[], T_Result],
        two: typing.Callable[[], T_Result],
        twenty: typing.Callable[[], T_Result],
        twenty_one: typing.Callable[[], T_Result],
        twenty_two: typing.Callable[[], T_Result],
        twenty_three: typing.Callable[[], T_Result],
        twenty_four: typing.Callable[[], T_Result],
        twenty_five: typing.Callable[[], T_Result],
        twenty_six: typing.Callable[[], T_Result],
        twenty_seven: typing.Callable[[], T_Result],
        three: typing.Callable[[], T_Result],
        four: typing.Callable[[], T_Result],
        five: typing.Callable[[], T_Result],
        five5: typing.Callable[[], T_Result],
        six: typing.Callable[[], T_Result],
        seven: typing.Callable[[], T_Result],
        seven7: typing.Callable[[], T_Result],
        eight: typing.Callable[[], T_Result],
        nine: typing.Callable[[], T_Result],
        nine5: typing.Callable[[], T_Result],
        aam: typing.Callable[[], T_Result],
        am: typing.Callable[[], T_Result],
        eu: typing.Callable[[], T_Result],
        euk: typing.Callable[[], T_Result],
        f_afa: typing.Callable[[], T_Result],
        fad: typing.Callable[[], T_Result],
        k_afa: typing.Callable[[], T_Result],
        maa: typing.Callable[[], T_Result],
        tam: typing.Callable[[], T_Result],
        akk: typing.Callable[[], T_Result],
        athk: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Vat.ZERO:
            return zero()
        if self is Vat.ONE:
            return one()
        if self is Vat.TEN:
            return ten()
        if self is Vat.ELEVEN:
            return eleven()
        if self is Vat.TWELVE:
            return twelve()
        if self is Vat.THIRTEEN:
            return thirteen()
        if self is Vat.FOURTEEN:
            return fourteen()
        if self is Vat.FIFTEEN:
            return fifteen()
        if self is Vat.SIXTEEN:
            return sixteen()
        if self is Vat.SEVENTEEN:
            return seventeen()
        if self is Vat.EIGHTEEN:
            return eighteen()
        if self is Vat.NINETEEN:
            return nineteen()
        if self is Vat.TWO:
            return two()
        if self is Vat.TWENTY:
            return twenty()
        if self is Vat.TWENTY_ONE:
            return twenty_one()
        if self is Vat.TWENTY_TWO:
            return twenty_two()
        if self is Vat.TWENTY_THREE:
            return twenty_three()
        if self is Vat.TWENTY_FOUR:
            return twenty_four()
        if self is Vat.TWENTY_FIVE:
            return twenty_five()
        if self is Vat.TWENTY_SIX:
            return twenty_six()
        if self is Vat.TWENTY_SEVEN:
            return twenty_seven()
        if self is Vat.THREE:
            return three()
        if self is Vat.FOUR:
            return four()
        if self is Vat.FIVE:
            return five()
        if self is Vat.FIVE5:
            return five5()
        if self is Vat.SIX:
            return six()
        if self is Vat.SEVEN:
            return seven()
        if self is Vat.SEVEN7:
            return seven7()
        if self is Vat.EIGHT:
            return eight()
        if self is Vat.NINE:
            return nine()
        if self is Vat.NINE5:
            return nine5()
        if self is Vat.AAM:
            return aam()
        if self is Vat.AM:
            return am()
        if self is Vat.EU:
            return eu()
        if self is Vat.EUK:
            return euk()
        if self is Vat.F_AFA:
            return f_afa()
        if self is Vat.FAD:
            return fad()
        if self is Vat.K_AFA:
            return k_afa()
        if self is Vat.MAA:
            return maa()
        if self is Vat.TAM:
            return tam()
        if self is Vat.AKK:
            return akk()
        if self is Vat.ATHK:
            return athk()
