

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserStatus(enum.StrEnum):
    """
    User status
    """

    ACTIVE = "active"
    REMOVING = "removing"
    DELETED = "deleted"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        removing: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserStatus.ACTIVE:
            return active()
        if self is UserStatus.REMOVING:
            return removing()
        if self is UserStatus.DELETED:
            return deleted()
