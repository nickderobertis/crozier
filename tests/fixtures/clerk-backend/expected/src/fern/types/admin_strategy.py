

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdminStrategy(enum.StrEnum):
    ADMIN = "admin"

    def visit(self, admin: typing.Callable[[], T_Result]) -> T_Result:
        if self is AdminStrategy.ADMIN:
            return admin()
