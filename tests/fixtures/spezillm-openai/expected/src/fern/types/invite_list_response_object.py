

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InviteListResponseObject(enum.StrEnum):
    """
    The object type, which is always `list`
    """

    LIST = "list"

    def visit(self, list_: typing.Callable[[], T_Result]) -> T_Result:
        if self is InviteListResponseObject.LIST:
            return list_()
