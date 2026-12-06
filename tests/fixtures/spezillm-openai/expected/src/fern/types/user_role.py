

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserRole(enum.StrEnum):
    """
    `owner` or `reader`
    """

    OWNER = "owner"
    READER = "reader"

    def visit(self, owner: typing.Callable[[], T_Result], reader: typing.Callable[[], T_Result]) -> T_Result:
        if self is UserRole.OWNER:
            return owner()
        if self is UserRole.READER:
            return reader()
