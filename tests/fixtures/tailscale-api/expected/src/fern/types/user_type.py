

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserType(enum.StrEnum):
    """
    The type of relation this user has to the tailnet associated with the request.
    """

    MEMBER = "member"
    SHARED = "shared"

    def visit(self, member: typing.Callable[[], T_Result], shared: typing.Callable[[], T_Result]) -> T_Result:
        if self is UserType.MEMBER:
            return member()
        if self is UserType.SHARED:
            return shared()
