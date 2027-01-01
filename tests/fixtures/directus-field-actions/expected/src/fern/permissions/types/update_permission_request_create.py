

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdatePermissionRequestCreate(enum.StrEnum):
    """
    If the user can create items.
    """

    NONE = "none"
    FULL = "full"

    def visit(self, none: typing.Callable[[], T_Result], full: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdatePermissionRequestCreate.NONE:
            return none()
        if self is UpdatePermissionRequestCreate.FULL:
            return full()
