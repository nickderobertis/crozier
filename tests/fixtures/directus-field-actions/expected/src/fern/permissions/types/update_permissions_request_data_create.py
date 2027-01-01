

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdatePermissionsRequestDataCreate(enum.StrEnum):
    """
    If the user can create items.
    """

    NONE = "none"
    FULL = "full"

    def visit(self, none: typing.Callable[[], T_Result], full: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdatePermissionsRequestDataCreate.NONE:
            return none()
        if self is UpdatePermissionsRequestDataCreate.FULL:
            return full()
