

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    SESSION = "session"

    def visit(self, session: typing.Callable[[], T_Result]) -> T_Result:
        if self is SessionObject.SESSION:
            return session()
