

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaymentMethodType(enum.StrEnum):
    """
    Payment type.
    """

    BEST_TO_PAY = "BEST_TO_PAY"
    CLOUD_PAYMENTS = "CLOUD_PAYMENTS"
    CASH = "CASH"
    MANUAL = "MANUAL"
    CUSTOM = "CUSTOM"

    def visit(
        self,
        best_to_pay: typing.Callable[[], T_Result],
        cloud_payments: typing.Callable[[], T_Result],
        cash: typing.Callable[[], T_Result],
        manual: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PaymentMethodType.BEST_TO_PAY:
            return best_to_pay()
        if self is PaymentMethodType.CLOUD_PAYMENTS:
            return cloud_payments()
        if self is PaymentMethodType.CASH:
            return cash()
        if self is PaymentMethodType.MANUAL:
            return manual()
        if self is PaymentMethodType.CUSTOM:
            return custom()
