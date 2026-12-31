

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlatformfeenotenabledDescription(enum.StrEnum):
    THE_API_CALLER_ACCOUNT_IS_NOT_SETUP_TO_BE_ABLE_TO_PROCESS_REFUNDS_WITH_PLATFORM_FEES_PLEASE_CONTACT_YOUR_ACCOUNT_MANAGER_THIS_FEATURE_IS_USEFUL_WHEN_YOU_WANT_TO_CONTRIBUTE_A_PORTION_OF_THE_PLATFORM_FEES_YOU_HAD_CAPTURE_AS_PART_OF_THE_REFUND_BEING_PROCESSED = "The API Caller account is not setup to be able to process refunds with 'platform_fees'. Please contact your Account Manager. This feature is useful when you want to contribute a portion of the 'platform_fees' you had capture as part of the refund being processed."

    def visit(
        self,
        the_api_caller_account_is_not_setup_to_be_able_to_process_refunds_with_platform_fees_please_contact_your_account_manager_this_feature_is_useful_when_you_want_to_contribute_a_portion_of_the_platform_fees_you_had_capture_as_part_of_the_refund_being_processed: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is PlatformfeenotenabledDescription.THE_API_CALLER_ACCOUNT_IS_NOT_SETUP_TO_BE_ABLE_TO_PROCESS_REFUNDS_WITH_PLATFORM_FEES_PLEASE_CONTACT_YOUR_ACCOUNT_MANAGER_THIS_FEATURE_IS_USEFUL_WHEN_YOU_WANT_TO_CONTRIBUTE_A_PORTION_OF_THE_PLATFORM_FEES_YOU_HAD_CAPTURE_AS_PART_OF_THE_REFUND_BEING_PROCESSED
        ):
            return the_api_caller_account_is_not_setup_to_be_able_to_process_refunds_with_platform_fees_please_contact_your_account_manager_this_feature_is_useful_when_you_want_to_contribute_a_portion_of_the_platform_fees_you_had_capture_as_part_of_the_refund_being_processed()
