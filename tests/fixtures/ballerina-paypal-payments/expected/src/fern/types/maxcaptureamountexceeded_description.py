

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MaxcaptureamountexceededDescription(enum.StrEnum):
    CAPTURE_AMOUNT_EXCEEDS_ALLOWABLE_LIMIT_PLEASE_CONTACT_CUSTOMER_SERVICE_OR_YOUR_ACCOUNT_MANAGER_TO_REQUEST_THE_CHANGE_TO_YOUR_OVERAGE_LIMIT_THE_DEFAULT_OVERAGE_LIMIT_IS115WHICH_ALLOWS_THE_SUM_OF_ALL_CAPTURES_TO_BE_UP_TO115OF_THE_ORDER_AMOUNT_THE_ABILITY_TO_OVER_CAPTURE_IS_SUBJECTED_TO_REGULATORY_APPROVALS = "Capture amount exceeds allowable limit. Please contact customer service or your account manager to request the change to your overage limit. The default overage limit is 115%, which allows the sum of all captures to be up to 115% of the order amount. The ability to over capture is subjected to regulatory approvals."

    def visit(
        self,
        capture_amount_exceeds_allowable_limit_please_contact_customer_service_or_your_account_manager_to_request_the_change_to_your_overage_limit_the_default_overage_limit_is115which_allows_the_sum_of_all_captures_to_be_up_to115of_the_order_amount_the_ability_to_over_capture_is_subjected_to_regulatory_approvals: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is MaxcaptureamountexceededDescription.CAPTURE_AMOUNT_EXCEEDS_ALLOWABLE_LIMIT_PLEASE_CONTACT_CUSTOMER_SERVICE_OR_YOUR_ACCOUNT_MANAGER_TO_REQUEST_THE_CHANGE_TO_YOUR_OVERAGE_LIMIT_THE_DEFAULT_OVERAGE_LIMIT_IS115WHICH_ALLOWS_THE_SUM_OF_ALL_CAPTURES_TO_BE_UP_TO115OF_THE_ORDER_AMOUNT_THE_ABILITY_TO_OVER_CAPTURE_IS_SUBJECTED_TO_REGULATORY_APPROVALS
        ):
            return capture_amount_exceeds_allowable_limit_please_contact_customer_service_or_your_account_manager_to_request_the_change_to_your_overage_limit_the_default_overage_limit_is115which_allows_the_sum_of_all_captures_to_be_up_to115of_the_order_amount_the_ability_to_over_capture_is_subjected_to_regulatory_approvals()
