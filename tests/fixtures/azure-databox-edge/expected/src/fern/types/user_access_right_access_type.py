

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserAccessRightAccessType(enum.StrEnum):
    """
    Type of access to be allowed for the user.
    """

    CHANGE = "Change"
    READ = "Read"
    CUSTOM = "Custom"

    def visit(
        self,
        change: typing.Callable[[], T_Result],
        read: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserAccessRightAccessType.CHANGE:
            return change()
        if self is UserAccessRightAccessType.READ:
            return read()
        if self is UserAccessRightAccessType.CUSTOM:
            return custom()
