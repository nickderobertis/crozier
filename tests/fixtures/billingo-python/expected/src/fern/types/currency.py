

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Currency(enum.StrEnum):
    AED = "AED"
    AUD = "AUD"
    BGN = "BGN"
    BRL = "BRL"
    CAD = "CAD"
    CHF = "CHF"
    CNY = "CNY"
    CZK = "CZK"
    DKK = "DKK"
    EUR = "EUR"
    GBP = "GBP"
    HKD = "HKD"
    HRK = "HRK"
    HUF = "HUF"
    IDR = "IDR"
    ILS = "ILS"
    INR = "INR"
    ISK = "ISK"
    JPY = "JPY"
    KRW = "KRW"
    MXN = "MXN"
    MYR = "MYR"
    NOK = "NOK"
    NZD = "NZD"
    PHP = "PHP"
    PLN = "PLN"
    RON = "RON"
    RSD = "RSD"
    RUB = "RUB"
    SEK = "SEK"
    SGD = "SGD"
    THB = "THB"
    TRY = "TRY"
    UAH = "UAH"
    USD = "USD"
    ZAR = "ZAR"

    def visit(
        self,
        aed: typing.Callable[[], T_Result],
        aud: typing.Callable[[], T_Result],
        bgn: typing.Callable[[], T_Result],
        brl: typing.Callable[[], T_Result],
        cad: typing.Callable[[], T_Result],
        chf: typing.Callable[[], T_Result],
        cny: typing.Callable[[], T_Result],
        czk: typing.Callable[[], T_Result],
        dkk: typing.Callable[[], T_Result],
        eur: typing.Callable[[], T_Result],
        gbp: typing.Callable[[], T_Result],
        hkd: typing.Callable[[], T_Result],
        hrk: typing.Callable[[], T_Result],
        huf: typing.Callable[[], T_Result],
        idr: typing.Callable[[], T_Result],
        ils: typing.Callable[[], T_Result],
        inr: typing.Callable[[], T_Result],
        isk: typing.Callable[[], T_Result],
        jpy: typing.Callable[[], T_Result],
        krw: typing.Callable[[], T_Result],
        mxn: typing.Callable[[], T_Result],
        myr: typing.Callable[[], T_Result],
        nok: typing.Callable[[], T_Result],
        nzd: typing.Callable[[], T_Result],
        php: typing.Callable[[], T_Result],
        pln: typing.Callable[[], T_Result],
        ron: typing.Callable[[], T_Result],
        rsd: typing.Callable[[], T_Result],
        rub: typing.Callable[[], T_Result],
        sek: typing.Callable[[], T_Result],
        sgd: typing.Callable[[], T_Result],
        thb: typing.Callable[[], T_Result],
        try_: typing.Callable[[], T_Result],
        uah: typing.Callable[[], T_Result],
        usd: typing.Callable[[], T_Result],
        zar: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Currency.AED:
            return aed()
        if self is Currency.AUD:
            return aud()
        if self is Currency.BGN:
            return bgn()
        if self is Currency.BRL:
            return brl()
        if self is Currency.CAD:
            return cad()
        if self is Currency.CHF:
            return chf()
        if self is Currency.CNY:
            return cny()
        if self is Currency.CZK:
            return czk()
        if self is Currency.DKK:
            return dkk()
        if self is Currency.EUR:
            return eur()
        if self is Currency.GBP:
            return gbp()
        if self is Currency.HKD:
            return hkd()
        if self is Currency.HRK:
            return hrk()
        if self is Currency.HUF:
            return huf()
        if self is Currency.IDR:
            return idr()
        if self is Currency.ILS:
            return ils()
        if self is Currency.INR:
            return inr()
        if self is Currency.ISK:
            return isk()
        if self is Currency.JPY:
            return jpy()
        if self is Currency.KRW:
            return krw()
        if self is Currency.MXN:
            return mxn()
        if self is Currency.MYR:
            return myr()
        if self is Currency.NOK:
            return nok()
        if self is Currency.NZD:
            return nzd()
        if self is Currency.PHP:
            return php()
        if self is Currency.PLN:
            return pln()
        if self is Currency.RON:
            return ron()
        if self is Currency.RSD:
            return rsd()
        if self is Currency.RUB:
            return rub()
        if self is Currency.SEK:
            return sek()
        if self is Currency.SGD:
            return sgd()
        if self is Currency.THB:
            return thb()
        if self is Currency.TRY:
            return try_()
        if self is Currency.UAH:
            return uah()
        if self is Currency.USD:
            return usd()
        if self is Currency.ZAR:
            return zar()
