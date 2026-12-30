

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShareAudience(enum.StrEnum):
    """
    Who reads the link: `anyone` holding it, signed out. `members` is reserved for an organization's members and is not made yet.
    """

    ANYONE = "anyone"
    MEMBERS = "members"

    def visit(self, anyone: typing.Callable[[], T_Result], members: typing.Callable[[], T_Result]) -> T_Result:
        if self is ShareAudience.ANYONE:
            return anyone()
        if self is ShareAudience.MEMBERS:
            return members()
