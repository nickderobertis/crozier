

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActivityCreateRequestType(enum.StrEnum):
    MULTIPLE_CHOICE = "multiple_choice"
    LINE_SELECTION = "line_selection"
    FILL_IN = "fill_in"
    ORDER_STEPS = "order_steps"

    def visit(
        self,
        multiple_choice: typing.Callable[[], T_Result],
        line_selection: typing.Callable[[], T_Result],
        fill_in: typing.Callable[[], T_Result],
        order_steps: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActivityCreateRequestType.MULTIPLE_CHOICE:
            return multiple_choice()
        if self is ActivityCreateRequestType.LINE_SELECTION:
            return line_selection()
        if self is ActivityCreateRequestType.FILL_IN:
            return fill_in()
        if self is ActivityCreateRequestType.ORDER_STEPS:
            return order_steps()
