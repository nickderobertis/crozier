

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UsersStatus(enum.StrEnum):
    """
    Status of the user.
    """

    ACTIVE = "active"
    INVITED = "invited"
    DRAFT = "draft"
    SUSPENDED = "suspended"
    DELETED = "deleted"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        invited: typing.Callable[[], T_Result],
        draft: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UsersStatus.ACTIVE:
            return active()
        if self is UsersStatus.INVITED:
            return invited()
        if self is UsersStatus.DRAFT:
            return draft()
        if self is UsersStatus.SUSPENDED:
            return suspended()
        if self is UsersStatus.DELETED:
            return deleted()
