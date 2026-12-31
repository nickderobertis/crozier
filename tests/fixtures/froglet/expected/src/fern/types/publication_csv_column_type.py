

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationCsvColumnType(enum.StrEnum):
    STRING = "string"
    INTEGER = "integer"
    NUMBER = "number"
    BOOLEAN = "boolean"

    def visit(
        self,
        string: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PublicationCsvColumnType.STRING:
            return string()
        if self is PublicationCsvColumnType.INTEGER:
            return integer()
        if self is PublicationCsvColumnType.NUMBER:
            return number()
        if self is PublicationCsvColumnType.BOOLEAN:
            return boolean()
