

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserObject(enum.StrEnum):
    """
    The object type, which is always `organization.user`
    """

    ORGANIZATION_USER = "organization.user"

    def visit(self, organization_user: typing.Callable[[], T_Result]) -> T_Result:
        if self is UserObject.ORGANIZATION_USER:
            return organization_user()
