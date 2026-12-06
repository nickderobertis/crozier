

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InviteDeleteResponseObject(enum.StrEnum):
    """
    The object type, which is always `organization.invite.deleted`
    """

    ORGANIZATION_INVITE_DELETED = "organization.invite.deleted"

    def visit(self, organization_invite_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is InviteDeleteResponseObject.ORGANIZATION_INVITE_DELETED:
            return organization_invite_deleted()
