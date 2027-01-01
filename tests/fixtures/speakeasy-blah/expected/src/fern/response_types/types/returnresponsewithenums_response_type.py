

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ReturnresponsewithenumsResponseType(enum.StrEnum):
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
        if self is ReturnresponsewithenumsResponseType.LONG:
            return long_()
        if self is ReturnresponsewithenumsResponseType.NUMBER:
            return number()
        if self is ReturnresponsewithenumsResponseType.PRECISION:
            return precision()
        if self is ReturnresponsewithenumsResponseType.BOOLEAN:
            return boolean()
        if self is ReturnresponsewithenumsResponseType.DATE_TIME:
            return date_time()
        if self is ReturnresponsewithenumsResponseType.DATE:
            return date()
        if self is ReturnresponsewithenumsResponseType.STRING:
            return string()
