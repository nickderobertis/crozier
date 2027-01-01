

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserFieldTypeId(enum.StrEnum):
    TEXT = "TEXT"
    NUMBER = "NUMBER"
    BOOLEAN = "BOOLEAN"
    DATE = "DATE"
    DATETIME = "DATETIME"

    def visit(
        self,
        text: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        datetime: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserFieldTypeId.TEXT:
            return text()
        if self is UserFieldTypeId.NUMBER:
            return number()
        if self is UserFieldTypeId.BOOLEAN:
            return boolean()
        if self is UserFieldTypeId.DATE:
            return date()
        if self is UserFieldTypeId.DATETIME:
            return datetime()
