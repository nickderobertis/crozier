

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdatePermissionRequestUpdate(enum.StrEnum):
    """
    If the user can update items.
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
        if self is UpdatePermissionRequestUpdate.NONE:
            return none()
        if self is UpdatePermissionRequestUpdate.MINE:
            return mine()
        if self is UpdatePermissionRequestUpdate.ROLE:
            return role()
        if self is UpdatePermissionRequestUpdate.FULL:
            return full()
