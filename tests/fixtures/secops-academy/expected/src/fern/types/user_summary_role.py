

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserSummaryRole(enum.StrEnum):
    STUDENT = "student"
    ADMIN = "admin"

    def visit(self, student: typing.Callable[[], T_Result], admin: typing.Callable[[], T_Result]) -> T_Result:
        if self is UserSummaryRole.STUDENT:
            return student()
        if self is UserSummaryRole.ADMIN:
            return admin()
