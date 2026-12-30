

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FourHundredTwentyTwoDetailsItemProductPpcpUnauthorizedDescription(enum.StrEnum):
    ACCOUNT_HAS_NOT_BEEN_CONFIGURED_TO_USE_PAY_PAL_COMPLETE_PAYMENTS = (
        "Account has not been configured to use PayPal Complete Payments"
    )

    def visit(
        self, account_has_not_been_configured_to_use_pay_pal_complete_payments: typing.Callable[[], T_Result]
    ) -> T_Result:
        if (
            self
            is FourHundredTwentyTwoDetailsItemProductPpcpUnauthorizedDescription.ACCOUNT_HAS_NOT_BEEN_CONFIGURED_TO_USE_PAY_PAL_COMPLETE_PAYMENTS
        ):
            return account_has_not_been_configured_to_use_pay_pal_complete_payments()
