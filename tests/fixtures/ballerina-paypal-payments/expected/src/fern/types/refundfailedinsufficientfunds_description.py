

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundfailedinsufficientfundsDescription(enum.StrEnum):
    CAPTURE_COULD_NOT_BE_REFUNDED_DUE_TO_INSUFFICIENT_FUNDS_PLEASE_CHECK_TO_SEE_IF_YOU_HAVE_SUFFICIENT_FUNDS_IN_YOUR_PAY_PAL_ACCOUNT_OR_IF_THE_BANK_ACCOUNT_LINKED_TO_YOUR_PAY_PAL_ACCOUNT_IS_VERIFIED_AND_HAS_SUFFICIENT_FUNDS = "Capture could not be refunded due to insufficient funds. Please check to see if you have sufficient funds in your PayPal account or if the bank account linked to your PayPal account is verified and has sufficient funds."

    def visit(
        self,
        capture_could_not_be_refunded_due_to_insufficient_funds_please_check_to_see_if_you_have_sufficient_funds_in_your_pay_pal_account_or_if_the_bank_account_linked_to_your_pay_pal_account_is_verified_and_has_sufficient_funds: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is RefundfailedinsufficientfundsDescription.CAPTURE_COULD_NOT_BE_REFUNDED_DUE_TO_INSUFFICIENT_FUNDS_PLEASE_CHECK_TO_SEE_IF_YOU_HAVE_SUFFICIENT_FUNDS_IN_YOUR_PAY_PAL_ACCOUNT_OR_IF_THE_BANK_ACCOUNT_LINKED_TO_YOUR_PAY_PAL_ACCOUNT_IS_VERIFIED_AND_HAS_SUFFICIENT_FUNDS
        ):
            return capture_could_not_be_refunded_due_to_insufficient_funds_please_check_to_see_if_you_have_sufficient_funds_in_your_pay_pal_account_or_if_the_bank_account_linked_to_your_pay_pal_account_is_verified_and_has_sufficient_funds()
