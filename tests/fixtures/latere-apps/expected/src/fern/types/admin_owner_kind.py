

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdminOwnerKind(enum.StrEnum):
    USER = "user"
    ORGANIZATION = "organization"

    def visit(self, user: typing.Callable[[], T_Result], organization: typing.Callable[[], T_Result]) -> T_Result:
        if self is AdminOwnerKind.USER:
            return user()
        if self is AdminOwnerKind.ORGANIZATION:
            return organization()
