

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PartialrefundnotallowedDescription(enum.StrEnum):
    YOU_CANNOT_DO_A_REFUND_LESS_THAN_THE_ORIGINAL_CAPTURE_AMOUNT = (
        "You cannot do a refund less than the original capture amount."
    )

    def visit(
        self, you_cannot_do_a_refund_less_than_the_original_capture_amount: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PartialrefundnotallowedDescription.YOU_CANNOT_DO_A_REFUND_LESS_THAN_THE_ORIGINAL_CAPTURE_AMOUNT:
            return you_cannot_do_a_refund_less_than_the_original_capture_amount()
