

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationMembershipObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    ORGANIZATION_MEMBERSHIP = "organization_membership"

    def visit(self, organization_membership: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrganizationMembershipObject.ORGANIZATION_MEMBERSHIP:
            return organization_membership()
