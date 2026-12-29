

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FilterableKnobType(enum.StrEnum):
    """
    The widget and operator set a knob's filter control should use.
    """

    INTEGER = "integer"
    NUMBER = "number"
    BOOLEAN = "boolean"
    STRING = "string"
    ENUM = "enum"

    def visit(
        self,
        integer: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        string: typing.Callable[[], T_Result],
        enum: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FilterableKnobType.INTEGER:
            return integer()
        if self is FilterableKnobType.NUMBER:
            return number()
        if self is FilterableKnobType.BOOLEAN:
            return boolean()
        if self is FilterableKnobType.STRING:
            return string()
        if self is FilterableKnobType.ENUM:
            return enum()
