

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundamounttoolowDescription(enum.StrEnum):
    THE_AMOUNT_AFTER_APPLYING_CURRENCY_CONVERSION_IS_ZERO_AND_HENCE_THE_CAPTURE_CANNOT_BE_REFUNDED_THE_CURRENCY_CONVERSION_IS_REQUIRED_BECAUSE_THE_CURRENCY_OF_THE_CAPTURE_IS_DIFFERENT_THAN_THE_CURRENCY_IN_WHICH_THE_AMOUNT_WAS_SETTLED_INTO_THE_PAYEE_ACCOUNT = "The amount after applying currency conversion is zero and hence the capture cannot be refunded. The currency conversion is required because the currency of the capture is different than the currency in which the amount was settled into the payee account."

    def visit(
        self,
        the_amount_after_applying_currency_conversion_is_zero_and_hence_the_capture_cannot_be_refunded_the_currency_conversion_is_required_because_the_currency_of_the_capture_is_different_than_the_currency_in_which_the_amount_was_settled_into_the_payee_account: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is RefundamounttoolowDescription.THE_AMOUNT_AFTER_APPLYING_CURRENCY_CONVERSION_IS_ZERO_AND_HENCE_THE_CAPTURE_CANNOT_BE_REFUNDED_THE_CURRENCY_CONVERSION_IS_REQUIRED_BECAUSE_THE_CURRENCY_OF_THE_CAPTURE_IS_DIFFERENT_THAN_THE_CURRENCY_IN_WHICH_THE_AMOUNT_WAS_SETTLED_INTO_THE_PAYEE_ACCOUNT
        ):
            return the_amount_after_applying_currency_conversion_is_zero_and_hence_the_capture_cannot_be_refunded_the_currency_conversion_is_required_because_the_currency_of_the_capture_is_different_than_the_currency_in_which_the_amount_was_settled_into_the_payee_account()
