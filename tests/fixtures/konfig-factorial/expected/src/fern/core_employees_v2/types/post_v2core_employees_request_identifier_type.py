

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV2CoreEmployeesRequestIdentifierType(enum.StrEnum):
    DNI = "dni"
    NIE = "nie"
    PASSPORT = "passport"

    def visit(
        self,
        dni: typing.Callable[[], T_Result],
        nie: typing.Callable[[], T_Result],
        passport: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostV2CoreEmployeesRequestIdentifierType.DNI:
            return dni()
        if self is PostV2CoreEmployeesRequestIdentifierType.NIE:
            return nie()
        if self is PostV2CoreEmployeesRequestIdentifierType.PASSPORT:
            return passport()
