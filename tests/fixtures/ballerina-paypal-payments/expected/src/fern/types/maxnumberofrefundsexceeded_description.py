

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MaxnumberofrefundsexceededDescription(enum.StrEnum):
    YOU_HAVE_EXCEEDED_THE_MAXIMUM_NUMBER_OF_REFUND_ATTEMPTS_FOR_THIS_CAPTURE = (
        "You have exceeded the maximum number of refund attempts for this capture."
    )

    def visit(
        self, you_have_exceeded_the_maximum_number_of_refund_attempts_for_this_capture: typing.Callable[[], T_Result]
    ) -> T_Result:
        if (
            self
            is MaxnumberofrefundsexceededDescription.YOU_HAVE_EXCEEDED_THE_MAXIMUM_NUMBER_OF_REFUND_ATTEMPTS_FOR_THIS_CAPTURE
        ):
            return you_have_exceeded_the_maximum_number_of_refund_attempts_for_this_capture()
