

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InviteObject(enum.StrEnum):
    """
    The object type, which is always `organization.invite`
    """

    ORGANIZATION_INVITE = "organization.invite"

    def visit(self, organization_invite: typing.Callable[[], T_Result]) -> T_Result:
        if self is InviteObject.ORGANIZATION_INVITE:
            return organization_invite()
