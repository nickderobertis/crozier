

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SortableType(enum.StrEnum):
    """
    the property type
    """

    STRING = "string"
    URI = "uri"
    NUMBER = "number"
    INTEGER = "integer"
    DATE = "date"
    DATE_TIME = "dateTime"
    BOOLEAN = "boolean"
    GEOMETRY = "geometry"

    def visit(
        self,
        string: typing.Callable[[], T_Result],
        uri: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        date_time: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        geometry: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SortableType.STRING:
            return string()
        if self is SortableType.URI:
            return uri()
        if self is SortableType.NUMBER:
            return number()
        if self is SortableType.INTEGER:
            return integer()
        if self is SortableType.DATE:
            return date()
        if self is SortableType.DATE_TIME:
            return date_time()
        if self is SortableType.BOOLEAN:
            return boolean()
        if self is SortableType.GEOMETRY:
            return geometry()
