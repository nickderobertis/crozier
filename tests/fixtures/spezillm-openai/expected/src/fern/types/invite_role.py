

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InviteRole(enum.StrEnum):
    """
    `owner` or `reader`
    """

    OWNER = "owner"
    READER = "reader"

    def visit(self, owner: typing.Callable[[], T_Result], reader: typing.Callable[[], T_Result]) -> T_Result:
        if self is InviteRole.OWNER:
            return owner()
        if self is InviteRole.READER:
            return reader()
