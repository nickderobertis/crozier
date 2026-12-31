

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaymentMethod(enum.StrEnum):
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
        if self is PaymentMethod.ARUHITEL:
            return aruhitel()
        if self is PaymentMethod.BANKCARD:
            return bankcard()
        if self is PaymentMethod.BARION:
            return barion()
        if self is PaymentMethod.BARTER:
            return barter()
        if self is PaymentMethod.CASH:
            return cash()
        if self is PaymentMethod.CASH_ON_DELIVERY:
            return cash_on_delivery()
        if self is PaymentMethod.COUPON:
            return coupon()
        if self is PaymentMethod.ELORE_UTALAS:
            return elore_utalas()
        if self is PaymentMethod.EP_KARTYA:
            return ep_kartya()
        if self is PaymentMethod.KOMPENZACIO:
            return kompenzacio()
        if self is PaymentMethod.LEVONAS:
            return levonas()
        if self is PaymentMethod.ONLINE_BANKCARD:
            return online_bankcard()
        if self is PaymentMethod.OTHER:
            return other()
        if self is PaymentMethod.PAYLIKE:
            return paylike()
        if self is PaymentMethod.PAYONEER:
            return payoneer()
        if self is PaymentMethod.PAYPAL:
            return paypal()
        if self is PaymentMethod.PAYPAL_UTOLAG:
            return paypal_utolag()
        if self is PaymentMethod.PAYU:
            return payu()
        if self is PaymentMethod.PICK_PACK_PONT:
            return pick_pack_pont()
        if self is PaymentMethod.POSTAI_CSEKK:
            return postai_csekk()
        if self is PaymentMethod.POSTAUTALVANY:
            return postautalvany()
        if self is PaymentMethod.SKRILL:
            return skrill()
        if self is PaymentMethod.SZEP_CARD:
            return szep_card()
        if self is PaymentMethod.TRANSFERWISE:
            return transferwise()
        if self is PaymentMethod.UPWORK:
            return upwork()
        if self is PaymentMethod.UTALVANY:
            return utalvany()
        if self is PaymentMethod.VALTO:
            return valto()
        if self is PaymentMethod.WIRE_TRANSFER:
            return wire_transfer()
