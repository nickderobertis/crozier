

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShareAccessRightAccessType(enum.StrEnum):
    """
    Type of access to be allowed on the share for this user.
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
        if self is ShareAccessRightAccessType.CHANGE:
            return change()
        if self is ShareAccessRightAccessType.READ:
            return read()
        if self is ShareAccessRightAccessType.CUSTOM:
            return custom()
