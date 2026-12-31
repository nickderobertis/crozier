

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1EmployeesIdRequestRole(enum.StrEnum):
    BASIC = "basic"
    ADMIN = "admin"

    def visit(self, basic: typing.Callable[[], T_Result], admin: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutV1EmployeesIdRequestRole.BASIC:
            return basic()
        if self is PutV1EmployeesIdRequestRole.ADMIN:
            return admin()
