

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdatePermissionRequestDelete(enum.StrEnum):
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
        if self is UpdatePermissionRequestDelete.NONE:
            return none()
        if self is UpdatePermissionRequestDelete.MINE:
            return mine()
        if self is UpdatePermissionRequestDelete.ROLE:
            return role()
        if self is UpdatePermissionRequestDelete.FULL:
            return full()
