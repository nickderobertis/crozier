

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectServiceAccountCreateResponseRole(enum.StrEnum):
    """
    Service accounts can only have one role of type `member`
    """

    MEMBER = "member"

    def visit(self, member: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectServiceAccountCreateResponseRole.MEMBER:
            return member()
