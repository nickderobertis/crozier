

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlatformfeeexceededDescription(enum.StrEnum):
    PLATFORM_FEE_AMOUNT_SPECIFIED_EXCEEDS_THE_AMOUNT_THAT_IS_AVAILABLE_FOR_REFUND_YOU_CAN_ONLY_REFUND_UP_TO_THE_AVAILABLE_PLATFORM_FEE_AMOUNT_THIS_ERROR_IS_ALSO_RETURNED_WHEN_NO_PLATFORM_FEE_WAS_SPECIFIED_OR_WAS_ZERO_WHEN_THE_PAYMENT_WAS_CAPTURED = "Platform fee amount specified exceeds the amount that is available for refund. You can only refund up to the available platform fee amount. This error is also returned when no platform_fee was specified or was zero when the payment was captured."

    def visit(
        self,
        platform_fee_amount_specified_exceeds_the_amount_that_is_available_for_refund_you_can_only_refund_up_to_the_available_platform_fee_amount_this_error_is_also_returned_when_no_platform_fee_was_specified_or_was_zero_when_the_payment_was_captured: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is PlatformfeeexceededDescription.PLATFORM_FEE_AMOUNT_SPECIFIED_EXCEEDS_THE_AMOUNT_THAT_IS_AVAILABLE_FOR_REFUND_YOU_CAN_ONLY_REFUND_UP_TO_THE_AVAILABLE_PLATFORM_FEE_AMOUNT_THIS_ERROR_IS_ALSO_RETURNED_WHEN_NO_PLATFORM_FEE_WAS_SPECIFIED_OR_WAS_ZERO_WHEN_THE_PAYMENT_WAS_CAPTURED
        ):
            return platform_fee_amount_specified_exceeds_the_amount_that_is_available_for_refund_you_can_only_refund_up_to_the_available_platform_fee_amount_this_error_is_also_returned_when_no_platform_fee_was_specified_or_was_zero_when_the_payment_was_captured()
