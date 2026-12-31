

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV2CoreEmployeesIdRequestIdentifierType(enum.StrEnum):
    DNI = "dni"
    NIE = "nie"
    PASSPORT = "passport"

    def visit(
        self,
        dni: typing.Callable[[], T_Result],
        nie: typing.Callable[[], T_Result],
        passport: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutV2CoreEmployeesIdRequestIdentifierType.DNI:
            return dni()
        if self is PutV2CoreEmployeesIdRequestIdentifierType.NIE:
            return nie()
        if self is PutV2CoreEmployeesIdRequestIdentifierType.PASSPORT:
            return passport()
