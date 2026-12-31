

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OwnerKind(enum.StrEnum):
    PERSONAL = "personal"
    ORGANIZATION = "organization"

    def visit(self, personal: typing.Callable[[], T_Result], organization: typing.Callable[[], T_Result]) -> T_Result:
        if self is OwnerKind.PERSONAL:
            return personal()
        if self is OwnerKind.ORGANIZATION:
            return organization()
