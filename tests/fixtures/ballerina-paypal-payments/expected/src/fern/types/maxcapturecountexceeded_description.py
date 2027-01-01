

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MaxcapturecountexceededDescription(enum.StrEnum):
    MAXMIMUM_NUMBER_OF_ALLOWABLE_CAPTURES_HAS_BEEN_REACHED_NO_ADDITIONAL_CAPTURES_ARE_POSSIBLE_FOR_THIS_AUTHORIZATION_CONTACT_CUSTOMER_SERVICE_OR_YOUR_ACCOUNT_MANAGER_TO_CHANGE_THE_NUMBER_OF_CAPTURES_FOR_A_GIVEN_AUTHORIZATION = "Maxmimum number of allowable captures has been reached. No additional captures are possible for this authorization. Contact Customer Service or your account manager to change the number of captures for a given authorization."

    def visit(
        self,
        maxmimum_number_of_allowable_captures_has_been_reached_no_additional_captures_are_possible_for_this_authorization_contact_customer_service_or_your_account_manager_to_change_the_number_of_captures_for_a_given_authorization: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is MaxcapturecountexceededDescription.MAXMIMUM_NUMBER_OF_ALLOWABLE_CAPTURES_HAS_BEEN_REACHED_NO_ADDITIONAL_CAPTURES_ARE_POSSIBLE_FOR_THIS_AUTHORIZATION_CONTACT_CUSTOMER_SERVICE_OR_YOUR_ACCOUNT_MANAGER_TO_CHANGE_THE_NUMBER_OF_CAPTURES_FOR_A_GIVEN_AUTHORIZATION
        ):
            return maxmimum_number_of_allowable_captures_has_been_reached_no_additional_captures_are_possible_for_this_authorization_contact_customer_service_or_your_account_manager_to_change_the_number_of_captures_for_a_given_authorization()
