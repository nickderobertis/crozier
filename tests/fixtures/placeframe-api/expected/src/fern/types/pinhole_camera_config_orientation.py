

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PinholeCameraConfigOrientation(enum.StrEnum):
    TOP_LEFT = "TOP_LEFT"
    TOP_RIGHT = "TOP_RIGHT"
    BOTTOM_RIGHT = "BOTTOM_RIGHT"
    BOTTOM_LEFT = "BOTTOM_LEFT"
    LEFT_TOP = "LEFT_TOP"
    RIGHT_TOP = "RIGHT_TOP"
    RIGHT_BOTTOM = "RIGHT_BOTTOM"
    LEFT_BOTTOM = "LEFT_BOTTOM"

    def visit(
        self,
        top_left: typing.Callable[[], T_Result],
        top_right: typing.Callable[[], T_Result],
        bottom_right: typing.Callable[[], T_Result],
        bottom_left: typing.Callable[[], T_Result],
        left_top: typing.Callable[[], T_Result],
        right_top: typing.Callable[[], T_Result],
        right_bottom: typing.Callable[[], T_Result],
        left_bottom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PinholeCameraConfigOrientation.TOP_LEFT:
            return top_left()
        if self is PinholeCameraConfigOrientation.TOP_RIGHT:
            return top_right()
        if self is PinholeCameraConfigOrientation.BOTTOM_RIGHT:
            return bottom_right()
        if self is PinholeCameraConfigOrientation.BOTTOM_LEFT:
            return bottom_left()
        if self is PinholeCameraConfigOrientation.LEFT_TOP:
            return left_top()
        if self is PinholeCameraConfigOrientation.RIGHT_TOP:
            return right_top()
        if self is PinholeCameraConfigOrientation.RIGHT_BOTTOM:
            return right_bottom()
        if self is PinholeCameraConfigOrientation.LEFT_BOTTOM:
            return left_bottom()
