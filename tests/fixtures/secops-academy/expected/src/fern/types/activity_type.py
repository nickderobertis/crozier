

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActivityType(enum.StrEnum):
    """
    - multiple_choice: pregunta de opción múltiple
    - line_selection: seleccionar líneas seguras o inseguras
    - fill_in: completar un fragmento corto de código
    - order_steps: ordenar pasos de mitigación
    """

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
        if self is ActivityType.MULTIPLE_CHOICE:
            return multiple_choice()
        if self is ActivityType.LINE_SELECTION:
            return line_selection()
        if self is ActivityType.FILL_IN:
            return fill_in()
        if self is ActivityType.ORDER_STEPS:
            return order_steps()
