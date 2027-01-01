

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResponsewithEnumType(enum.StrEnum):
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
        if self is ResponsewithEnumType.LONG:
            return long_()
        if self is ResponsewithEnumType.NUMBER:
            return number()
        if self is ResponsewithEnumType.PRECISION:
            return precision()
        if self is ResponsewithEnumType.BOOLEAN:
            return boolean()
        if self is ResponsewithEnumType.DATE_TIME:
            return date_time()
        if self is ResponsewithEnumType.DATE:
            return date()
        if self is ResponsewithEnumType.STRING:
            return string()
