

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreatePermissionRequestUpdate(enum.StrEnum):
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
        if self is CreatePermissionRequestUpdate.NONE:
            return none()
        if self is CreatePermissionRequestUpdate.MINE:
            return mine()
        if self is CreatePermissionRequestUpdate.ROLE:
            return role()
        if self is CreatePermissionRequestUpdate.FULL:
            return full()
