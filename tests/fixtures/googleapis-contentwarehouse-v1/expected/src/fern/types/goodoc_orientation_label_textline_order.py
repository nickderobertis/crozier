

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodocOrientationLabelTextlineOrder(enum.StrEnum):
    TEXTLINE_ORDER_LEFT_TO_RIGHT = "TEXTLINE_ORDER_LEFT_TO_RIGHT"
    TEXTLINE_ORDER_RIGHT_TO_LEFT = "TEXTLINE_ORDER_RIGHT_TO_LEFT"
    TEXTLINE_ORDER_TOP_TO_BOTTOM = "TEXTLINE_ORDER_TOP_TO_BOTTOM"

    def visit(
        self,
        textline_order_left_to_right: typing.Callable[[], T_Result],
        textline_order_right_to_left: typing.Callable[[], T_Result],
        textline_order_top_to_bottom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodocOrientationLabelTextlineOrder.TEXTLINE_ORDER_LEFT_TO_RIGHT:
            return textline_order_left_to_right()
        if self is GoodocOrientationLabelTextlineOrder.TEXTLINE_ORDER_RIGHT_TO_LEFT:
            return textline_order_right_to_left()
        if self is GoodocOrientationLabelTextlineOrder.TEXTLINE_ORDER_TOP_TO_BOTTOM:
            return textline_order_top_to_bottom()
