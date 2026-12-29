

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    USER = "user"

    def visit(self, user: typing.Callable[[], T_Result]) -> T_Result:
        if self is UserObject.USER:
            return user()
