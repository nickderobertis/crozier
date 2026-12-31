

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdatePermissionRequestRead(enum.StrEnum):
    """
    If the user can read items.
    """

    NONE = "none"
    MINE = "mine"
    ROLE = "role"
    FULL = "full"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        mine: typing.Callable[[], T_Result],
        role: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdatePermissionRequestRead.NONE:
            return none()
        if self is UpdatePermissionRequestRead.MINE:
            return mine()
        if self is UpdatePermissionRequestRead.ROLE:
            return role()
        if self is UpdatePermissionRequestRead.FULL:
            return full()
