

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationInvitationObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    ORGANIZATION_INVITATION = "organization_invitation"

    def visit(self, organization_invitation: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrganizationInvitationObject.ORGANIZATION_INVITATION:
            return organization_invitation()
