

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Type(enum.StrEnum):
    LONG = "Long"
    NUMBER = "Number"
    PRECISION = "Precision"
    BOOLEAN = "Boolean"
    DATE_TIME = "DateTime"
    DATE = "Date"
    STRING = "String"

    def visit(
        self,
        long_: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        precision: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        date_time: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        string: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Type.LONG:
            return long_()
        if self is Type.NUMBER:
            return number()
        if self is Type.PRECISION:
            return precision()
        if self is Type.BOOLEAN:
            return boolean()
        if self is Type.DATE_TIME:
            return date_time()
        if self is Type.DATE:
            return date()
        if self is Type.STRING:
            return string()
