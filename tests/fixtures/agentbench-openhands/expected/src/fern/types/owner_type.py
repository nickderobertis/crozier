

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OwnerType(enum.StrEnum):
    USER = "user"
    ORGANIZATION = "organization"

    def visit(self, user: typing.Callable[[], T_Result], organization: typing.Callable[[], T_Result]) -> T_Result:
        if self is OwnerType.USER:
            return user()
        if self is OwnerType.ORGANIZATION:
            return organization()
