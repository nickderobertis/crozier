

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmployeeRole(enum.StrEnum):
    BASIC = "basic"
    ADMIN = "admin"

    def visit(self, basic: typing.Callable[[], T_Result], admin: typing.Callable[[], T_Result]) -> T_Result:
        if self is EmployeeRole.BASIC:
            return basic()
        if self is EmployeeRole.ADMIN:
            return admin()
