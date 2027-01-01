

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CardBrand(enum.StrEnum):
    """
    The card network or brand. Applies to credit, debit, gift, and payment cards.
    """

    VISA = "VISA"
    MASTERCARD = "MASTERCARD"
    DISCOVER = "DISCOVER"
    AMEX = "AMEX"
    SOLO = "SOLO"
    JCB = "JCB"
    STAR = "STAR"
    DELTA = "DELTA"
    SWITCH = "SWITCH"
    MAESTRO = "MAESTRO"
    CB_NATIONALE = "CB_NATIONALE"
    CONFIGOGA = "CONFIGOGA"
    CONFIDIS = "CONFIDIS"
    ELECTRON = "ELECTRON"
    CETELEM = "CETELEM"
    CHINA_UNION_PAY = "CHINA_UNION_PAY"

    def visit(
        self,
        visa: typing.Callable[[], T_Result],
        mastercard: typing.Callable[[], T_Result],
        discover: typing.Callable[[], T_Result],
        amex: typing.Callable[[], T_Result],
        solo: typing.Callable[[], T_Result],
        jcb: typing.Callable[[], T_Result],
        star: typing.Callable[[], T_Result],
        delta: typing.Callable[[], T_Result],
        switch: typing.Callable[[], T_Result],
        maestro: typing.Callable[[], T_Result],
        cb_nationale: typing.Callable[[], T_Result],
        configoga: typing.Callable[[], T_Result],
        confidis: typing.Callable[[], T_Result],
        electron: typing.Callable[[], T_Result],
        cetelem: typing.Callable[[], T_Result],
        china_union_pay: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CardBrand.VISA:
            return visa()
        if self is CardBrand.MASTERCARD:
            return mastercard()
        if self is CardBrand.DISCOVER:
            return discover()
        if self is CardBrand.AMEX:
            return amex()
        if self is CardBrand.SOLO:
            return solo()
        if self is CardBrand.JCB:
            return jcb()
        if self is CardBrand.STAR:
            return star()
        if self is CardBrand.DELTA:
            return delta()
        if self is CardBrand.SWITCH:
            return switch()
        if self is CardBrand.MAESTRO:
            return maestro()
        if self is CardBrand.CB_NATIONALE:
            return cb_nationale()
        if self is CardBrand.CONFIGOGA:
            return configoga()
        if self is CardBrand.CONFIDIS:
            return confidis()
        if self is CardBrand.ELECTRON:
            return electron()
        if self is CardBrand.CETELEM:
            return cetelem()
        if self is CardBrand.CHINA_UNION_PAY:
            return china_union_pay()
