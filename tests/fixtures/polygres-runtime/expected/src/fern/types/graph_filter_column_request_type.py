

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GraphFilterColumnRequestType(enum.StrEnum):
    NUMERIC = "numeric"
    BOOLEAN = "boolean"
    TEXT = "text"
    DATE = "date"
    TIMESTAMPTZ = "timestamptz"
    UUID = "uuid"

    def visit(
        self,
        numeric: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        timestamptz: typing.Callable[[], T_Result],
        uuid_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GraphFilterColumnRequestType.NUMERIC:
            return numeric()
        if self is GraphFilterColumnRequestType.BOOLEAN:
            return boolean()
        if self is GraphFilterColumnRequestType.TEXT:
            return text()
        if self is GraphFilterColumnRequestType.DATE:
            return date()
        if self is GraphFilterColumnRequestType.TIMESTAMPTZ:
            return timestamptz()
        if self is GraphFilterColumnRequestType.UUID:
            return uuid_()
