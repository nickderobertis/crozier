

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthcurrencymismatchDescription(enum.StrEnum):
    THE_CURRENCY_SPECIFIED_DURING_REAUTHORIZATION_SHOULD_BE_THE_SAME_AS_THE_CURRENCY_SPECIFIED_IN_THE_ORIGINAL_AUTHORIZATION_PLEASE_CHECK_THE_CURRENCY_OF_THE_AUTHORIZATION_FOR_WHICH_YOU_ARE_TRYING_TO_REAUTHORIZE_AND_TRY_AGAIN = "The currency specified during reauthorization should be the same as the currency specified in the original authorization. Please check the currency of the authorization for which you are trying to reauthorize and try again."

    def visit(
        self,
        the_currency_specified_during_reauthorization_should_be_the_same_as_the_currency_specified_in_the_original_authorization_please_check_the_currency_of_the_authorization_for_which_you_are_trying_to_reauthorize_and_try_again: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is AuthcurrencymismatchDescription.THE_CURRENCY_SPECIFIED_DURING_REAUTHORIZATION_SHOULD_BE_THE_SAME_AS_THE_CURRENCY_SPECIFIED_IN_THE_ORIGINAL_AUTHORIZATION_PLEASE_CHECK_THE_CURRENCY_OF_THE_AUTHORIZATION_FOR_WHICH_YOU_ARE_TRYING_TO_REAUTHORIZE_AND_TRY_AGAIN
        ):
            return the_currency_specified_during_reauthorization_should_be_the_same_as_the_currency_specified_in_the_original_authorization_please_check_the_currency_of_the_authorization_for_which_you_are_trying_to_reauthorize_and_try_again()
