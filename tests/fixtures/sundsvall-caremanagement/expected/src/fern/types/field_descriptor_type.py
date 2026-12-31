

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FieldDescriptorType(enum.StrEnum):
    """
    The field kind
    """

    STRING = "STRING"
    BOOLEAN = "BOOLEAN"
    INTEGER = "INTEGER"
    DECIMAL = "DECIMAL"
    DATE_TIME = "DATE_TIME"
    ENUM = "ENUM"
    ARRAY = "ARRAY"

    def visit(
        self,
        string: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        decimal: typing.Callable[[], T_Result],
        date_time: typing.Callable[[], T_Result],
        enum: typing.Callable[[], T_Result],
        array: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FieldDescriptorType.STRING:
            return string()
        if self is FieldDescriptorType.BOOLEAN:
            return boolean()
        if self is FieldDescriptorType.INTEGER:
            return integer()
        if self is FieldDescriptorType.DECIMAL:
            return decimal()
        if self is FieldDescriptorType.DATE_TIME:
            return date_time()
        if self is FieldDescriptorType.ENUM:
            return enum()
        if self is FieldDescriptorType.ARRAY:
            return array()
