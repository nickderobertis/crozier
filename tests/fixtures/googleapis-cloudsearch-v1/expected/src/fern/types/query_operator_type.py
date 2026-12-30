

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryOperatorType(enum.StrEnum):
    """
    The type of the operator.
    """

    UNKNOWN = "UNKNOWN"
    INTEGER = "INTEGER"
    DOUBLE = "DOUBLE"
    TIMESTAMP = "TIMESTAMP"
    BOOLEAN = "BOOLEAN"
    ENUM = "ENUM"
    DATE = "DATE"
    TEXT = "TEXT"
    HTML = "HTML"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        double: typing.Callable[[], T_Result],
        timestamp: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        enum: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        html: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QueryOperatorType.UNKNOWN:
            return unknown()
        if self is QueryOperatorType.INTEGER:
            return integer()
        if self is QueryOperatorType.DOUBLE:
            return double()
        if self is QueryOperatorType.TIMESTAMP:
            return timestamp()
        if self is QueryOperatorType.BOOLEAN:
            return boolean()
        if self is QueryOperatorType.ENUM:
            return enum()
        if self is QueryOperatorType.DATE:
            return date()
        if self is QueryOperatorType.TEXT:
            return text()
        if self is QueryOperatorType.HTML:
            return html()
