

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdatePermissionsRequestDataDelete(enum.StrEnum):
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
        if self is UpdatePermissionsRequestDataDelete.NONE:
            return none()
        if self is UpdatePermissionsRequestDataDelete.MINE:
            return mine()
        if self is UpdatePermissionsRequestDataDelete.ROLE:
            return role()
        if self is UpdatePermissionsRequestDataDelete.FULL:
            return full()
