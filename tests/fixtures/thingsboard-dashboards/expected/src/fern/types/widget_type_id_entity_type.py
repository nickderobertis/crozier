

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WidgetTypeIdEntityType(enum.StrEnum):
    """
    string
    """

    WIDGET_TYPE = "WIDGET_TYPE"

    def visit(self, widget_type: typing.Callable[[], T_Result]) -> T_Result:
        if self is WidgetTypeIdEntityType.WIDGET_TYPE:
            return widget_type()
