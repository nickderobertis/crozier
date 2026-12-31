

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpendingPaymentMethod(enum.StrEnum):
    ARUHITEL = "aruhitel"
    BANKCARD = "bankcard"
    BARION = "barion"
    BARTER = "barter"
    CASH = "cash"
    CASH_ON_DELIVERY = "cash_on_delivery"
    COUPON = "coupon"
    ELORE_UTALAS = "elore_utalas"
    EP_KARTYA = "ep_kartya"
    KOMPENZACIO = "kompenzacio"
    LEVONAS = "levonas"
    ONLINE_BANKCARD = "online_bankcard"
    OTHER = "other"
    PAYLIKE = "paylike"
    PAYONEER = "payoneer"
    PAYPAL = "paypal"
    PAYPAL_UTOLAG = "paypal_utolag"
    PAYU = "payu"
    PICK_PACK_PONT = "pick_pack_pont"
    POSTAI_CSEKK = "postai_csekk"
    POSTAUTALVANY = "postautalvany"
    SKRILL = "skrill"
    SZEP_CARD = "szep_card"
    TRANSFERWISE = "transferwise"
    UPWORK = "upwork"
    UTALVANY = "utalvany"
    VALTO = "valto"
    WIRE_TRANSFER = "wire_transfer"

    def visit(
        self,
        aruhitel: typing.Callable[[], T_Result],
        bankcard: typing.Callable[[], T_Result],
        barion: typing.Callable[[], T_Result],
        barter: typing.Callable[[], T_Result],
        cash: typing.Callable[[], T_Result],
        cash_on_delivery: typing.Callable[[], T_Result],
        coupon: typing.Callable[[], T_Result],
        elore_utalas: typing.Callable[[], T_Result],
        ep_kartya: typing.Callable[[], T_Result],
        kompenzacio: typing.Callable[[], T_Result],
        levonas: typing.Callable[[], T_Result],
        online_bankcard: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
        paylike: typing.Callable[[], T_Result],
        payoneer: typing.Callable[[], T_Result],
        paypal: typing.Callable[[], T_Result],
        paypal_utolag: typing.Callable[[], T_Result],
        payu: typing.Callable[[], T_Result],
        pick_pack_pont: typing.Callable[[], T_Result],
        postai_csekk: typing.Callable[[], T_Result],
        postautalvany: typing.Callable[[], T_Result],
        skrill: typing.Callable[[], T_Result],
        szep_card: typing.Callable[[], T_Result],
        transferwise: typing.Callable[[], T_Result],
        upwork: typing.Callable[[], T_Result],
        utalvany: typing.Callable[[], T_Result],
        valto: typing.Callable[[], T_Result],
        wire_transfer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SpendingPaymentMethod.ARUHITEL:
            return aruhitel()
        if self is SpendingPaymentMethod.BANKCARD:
            return bankcard()
        if self is SpendingPaymentMethod.BARION:
            return barion()
        if self is SpendingPaymentMethod.BARTER:
            return barter()
        if self is SpendingPaymentMethod.CASH:
            return cash()
        if self is SpendingPaymentMethod.CASH_ON_DELIVERY:
            return cash_on_delivery()
        if self is SpendingPaymentMethod.COUPON:
            return coupon()
        if self is SpendingPaymentMethod.ELORE_UTALAS:
            return elore_utalas()
        if self is SpendingPaymentMethod.EP_KARTYA:
            return ep_kartya()
        if self is SpendingPaymentMethod.KOMPENZACIO:
            return kompenzacio()
        if self is SpendingPaymentMethod.LEVONAS:
            return levonas()
        if self is SpendingPaymentMethod.ONLINE_BANKCARD:
            return online_bankcard()
        if self is SpendingPaymentMethod.OTHER:
            return other()
        if self is SpendingPaymentMethod.PAYLIKE:
            return paylike()
        if self is SpendingPaymentMethod.PAYONEER:
            return payoneer()
        if self is SpendingPaymentMethod.PAYPAL:
            return paypal()
        if self is SpendingPaymentMethod.PAYPAL_UTOLAG:
            return paypal_utolag()
        if self is SpendingPaymentMethod.PAYU:
            return payu()
        if self is SpendingPaymentMethod.PICK_PACK_PONT:
            return pick_pack_pont()
        if self is SpendingPaymentMethod.POSTAI_CSEKK:
            return postai_csekk()
        if self is SpendingPaymentMethod.POSTAUTALVANY:
            return postautalvany()
        if self is SpendingPaymentMethod.SKRILL:
            return skrill()
        if self is SpendingPaymentMethod.SZEP_CARD:
            return szep_card()
        if self is SpendingPaymentMethod.TRANSFERWISE:
            return transferwise()
        if self is SpendingPaymentMethod.UPWORK:
            return upwork()
        if self is SpendingPaymentMethod.UTALVANY:
            return utalvany()
        if self is SpendingPaymentMethod.VALTO:
            return valto()
        if self is SpendingPaymentMethod.WIRE_TRANSFER:
            return wire_transfer()
