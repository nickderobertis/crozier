

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactiondisputedDescription(enum.StrEnum):
    PARTIAL_REFUNDS_CANNOT_BE_OFFERED_AT_THIS_TIME_BECAUSE_THERE_IS_AN_OPEN_CASE_ON_THIS_TRANSACTION_VISIT_THE_PAY_PAL_RESOLUTION_CENTER_TO_REVIEW_THIS_CASE = "Partial refunds cannot be offered at this time because there is an open case on this transaction. Visit the PayPal Resolution Center to review this case."

    def visit(
        self,
        partial_refunds_cannot_be_offered_at_this_time_because_there_is_an_open_case_on_this_transaction_visit_the_pay_pal_resolution_center_to_review_this_case: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is TransactiondisputedDescription.PARTIAL_REFUNDS_CANNOT_BE_OFFERED_AT_THIS_TIME_BECAUSE_THERE_IS_AN_OPEN_CASE_ON_THIS_TRANSACTION_VISIT_THE_PAY_PAL_RESOLUTION_CENTER_TO_REVIEW_THIS_CASE
        ):
            return partial_refunds_cannot_be_offered_at_this_time_because_there_is_an_open_case_on_this_transaction_visit_the_pay_pal_resolution_center_to_review_this_case()
