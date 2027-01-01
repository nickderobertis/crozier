

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConnectionRole(enum.StrEnum):
    """
    The role played by the Prism agent in the connection flow.
    """

    INVITER = "Inviter"
    INVITEE = "Invitee"

    def visit(self, inviter: typing.Callable[[], T_Result], invitee: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConnectionRole.INVITER:
            return inviter()
        if self is ConnectionRole.INVITEE:
            return invitee()
