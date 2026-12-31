

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV2CoreEmployeesIdRequestRole(enum.StrEnum):
    BASIC = "basic"
    ADMIN = "admin"

    def visit(self, basic: typing.Callable[[], T_Result], admin: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutV2CoreEmployeesIdRequestRole.BASIC:
            return basic()
        if self is PutV2CoreEmployeesIdRequestRole.ADMIN:
            return admin()
