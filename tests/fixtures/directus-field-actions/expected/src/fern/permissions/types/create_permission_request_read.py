

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreatePermissionRequestRead(enum.StrEnum):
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
        if self is CreatePermissionRequestRead.NONE:
            return none()
        if self is CreatePermissionRequestRead.MINE:
            return mine()
        if self is CreatePermissionRequestRead.ROLE:
            return role()
        if self is CreatePermissionRequestRead.FULL:
            return full()
