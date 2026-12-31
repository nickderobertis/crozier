

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundtimelimitexceededDescription(enum.StrEnum):
    YOU_ARE_OVER_THE_TIME_LIMIT_TO_PERFORM_A_REFUND_ON_THIS_CAPTURE = (
        "You are over the time limit to perform a refund on this capture"
    )

    def visit(
        self, you_are_over_the_time_limit_to_perform_a_refund_on_this_capture: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is RefundtimelimitexceededDescription.YOU_ARE_OVER_THE_TIME_LIMIT_TO_PERFORM_A_REFUND_ON_THIS_CAPTURE:
            return you_are_over_the_time_limit_to_perform_a_refund_on_this_capture()
