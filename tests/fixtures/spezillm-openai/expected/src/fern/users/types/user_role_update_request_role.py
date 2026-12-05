

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UserRoleUpdateRequestRole(enum.StrEnum):
    """
    `owner` or `reader`
    """

    OWNER = "owner"
    READER = "reader"

    def visit(self, owner: typing.Callable[[], T_Result], reader: typing.Callable[[], T_Result]) -> T_Result:
        if self is UserRoleUpdateRequestRole.OWNER:
            return owner()
        if self is UserRoleUpdateRequestRole.READER:
            return reader()
