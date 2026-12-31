

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CapturefullyrefundedDescription(enum.StrEnum):
    THE_CAPTURE_HAS_ALREADY_BEEN_FULLY_REFUNDED = "The capture has already been fully refunded"

    def visit(self, the_capture_has_already_been_fully_refunded: typing.Callable[[], T_Result]) -> T_Result:
        if self is CapturefullyrefundedDescription.THE_CAPTURE_HAS_ALREADY_BEEN_FULLY_REFUNDED:
            return the_capture_has_already_been_fully_refunded()
