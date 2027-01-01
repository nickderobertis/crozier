

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundnotallowedDescription(enum.StrEnum):
    CAPTURE_CANNOT_BE_REFUNDED = "Capture cannot be refunded."

    def visit(self, capture_cannot_be_refunded: typing.Callable[[], T_Result]) -> T_Result:
        if self is RefundnotallowedDescription.CAPTURE_CANNOT_BE_REFUNDED:
            return capture_cannot_be_refunded()
