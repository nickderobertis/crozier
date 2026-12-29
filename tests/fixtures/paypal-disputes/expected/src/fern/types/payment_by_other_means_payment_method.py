

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaymentByOtherMeansPaymentMethod(enum.StrEnum):
    """
    The payment method.
    """

    CASH = "CASH"
    CREDIT_CARD = "CREDIT_CARD"
    CHECK = "CHECK"
    PAYPAL = "PAYPAL"
    DEBIT_CARD = "DEBIT_CARD"
    GIFT_CARD = "GIFT_CARD"
    BANK_TRANSFER = "BANK_TRANSFER"

    def visit(
        self,
        cash: typing.Callable[[], T_Result],
        credit_card: typing.Callable[[], T_Result],
        check: typing.Callable[[], T_Result],
        paypal: typing.Callable[[], T_Result],
        debit_card: typing.Callable[[], T_Result],
        gift_card: typing.Callable[[], T_Result],
        bank_transfer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PaymentByOtherMeansPaymentMethod.CASH:
            return cash()
        if self is PaymentByOtherMeansPaymentMethod.CREDIT_CARD:
            return credit_card()
        if self is PaymentByOtherMeansPaymentMethod.CHECK:
            return check()
        if self is PaymentByOtherMeansPaymentMethod.PAYPAL:
            return paypal()
        if self is PaymentByOtherMeansPaymentMethod.DEBIT_CARD:
            return debit_card()
        if self is PaymentByOtherMeansPaymentMethod.GIFT_CARD:
            return gift_card()
        if self is PaymentByOtherMeansPaymentMethod.BANK_TRANSFER:
            return bank_transfer()
