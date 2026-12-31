

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdatePermissionsRequestDataUpdate(enum.StrEnum):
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
        if self is UpdatePermissionsRequestDataUpdate.NONE:
            return none()
        if self is UpdatePermissionsRequestDataUpdate.MINE:
            return mine()
        if self is UpdatePermissionsRequestDataUpdate.ROLE:
            return role()
        if self is UpdatePermissionsRequestDataUpdate.FULL:
            return full()
