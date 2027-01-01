

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateFieldRequestMetaWidth(enum.StrEnum):
    """
    Width of the field on the edit form.
    """

    HALF = "half"
    HALF_LEFT = "half-left"
    HALF_RIGHT = "half-right"
    FULL = "full"
    FILL = "fill"

    def visit(
        self,
        half: typing.Callable[[], T_Result],
        half_left: typing.Callable[[], T_Result],
        half_right: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
        fill: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateFieldRequestMetaWidth.HALF:
            return half()
        if self is CreateFieldRequestMetaWidth.HALF_LEFT:
            return half_left()
        if self is CreateFieldRequestMetaWidth.HALF_RIGHT:
            return half_right()
        if self is CreateFieldRequestMetaWidth.FULL:
            return full()
        if self is CreateFieldRequestMetaWidth.FILL:
            return fill()
