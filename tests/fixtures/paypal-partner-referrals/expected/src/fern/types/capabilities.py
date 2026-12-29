

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Capabilities(enum.StrEnum):
    """
    Optional capabilities of the selected PayPal product for which the customer is being onboarded.
    """

    PAYPAL_WALLET_VAULTING_ADVANCED = "PAYPAL_WALLET_VAULTING_ADVANCED"
    PAY_UPON_INVOICE = "PAY_UPON_INVOICE"
    APPLE_PAY = "APPLE_PAY"
    GOOGLE_PAY = "GOOGLE_PAY"

    def visit(
        self,
        paypal_wallet_vaulting_advanced: typing.Callable[[], T_Result],
        pay_upon_invoice: typing.Callable[[], T_Result],
        apple_pay: typing.Callable[[], T_Result],
        google_pay: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Capabilities.PAYPAL_WALLET_VAULTING_ADVANCED:
            return paypal_wallet_vaulting_advanced()
        if self is Capabilities.PAY_UPON_INVOICE:
            return pay_upon_invoice()
        if self is Capabilities.APPLE_PAY:
            return apple_pay()
        if self is Capabilities.GOOGLE_PAY:
            return google_pay()
