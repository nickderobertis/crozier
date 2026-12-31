

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundamountexceededDescription(enum.StrEnum):
    THE_REFUND_AMOUNT_MUST_BE_LESS_THAN_OR_EQUAL_TO_THE_CAPTURE_AMOUNT_THAT_HAS_NOT_YET_BEEN_REFUNDED = (
        "The refund amount must be less than or equal to the capture amount that has not yet been refunded."
    )

    def visit(
        self,
        the_refund_amount_must_be_less_than_or_equal_to_the_capture_amount_that_has_not_yet_been_refunded: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is RefundamountexceededDescription.THE_REFUND_AMOUNT_MUST_BE_LESS_THAN_OR_EQUAL_TO_THE_CAPTURE_AMOUNT_THAT_HAS_NOT_YET_BEEN_REFUNDED
        ):
            return the_refund_amount_must_be_less_than_or_equal_to_the_capture_amount_that_has_not_yet_been_refunded()
