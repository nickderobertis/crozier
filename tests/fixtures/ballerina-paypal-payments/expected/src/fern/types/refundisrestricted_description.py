

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundisrestrictedDescription(enum.StrEnum):
    THIS_REFUND_CAN_ONLY_BE_PROCESSED_BY_THE_API_CALLER_THAT_HAD_CAPTURED_THE_TRANSACTION_IF_YOU_FACILITATE_YOUR_TRANSACTIONS_VIA_A_PLATFORM_PARTNER_PLEASE_INITIATE_A_REFUND_THROUGH_THEM = "This refund can only be processed by the API caller that had 'captured' the transaction. If you facilitate your transactions via a platform/partner, please initiate a refund through them."

    def visit(
        self,
        this_refund_can_only_be_processed_by_the_api_caller_that_had_captured_the_transaction_if_you_facilitate_your_transactions_via_a_platform_partner_please_initiate_a_refund_through_them: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is RefundisrestrictedDescription.THIS_REFUND_CAN_ONLY_BE_PROCESSED_BY_THE_API_CALLER_THAT_HAD_CAPTURED_THE_TRANSACTION_IF_YOU_FACILITATE_YOUR_TRANSACTIONS_VIA_A_PLATFORM_PARTNER_PLEASE_INITIATE_A_REFUND_THROUGH_THEM
        ):
            return this_refund_can_only_be_processed_by_the_api_caller_that_had_captured_the_transaction_if_you_facilitate_your_transactions_via_a_platform_partner_please_initiate_a_refund_through_them()
