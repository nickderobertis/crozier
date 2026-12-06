

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserDeleteResponseObject(enum.StrEnum):
    ORGANIZATION_USER_DELETED = "organization.user.deleted"

    def visit(self, organization_user_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is UserDeleteResponseObject.ORGANIZATION_USER_DELETED:
            return organization_user_deleted()
