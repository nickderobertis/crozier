

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Type(enum.StrEnum):
    """
    Data type of the schema field.
    """

    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"
    STRING = "STRING"
    NUMBER = "NUMBER"
    INTEGER = "INTEGER"
    BOOLEAN = "BOOLEAN"
    ARRAY = "ARRAY"
    OBJECT = "OBJECT"
    NULL = "NULL"

    def visit(
        self,
        type_unspecified: typing.Callable[[], T_Result],
        string: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        array: typing.Callable[[], T_Result],
        object: typing.Callable[[], T_Result],
        null: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Type.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is Type.STRING:
            return string()
        if self is Type.NUMBER:
            return number()
        if self is Type.INTEGER:
            return integer()
        if self is Type.BOOLEAN:
            return boolean()
        if self is Type.ARRAY:
            return array()
        if self is Type.OBJECT:
            return object()
        if self is Type.NULL:
            return null()
