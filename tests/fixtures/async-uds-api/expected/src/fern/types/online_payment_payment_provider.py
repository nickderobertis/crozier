

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OnlinePaymentPaymentProvider(enum.StrEnum):
    """
    Payment provider type.
    """

    B2P = "B2P"
    CLOUD_PAYMENTS = "CLOUD_PAYMENTS"
    YOOKASSA = "YOOKASSA"
    PAYTURE = "PAYTURE"
    CUSTOM = "CUSTOM"

    def visit(
        self,
        b2p: typing.Callable[[], T_Result],
        cloud_payments: typing.Callable[[], T_Result],
        yookassa: typing.Callable[[], T_Result],
        payture: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OnlinePaymentPaymentProvider.B2P:
            return b2p()
        if self is OnlinePaymentPaymentProvider.CLOUD_PAYMENTS:
            return cloud_payments()
        if self is OnlinePaymentPaymentProvider.YOOKASSA:
            return yookassa()
        if self is OnlinePaymentPaymentProvider.PAYTURE:
            return payture()
        if self is OnlinePaymentPaymentProvider.CUSTOM:
            return custom()
