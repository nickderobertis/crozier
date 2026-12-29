

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InvitationObject(enum.StrEnum):
    INVITATION = "invitation"

    def visit(self, invitation: typing.Callable[[], T_Result]) -> T_Result:
        if self is InvitationObject.INVITATION:
            return invitation()
