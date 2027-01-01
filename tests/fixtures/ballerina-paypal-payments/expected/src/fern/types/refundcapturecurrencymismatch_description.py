

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundcapturecurrencymismatchDescription(enum.StrEnum):
    REFUND_MUST_BE_IN_THE_SAME_CURRENCY_AS_THE_CAPTURE = "Refund must be in the same currency as the capture"

    def visit(self, refund_must_be_in_the_same_currency_as_the_capture: typing.Callable[[], T_Result]) -> T_Result:
        if self is RefundcapturecurrencymismatchDescription.REFUND_MUST_BE_IN_THE_SAME_CURRENCY_AS_THE_CAPTURE:
            return refund_must_be_in_the_same_currency_as_the_capture()
