

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class InviteRequestRole(enum.StrEnum):
    """
    `owner` or `reader`
    """

    READER = "reader"
    OWNER = "owner"

    def visit(self, reader: typing.Callable[[], T_Result], owner: typing.Callable[[], T_Result]) -> T_Result:
        if self is InviteRequestRole.READER:
            return reader()
        if self is InviteRequestRole.OWNER:
            return owner()
